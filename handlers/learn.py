from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database.models import Deck, Word
from database.db import get_session
from keyboards.inline import deck_list, learn_answers, next_button
from services.learning import get_next_word, generate_answers, update_mastery

router = Router()

class LearnStates(StatesGroup):
    selecting_deck = State()
    learning = State()

@router.callback_query(F.data == "learn")
async def learn_start(callback: CallbackQuery, state: FSMContext):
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

        await callback.message.edit_text("Select a deck to learn:", reply_markup=deck_list(decks, "learn_deck"))
        await state.set_state(LearnStates.selecting_deck)

@router.callback_query(LearnStates.selecting_deck, F.data.startswith("learn_deck:"))
async def learn_deck_selected(callback: CallbackQuery, state: FSMContext):
    async for session in get_session():
        deck_id = int(callback.data.split(":")[1])

        # Check word count
        stmt = select(func.count(Word.id)).where(Word.deck_id == deck_id)
        result = await session.execute(stmt)
        count = result.scalar()

        if count < 4:
            await callback.message.edit_text("Deck needs at least 4 words to learn.")
            await state.clear()
            return

        await state.update_data(learn_deck=deck_id)
        await state.set_state(LearnStates.learning)
        await send_next_question(callback.message, state, session)

async def send_next_question(message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    deck_id = data.get('learn_deck')
    user_id = message.chat.id

    word = await get_next_word(session, user_id, deck_id)
    if not word:
        await message.edit_text("No words to learn in this deck.")
        await state.clear()
        return

    answers = await generate_answers(session, word)
    keyboard = learn_answers(answers)

    await message.edit_text(f"What is the English translation of: {word.russian}?", reply_markup=keyboard)
    await state.update_data(current_word=word.id, correct_answer=word.english)

@router.callback_query(LearnStates.learning, F.data.startswith("answer:"))
async def check_answer(callback: CallbackQuery, state: FSMContext):
    async for session in get_session():
        data = await state.get_data()
        correct_answer = data.get('correct_answer')
        word_id = data.get('current_word')
        user_answer = callback.data.split(":", 1)[1]

        is_correct = user_answer == correct_answer
        await update_mastery(session, callback.from_user.id, word_id, is_correct)

        if is_correct:
            text = "Correct ✅"
        else:
            text = f"Wrong ❌ (correct answer: {correct_answer})"

        await callback.message.edit_text(text, reply_markup=next_button())

@router.callback_query(LearnStates.learning, F.data == "next")
async def next_question(callback: CallbackQuery, state: FSMContext):
    async for session in get_session():
        await send_next_question(callback.message, state, session)