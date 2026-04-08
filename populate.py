import asyncio
from database.db import init_db, get_session
from database.models import Deck, Word

async def populate_sample_data():
    await init_db()

    async for session in get_session():
        # Create sample deck
        deck = Deck(name="Basic Russian Words", creator_id=1)
        session.add(deck)
        await session.commit()

        # Add sample words
        words_data = [
            ("привет", "hello", 1),
            ("мир", "world", 1),
            ("кот", "cat", 2),
            ("собака", "dog", 2),
            ("дом", "house", 1),
            ("школа", "school", 1),
            ("вода", "water", 1),
            ("еда", "food", 1),
            ("друг", "friend", 2),
            ("семья", "family", 2),
        ]

        for russian, english, difficulty in words_data:
            word = Word(deck_id=deck.id, russian=russian, english=english, difficulty=difficulty)
            session.add(word)

        await session.commit()
        print("✅ Sample data populated!")

if __name__ == "__main__":
    asyncio.run(populate_sample_data())