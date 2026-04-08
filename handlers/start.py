from aiogram import Router, F
from aiogram.types import Message
from keyboards.inline import main_menu

router = Router()

@router.message(F.text == "/start")
async def start_command(message: Message):
    await message.answer(
        "Welcome to Russian Vocabulary Bot!\n\n"
        "Learn Russian words with spaced repetition.",
        reply_markup=main_menu()
    )