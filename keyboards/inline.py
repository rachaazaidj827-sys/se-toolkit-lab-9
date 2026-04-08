from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def main_menu():
    builder = InlineKeyboardBuilder()
    builder.button(text="Create Deck", callback_data="create_deck")
    builder.button(text="List Decks", callback_data="list_decks")
    builder.button(text="Learn", callback_data="learn")
    builder.button(text="My Stats", callback_data="stats")
    builder.adjust(2)
    return builder.as_markup()

def deck_list(decks, prefix="select_deck"):
    builder = InlineKeyboardBuilder()
    for deck, count in decks:
        builder.button(text=f"{deck.name} ({count} words)", callback_data=f"{prefix}:{deck.id}")
    builder.adjust(1)
    return builder.as_markup()

def learn_answers(answers):
    builder = InlineKeyboardBuilder()
    for answer in answers:
        builder.button(text=answer, callback_data=f"answer:{answer}")
    builder.adjust(2)
    return builder.as_markup()

def next_button():
    builder = InlineKeyboardBuilder()
    builder.button(text="Next", callback_data="next")
    return builder.as_markup()