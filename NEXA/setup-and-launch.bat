@echo off
echo ========================================
echo   tGPT - Team Guidance & Productive Tool
echo   Complete Setup and Launch Script
echo ========================================
echo.

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js is not installed!
    echo Please install Node.js from https://nodejs.org/
    echo.
    pause
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed!
    echo Please install Python from https://python.org/
    echo.
    pause
    exit /b 1
)

echo [INFO] Node.js and Python are installed. Proceeding with setup...
echo.

REM Setup tGPT Dashboard
echo [1/5] Setting up tGPT Dashboard...
cd /d "%~dp0"
if not exist "node_modules" (
    echo Installing React dependencies...
    npm install
    if errorlevel 1 (
        echo [ERROR] Failed to install dashboard dependencies!
        pause
        exit /b 1
    )
)

REM Setup NFR Analysis Platform
echo.
echo [2/5] Setting up NFR Analysis Platform...
cd /d "%~dp0..\NFR_OB4"
if exist "package.json" (
    if not exist "node_modules" (
        echo Installing NFR platform dependencies...
        npm install
        if errorlevel 1 (
            echo [WARNING] Failed to install NFR dependencies!
        )
    )
)

REM Setup Payload Generator
echo.
echo [3/5] Setting up Payload Generator...
cd /d "%~dp0..\PayloadGenerator_OB2"
if exist "package.json" (
    if not exist "node_modules" (
        echo Installing Payload Generator dependencies...
        npm install
        if errorlevel 1 (
            echo [WARNING] Failed to install Payload Generator dependencies!
        )
    )
)

REM Setup Search Retrieval (Streamlit)
echo.
echo [4/5] Setting up Search Retrieval System...
cd /d "%~dp0..\Search_retrival_OB1"
if exist "requirements.txt" (
    echo Installing Python dependencies for Search Retrieval...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [WARNING] Failed to install Search Retrieval dependencies!
    )
)

REM Setup Meeting Summarizer
echo.
echo [5/5] Setting up Meeting Summarizer...
cd /d "%~dp0..\MeetingSummarizer_OB3"
if exist "requirements.txt" (
    echo Installing Python dependencies for Meeting Summarizer...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [WARNING] Failed to install Meeting Summarizer dependencies!
    )
)

echo.
echo ========================================
echo   Setup Complete! Starting tGPT Dashboard...
echo ========================================
echo.

REM Start the main dashboard
cd /d "%~dp0"
echo Starting tGPT Dashboard on http://localhost:3000
echo.
echo You can now access:
echo   - tGPT Dashboard: http://localhost:3000
echo   - NFR Platform: http://localhost:3001 (when started)
echo   - Payload Generator: http://localhost:3002 (when started)
echo   - Search Retrieval: http://localhost:8501 (when started)
echo.

start "" npm run dev

echo.
echo Dashboard is starting in the background...
echo Close this window to stop the dashboard.
echo.
pause
