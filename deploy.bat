@echo off
echo ============================================
echo Russian Vocabulary Learning System - Setup
echo ============================================
echo.
echo This script will help you deploy the application.
echo.
echo Step 1: Ensure Docker and Docker Compose are installed
echo Step 2: Run the application
echo.
echo Press any key to continue with deployment...
pause >nul

echo.
echo Building and starting the application...
docker-compose up -d --build

echo.
echo Application should be running at: http://localhost:8000
echo.
echo To stop the application, run: docker-compose down
echo.
echo Press any key to exit...
pause >nul