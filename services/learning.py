import random
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database.models import Word, UserProgress

async def get_next_word(session: AsyncSession, user_id: int, deck_id: int):
    # Get words with progress, sorted by mastery ASC, difficulty DESC
    stmt = select(Word, UserProgress.mastery).join(
        UserProgress, (Word.id == UserProgress.word_id) & (UserProgress.user_id == user_id), isouter=True
    ).where(Word.deck_id == deck_id).order_by(
        UserProgress.mastery.asc().nullsfirst(), Word.difficulty.desc()
    ).limit(20)

    result = await session.execute(stmt)
    words = result.all()

    if not words:
        return None

    # Pick one randomly from the top
    word, mastery = random.choice(words[:min(10, len(words))])
    return word

async def generate_answers(session: AsyncSession, correct_word: Word):
    # Get 3 random wrong answers from same deck
    stmt = select(Word.english).where(
        (Word.deck_id == correct_word.deck_id) & (Word.id != correct_word.id)
    ).order_by(func.random()).limit(3)

    result = await session.execute(stmt)
    wrongs = [row[0] for row in result.all()]

    answers = [correct_word.english] + wrongs
    random.shuffle(answers)
    return answers

async def update_mastery(session: AsyncSession, user_id: int, word_id: int, correct: bool):
    stmt = select(UserProgress).where(
        (UserProgress.user_id == user_id) & (UserProgress.word_id == word_id)
    )
    result = await session.execute(stmt)
    progress = result.scalar_one_or_none()

    if progress is None:
        progress = UserProgress(user_id=user_id, word_id=word_id, mastery=0)
        session.add(progress)

    if correct:
        progress.mastery += 1
    else:
        progress.mastery = max(0, progress.mastery - 1)

    await session.commit()