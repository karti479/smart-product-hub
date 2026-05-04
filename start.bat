@echo off
REM Smart Product Hub - Windows Startup Script
REM Starts backend and frontend

setlocal enabledelayedexpansion

echo ========================================
echo  Smart Product Knowledge Hub
echo ========================================

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [!] Python 3 not found. Download from https://www.python.org/
    exit /b 1
)

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo [!] Node.js not found. Download from https://nodejs.org/
    exit /b 1
)

echo [OK] Python and Node.js found

REM Setup Backend
echo.
echo Setting up backend...
cd backend

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -q -r requirements.txt

if not exist .env (
    copy .env.example .env
    echo [!] Created .env - please add ANTHROPIC_API_KEY in .env file
)

echo.
echo Starting backend on http://0.0.0.0:8000...
start cmd /k "python -m uvicorn main:app --host 0.0.0.0 --port 8000"

REM Setup Frontend
echo.
cd ..\frontend

if not exist node_modules (
    echo Installing dependencies...
    call npm install
)

echo Starting frontend on http://localhost:3000...
start cmd /k "npm start"

echo.
echo All services started!
echo Frontend: http://localhost:3000
echo Backend API: http://0.0.0.0:8000
echo API Docs: http://localhost:8000/docs

pause
