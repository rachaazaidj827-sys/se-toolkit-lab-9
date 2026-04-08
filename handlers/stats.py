from aiogram import Router, F
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database.models import UserProgress
from database.db import get_session

router = Router()

@router.callback_query(F.data == "stats")
async def show_stats(callback: CallbackQuery):
    async for session in get_session():
        user_id = callback.from_user.id

        # Total learned words
        stmt_total = select(func.count(UserProgress.word_id)).where(UserProgress.user_id == user_id)
        result_total = await session.execute(stmt_total)
        total_learned = result_total.scalar()

        # Mastered words (mastery >= 5)
        stmt_mastered = select(func.count(UserProgress.word_id)).where(
            (UserProgress.user_id == user_id) & (UserProgress.mastery >= 5)
        )
        result_mastered = await session.execute(stmt_mastered)
        mastered = result_mastered.scalar()

        text = f"Your Stats:\n\nTotal learned words: {total_learned}\nMastered words: {mastered}"
        await callback.message.edit_text(text)