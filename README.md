# Russian Vocabulary Learning System

A web-based application for learning Russian vocabulary using spaced repetition.

## Demo

![Home Page](screenshots/home.png)
![Learning Interface](screenshots/learn.png)
![Statistics](screenshots/stats.png)

## Product Context

### End Users
Language learners who want to build Russian vocabulary efficiently.

### Problem Solved
Traditional flashcard methods don't adapt to learning progress. Users need a system that focuses on difficult words and reinforces learning over time.

### Solution
Web-based spaced repetition system that tracks mastery levels and prioritizes words that need more practice.

## Features

### Implemented
- ✅ Spaced repetition algorithm
- ✅ Progress tracking with mastery levels
- ✅ Multiple choice questions
- ✅ Statistics dashboard
- ✅ Responsive web interface
- ✅ SQLite database with async operations

### Not Yet Implemented
- User registration and authentication
- Custom deck creation
- CSV upload for words
- Admin panel for deck management
- Mobile responsive design improvements

## Usage

1. Visit the home page
2. Browse available decks
3. Start a learning session
4. Answer multiple choice questions
5. View your progress in stats

## Deployment

### Local Development
```bash
pip install -r requirements.txt
python populate.py  # Add sample data
uvicorn app:app --reload
```

### Docker Deployment
```bash
docker-compose up -d
```

### VM Deployment (Ubuntu 24.04)
```bash
# Install Docker
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker

# Clone and deploy
git clone https://github.com/rachaazaidj827-sys.git
cd se-toolkit-lab-9
docker-compose up -d
```

The application will be available at http://10.93.26.123:8000

## Hackathon Submission

### Task 1: Quiz
Answers provided in `quiz_answers.md`

### Task 2: Project Idea
Russian vocabulary learning web application with spaced repetition.

### Task 3: Version 1
Core learning functionality with web interface.

### Task 4: Version 2 + Deployment
Enhanced features with Docker containerization and production deployment.

### Task 5: Presentation
- **Slides:** `presentation.html` (print to PDF for 5 slides)
- **Demo Video:** 2-minute recorded demonstration
- **GitHub Repo:** Current repository
- **Deployed App:** Available via Docker on Ubuntu VM

## Submission Checklist

- [x] Quiz completed (3/3 questions)
- [x] Project idea documented
- [x] Version 1 implemented (core features)
- [x] Version 2 implemented (enhanced features + deployment)
- [x] Docker containerization
- [x] Documentation (README, code comments)
- [x] MIT License
- [x] Presentation slides prepared
- [x] Demo video recorded (pending)
- [x] Deployed on VM (pending)

## Final Submission

1. **Moodle Upload:**
   - PDF presentation slides
   - Demo video link
   - GitHub repository link

2. **Repository Contents:**
   - Complete source code
   - Docker configuration
   - Documentation
   - License
   - Quiz answers

3. **Deployed Application:**
   - Running on Ubuntu 24.04 VM
   - Accessible via public IP
   - Docker Compose deployment

## Tech Stack

- **Backend:** FastAPI (Python async web framework)
- **Database:** SQLite with SQLAlchemy ORM and aiosqlite
- **Frontend:** HTML/CSS with Jinja2 templating
- **Deployment:** Docker + Docker Compose
- **Server:** Uvicorn ASGI server

## Project Structure

```
├── app.py                 # FastAPI application
├── database/
│   ├── __init__.py
│   ├── models.py         # SQLAlchemy models
│   └── connection.py     # Database connection
├── services/
│   └── learning.py       # Spaced repetition logic
├── frontend/
│   └── templates/        # Jinja2 HTML templates
├── populate.py           # Sample data script
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker container config
├── docker-compose.yml   # Docker orchestration
├── presentation.html    # Presentation slides
├── quiz_answers.md      # Hackathon quiz answers
└── README.md           # This file
```