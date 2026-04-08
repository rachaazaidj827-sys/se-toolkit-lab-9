from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, delete
from database.models import Deck, Word, User
from database.db import get_session
from keyboards.inline import deck_list

router = Router()

class DeckStates(StatesGroup):
    waiting_for_deck_name = State()
    waiting_for_csv = State()

@router.callback_query(F.data == "create_deck")
async def create_deck_start(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Enter the name for your new deck:")
    await state.set_state(DeckStates.waiting_for_deck_name)

@router.message(DeckStates.waiting_for_deck_name)
async def create_deck_name(message: Message, state: FSMContext):
    async for session in get_session():
        deck_name = message.text.strip()
        if not deck_name:
            await message.answer("Deck name cannot be empty. Try again:")
            return

        # Ensure user exists
        user = await session.get(User, message.from_user.id)
        if not user:
            user = User(id=message.from_user.id)
            session.add(user)

        deck = Deck(name=deck_name, creator_id=message.from_user.id)
        session.add(deck)
        await session.commit()

        await message.answer(f"Deck '{deck_name}' created successfully!")
        await state.clear()

@router.callback_query(F.data == "list_decks")
async def list_decks(callback: CallbackQuery):
    async for session in get_session():
        # Get decks with word count
        stmt = select(Deck, func.count(Word.id).label('word_count')).join(
            Word, Deck.id == Word.deck_id, isouter=True
        ).group_by(Deck.id)

        result = await session.execute(stmt)
        decks = result.all()

        if not decks:
            await callback.message.edit_text("No decks available.")
            return

        await callback.message.edit_text("Select a deck:", reply_markup=deck_list(decks, "select_deck"))

@router.callback_query(F.data.startswith("select_deck:"))
async def select_deck(callback: CallbackQuery, state: FSMContext):
    async for session in get_session():
        deck_id = int(callback.data.split(":")[1])
        await state.update_data(selected_deck=deck_id)

        # Check if user is creator
        stmt = select(Deck).where(Deck.id == deck_id)
        result = await session.execute(stmt)
        deck = result.scalar_one_or_none()

        if not deck:
            await callback.message.edit_text("Deck not found.")
            return

        text = f"Deck '{deck.name}' selected.\n\nOptions:"
        buttons = []

        if deck.creator_id == callback.from_user.id:
            text += "\n- Delete Deck"
            buttons.append(InlineKeyboardButton(text="Delete Deck", callback_data=f"delete_deck:{deck_id}"))

        text += "\n- Add CSV"
        buttons.append(InlineKeyboardButton(text="Add CSV", callback_data=f"add_csv:{deck_id}"))

        keyboard = InlineKeyboardMarkup(inline_keyboard=[buttons])
        await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.data.startswith("delete_deck:"))
async def delete_deck(callback: CallbackQuery):
    async for session in get_session():
        deck_id = int(callback.data.split(":")[1])

        stmt = select(Deck).where(Deck.id == deck_id)
        result = await session.execute(stmt)
        deck = result.scalar_one_or_none()

        if not deck or deck.creator_id != callback.from_user.id:
            await callback.answer("You can only delete decks you created.")
            return

        # Delete words first
        await session.execute(delete(Word).where(Word.deck_id == deck_id))
        await session.execute(delete(Deck).where(Deck.id == deck_id))
        await session.commit()

        await callback.message.edit_text("Deck deleted successfully.")

@router.callback_query(F.data.startswith("add_csv:"))
async def add_csv_start(callback: CallbackQuery, state: FSMContext):
    deck_id = int(callback.data.split(":")[1])
    await state.update_data(selected_deck=deck_id)
    await callback.message.edit_text("Upload a CSV file with format: english,russian,difficulty(optional)")
    await state.set_state(DeckStates.waiting_for_csv)

@router.message(DeckStates.waiting_for_csv, F.document)
async def add_csv_file(message: Message, state: FSMContext):
    async for session in get_session():
        data = await state.get_data()
        deck_id = data.get('selected_deck')

        if not deck_id:
            await message.answer("No deck selected.")
            await state.clear()
            return

        # Download file
        file = await message.bot.download(message.document)
        content = file.read().decode('utf-8')

        lines = content.strip().split('\n')
        words_to_insert = []

        for line in lines:
            parts = line.split(',')
            if len(parts) < 2:
                continue
            english = parts[0].strip()
            russian = parts[1].strip()
            difficulty = int(parts[2].strip()) if len(parts) > 2 and parts[2].strip().isdigit() else 1

            # Check if exists
            stmt = select(Word).where(
                (Word.deck_id == deck_id) & ((Word.english == english) | (Word.russian == russian))
            )
            result = await session.execute(stmt)
            existing = result.scalar_one_or_none()

            if existing:
                existing.english = english
                existing.russian = russian
                existing.difficulty = difficulty
            else:
                words_to_insert.append(Word(deck_id=deck_id, english=english, russian=russian, difficulty=difficulty))

        if words_to_insert:
            session.add_all(words_to_insert)

        await session.commit()
        await message.answer("Words added/updated successfully!")
        await state.clear()