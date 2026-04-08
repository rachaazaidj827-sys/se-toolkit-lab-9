from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey, Text

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)  # telegram user id

class Deck(Base):
    __tablename__ = 'decks'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255))
    creator_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'))

class Word(Base):
    __tablename__ = 'words'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    deck_id: Mapped[int] = mapped_column(Integer, ForeignKey('decks.id'))
    russian: Mapped[str] = mapped_column(Text)
    english: Mapped[str] = mapped_column(Text)
    difficulty: Mapped[int] = mapped_column(Integer, default=1)

class UserProgress(Base):
    __tablename__ = 'user_progress'
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), primary_key=True)
    word_id: Mapped[int] = mapped_column(Integer, ForeignKey('words.id'), primary_key=True)
    mastery: Mapped[int] = mapped_column(Integer, default=0)