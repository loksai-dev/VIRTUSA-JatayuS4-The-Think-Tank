@echo off
echo ========================================
echo   tGPT - Launch All Services Script
echo ========================================
echo.

echo This script will start all tGPT services in separate windows
echo.

REM Launch tGPT Dashboard
echo [1/4] Starting tGPT Dashboard...
start "tGPT Dashboard" cmd /k "cd /d \"%~dp0\" && npm run dev"
timeout 3

REM Launch Search Retrieval
echo [2/4] Starting DocuMind AI (Search Retrieval)...
start "DocuMind AI" cmd /k "cd /d \"%~dp0..\Search_retrival_OB1\" && streamlit run app.py --server.port 8501"
timeout 3

REM Launch NFR Platform
echo [3/4] Starting NFR Analysis Platform...
start "NFR Platform" cmd /k "cd /d \"%~dp0..\NFR_OB4\" && npm run dev:3001"
timeout 3

REM Launch Payload Generator
echo [4/4] Starting Payload Generator...
start "Payload Generator" cmd /k "cd /d \"%~dp0..\PayloadGenerator_OB2\" && npm run dev"
timeout 3

echo.
echo All services are starting in separate windows...
echo.
echo Access URLs:
echo   - tGPT Dashboard: http://localhost:5173
echo   - DocuMind AI: http://localhost:8501  
echo   - NFR Platform: http://localhost:3001
echo   - Payload Generator: http://localhost:3002
echo.
echo Meeting Summarizer can be accessed via the dashboard
echo.

REM Open main dashboard in browser
timeout 5
start "" "http://localhost:5173"

echo Dashboard opened in your default browser
echo Close individual CMD windows to stop each service
echo.
pause
