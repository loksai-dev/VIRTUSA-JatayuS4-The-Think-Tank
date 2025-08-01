@echo off
echo Starting Payload Generator...
echo.

cd /d "%~dp0..\PayloadGenerator_OB2"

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

echo Starting Payload Generator on http://localhost:3002
echo Press Ctrl+C to stop the service
echo.

npm run dev

pause
