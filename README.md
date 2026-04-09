# Russian Vocabulary Learning System

A web-based application for learning Russian vocabulary using spaced repetition.

## Demo

- Home Page
- Learning Interface
- Statistics Dashboard

(Add screenshots here)

## Product Context

### End Users
Language learners who want to build Russian vocabulary efficiently.

### Problem
Traditional flashcard systems do not adapt to user progress and do not focus enough on difficult words.

### Solution
A web-based spaced repetition system that tracks user mastery levels and prioritizes difficult words for better learning efficiency.

## Features

### Implemented
- Spaced repetition algorithm
- Progress tracking with mastery levels
- Multiple choice questions
- Statistics dashboard
- Responsive web interface
- SQLite database with async operations

### Not Yet Implemented
- User registration and authentication
- Custom deck creation
- CSV upload for words
- Admin panel for deck management
- Mobile UI improvements

## Usage

1. Open the application in browser
2. Choose a vocabulary deck
3. Start a learning session
4. Answer multiple choice questions
5. View progress in statistics dashboard

## Deployment

### Local Development

```bash
pip install -r requirements.txt
python populate.py
uvicorn app:app --reload
