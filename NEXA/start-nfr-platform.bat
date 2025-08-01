@echo off
echo Starting NFR Analysis Platform...
echo.

cd /d "%~dp0..\NFR_OB4"

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    npm install
    if errorlevel 1 (
        echo Failed to install dependencies!
        pause
        exit /b 1
    )
)

echo Starting NFR Platform on http://localhost:3001
echo Press Ctrl+C to stop the service
echo.

npm run dev:3001

pause
