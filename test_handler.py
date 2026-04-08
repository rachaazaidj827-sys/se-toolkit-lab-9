import asyncio
from aiogram.types import CallbackQuery, User, Message, Chat
from handlers.stats import show_stats

async def test_stats():
    # Mock callback
    user = User(id=123456789, is_bot=False, first_name="Test")
    chat = Chat(id=123456789, type="private")
    message = Message(message_id=1, date=None, chat=chat, text="test")
    callback = CallbackQuery(id="1", from_user=user, chat_instance="test", data="stats", message=message)

    try:
        await show_stats(callback)
        print("✅ Stats handler executed without errors")
    except Exception as e:
        print(f"❌ Error in stats handler: {e}")

if __name__ == "__main__":
    asyncio.run(test_stats())