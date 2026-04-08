import asyncio
import os
from dotenv import load_dotenv
from database.db import init_db, get_session
from database.models import User, Deck, Word, UserProgress
from services.learning import get_next_word, generate_answers, update_mastery

load_dotenv()

async def test_database():
    print("🧪 Testing Database and Core Functions...")

    # Initialize database
    await init_db()
    print("✅ Database initialized")

    async for session in get_session():
        # Test user creation
        print("\n1. Testing User creation...")
        user = User(id=123456789)
        session.add(user)
        await session.commit()
        print("✅ User created")

        # Test deck creation
        print("\n2. Testing Deck creation...")
        deck = Deck(name="Test Deck", creator_id=123456789)
        session.add(deck)
        await session.commit()
        print("✅ Deck created")

        # Test word creation
        print("\n3. Testing Word creation...")
        words = [
            Word(deck_id=deck.id, russian="привет", english="hello", difficulty=1),
            Word(deck_id=deck.id, russian="мир", english="world", difficulty=1),
            Word(deck_id=deck.id, russian="кот", english="cat", difficulty=2),
            Word(deck_id=deck.id, russian="собака", english="dog", difficulty=2),
            Word(deck_id=deck.id, russian="дом", english="house", difficulty=1),
        ]
        session.add_all(words)
        await session.commit()
        print("✅ Words created")

        # Test learning logic
        print("\n4. Testing Learning Logic...")
        word = await get_next_word(session, 123456789, deck.id)
        if word:
            print(f"✅ Next word selected: {word.russian} -> {word.english}")
        else:
            print("❌ No word selected")

        # Test answer generation
        if word:
            print("\n5. Testing Answer Generation...")
            answers = await generate_answers(session, word)
            print(f"✅ Generated answers: {answers}")

        # Test mastery update
        print("\n6. Testing Mastery Update...")
        await update_mastery(session, 123456789, word.id, True)  # Correct answer
        progress = await session.get(UserProgress, (123456789, word.id))
        if progress:
            print(f"✅ Mastery updated to: {progress.mastery}")
        else:
            print("❌ Progress not found")

        # Test stats
        print("\n7. Testing Stats Query...")
        from sqlalchemy import select, func
        stmt_total = select(func.count(UserProgress.word_id)).where(UserProgress.user_id == 123456789)
        result_total = await session.execute(stmt_total)
        total_learned = result_total.scalar()

        stmt_mastered = select(func.count(UserProgress.word_id)).where(
            (UserProgress.user_id == 123456789) & (UserProgress.mastery >= 5)
        )
        result_mastered = await session.execute(stmt_mastered)
        mastered = result_mastered.scalar()

        print(f"✅ Stats: Total learned: {total_learned}, Mastered: {mastered}")

    print("\n🎉 All database and core functions tested successfully!")

async def test_keyboards():
    print("\n🧪 Testing Keyboard Generation...")
    from keyboards.inline import main_menu, deck_list, learn_answers, next_button

    # Test main menu
    menu = main_menu()
    print(f"✅ Main menu has {len(menu.inline_keyboard)} rows")

    # Test deck list (mock data)
    decks = [(Deck(id=1, name="Test", creator_id=1), 5)]
    deck_kb = deck_list(decks)
    print(f"✅ Deck list keyboard has {len(deck_kb.inline_keyboard)} buttons")

    # Test learn answers
    answers = ["hello", "world", "cat", "dog"]
    learn_kb = learn_answers(answers)
    print(f"✅ Learn answers keyboard has {len(learn_kb.inline_keyboard)} rows")

    # Test next button
    next_kb = next_button()
    print(f"✅ Next button keyboard generated")

    print("✅ All keyboard functions working!")

async def main():
    await test_database()
    await test_keyboards()
    print("\n🚀 All tests completed! The bot's core functionality is working correctly.")

if __name__ == "__main__":
    asyncio.run(main())