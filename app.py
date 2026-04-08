from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from database.db import init_db, get_session
from database.models import User, Deck, Word, UserProgress
from services.learning import get_next_word, generate_answers, update_mastery
from sqlalchemy import select, func
import asyncio

app = FastAPI(title="Russian Vocabulary Learning System")

app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")

@app.on_event("startup")
async def startup_event():
    await init_db()

# Dependency to get session
async def get_db():
    async for session in get_session():
        yield session

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.post("/start_session")
async def start_session(request: Request, deck_id: int = Form(...), db: AsyncSession = Depends(get_db)):
    # Get or create user (for simplicity, use a fixed user id)
    user_id = 1
    user = await db.get(User, user_id)
    if not user:
        user = User(id=user_id)
        db.add(user)
        await db.commit()

    # Check if deck exists and has words
    deck = await db.get(Deck, deck_id)
    if not deck:
        raise HTTPException(status_code=404, detail="Deck not found")

    word_count = await db.execute(select(func.count(Word.id)).where(Word.deck_id == deck_id))
    if word_count.scalar() < 4:
        raise HTTPException(status_code=400, detail="Deck needs at least 4 words")

    # Redirect to learning page
    return RedirectResponse(url=f"/learn/{deck_id}", status_code=303)

@app.get("/learn/{deck_id}", response_class=HTMLResponse)
async def learn(request: Request, deck_id: int, db: AsyncSession = Depends(get_db)):
    user_id = 1
    word = await get_next_word(db, user_id, deck_id)
    if not word:
        return templates.TemplateResponse("finished.html", {"request": request, "deck_id": deck_id})

    answers = await generate_answers(db, word)
    return templates.TemplateResponse("learn.html", {
        "request": request,
        "deck_id": deck_id,
        "russian": word.russian,
        "answers": answers,
        "word_id": word.id
    })

@app.post("/answer")
async def answer(
    request: Request,
    deck_id: int = Form(...),
    word_id: int = Form(...),
    answer: str = Form(...),
    correct_answer: str = Form(...),
    db: AsyncSession = Depends(get_db)
):
    user_id = 1
    is_correct = answer == correct_answer
    await update_mastery(db, user_id, word_id, is_correct)
    return RedirectResponse(url=f"/learn/{deck_id}", status_code=303)

@app.get("/decks", response_class=HTMLResponse)
async def list_decks(request: Request, db: AsyncSession = Depends(get_db)):
    # Get decks with word count
    stmt = select(Deck, func.count(Word.id).label('word_count')).join(
        Word, Deck.id == Word.deck_id, isouter=True
    ).group_by(Deck.id)
    result = await db.execute(stmt)
    decks = result.all()
    return templates.TemplateResponse("decks.html", {"request": request, "decks": decks})

@app.get("/stats", response_class=HTMLResponse)
async def stats(request: Request, db: AsyncSession = Depends(get_db)):
    user_id = 1
    # Total learned words
    stmt_total = select(func.count(UserProgress.word_id)).where(UserProgress.user_id == user_id)
    result_total = await db.execute(stmt_total)
    total_learned = result_total.scalar()

    # Mastered words
    stmt_mastered = select(func.count(UserProgress.word_id)).where(
        (UserProgress.user_id == user_id) & (UserProgress.mastery >= 5)
    )
    result_mastered = await db.execute(stmt_mastered)
    mastered = result_mastered.scalar()

    return templates.TemplateResponse("stats.html", {
        "request": request,
        "total_learned": total_learned,
        "mastered": mastered
    })