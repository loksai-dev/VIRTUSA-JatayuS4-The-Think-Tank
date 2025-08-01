@echo off
color 0A
echo.
echo  ████████╗ ██████╗ ██████╗ ████████╗
echo  ╚══██╔══╝██╔════╝ ██╔══██╗╚══██╔══╝
echo     ██║   ██║  ███╗██████╔╝   ██║   
echo     ██║   ██║   ██║██╔═══╝    ██║   
echo     ██║   ╚██████╔╝██║        ██║   
echo     ╚═╝    ╚═════╝ ╚═╝        ╚═╝   
echo.
echo  Team Guidance ^& Productive Tool
echo  ================================
echo.

:MENU
echo Please select an option:
echo.
echo [1] Launch tGPT Dashboard (Main Interface)
echo [2] Start DocuMind AI (Search Retrieval)
echo [3] Start NFR Analysis Platform
echo [4] Start Payload Generator
echo [5] Open Meeting Summarizer
echo [6] Start All Services
echo [7] Setup All Dependencies
echo [8] Exit
echo.
set /p choice="Enter your choice (1-8): "

if "%choice%"=="1" goto DASHBOARD
if "%choice%"=="2" goto SEARCH
if "%choice%"=="3" goto NFR
if "%choice%"=="4" goto PAYLOAD
if "%choice%"=="5" goto MEETING
if "%choice%"=="6" goto ALL
if "%choice%"=="7" goto SETUP
if "%choice%"=="8" goto EXIT
echo Invalid choice. Please try again.
goto MENU

:DASHBOARD
echo.
echo Starting tGPT Dashboard...
call start-dashboard.bat
goto MENU

:SEARCH
echo.
echo Starting DocuMind AI...
start "DocuMind AI" cmd /k "start-search-retrieval.bat"
goto MENU

:NFR
echo.
echo Starting NFR Analysis Platform...
start "NFR Platform" cmd /k "start-nfr-platform.bat"
goto MENU

:PAYLOAD
echo.
echo Starting Payload Generator...
start "Payload Generator" cmd /k "start-payload-generator.bat"
goto MENU

:MEETING
echo.
echo Opening Meeting Summarizer...
call start-meeting-summarizer.bat
goto MENU

:ALL
echo.
echo Starting all services...
echo This will open multiple terminal windows.
echo.
echo [1/4] Starting tGPT Dashboard...
start "tGPT Dashboard" cmd /k "start-dashboard.bat"
timeout /t 2 /nobreak >nul

echo [2/4] Starting DocuMind AI...
start "DocuMind AI" cmd /k "start-search-retrieval.bat"
timeout /t 2 /nobreak >nul

echo [3/4] Starting NFR Analysis Platform...
start "NFR Platform" cmd /k "start-nfr-platform.bat"
timeout /t 2 /nobreak >nul

echo [4/4] Starting Payload Generator...
start "Payload Generator" cmd /k "start-payload-generator.bat"
timeout /t 2 /nobreak >nul

echo.
echo All services are starting!
echo Access URLs:
echo   - tGPT Dashboard: http://localhost:3000
echo   - DocuMind AI: http://localhost:8501
echo   - NFR Platform: http://localhost:3001
echo   - Payload Generator: http://localhost:3002
echo.
goto MENU

:SETUP
echo.
echo Setting up all dependencies...
call setup-and-launch.bat
goto MENU

:EXIT
echo.
echo Thank you for using tGPT!
echo.
pause
exit

:ERROR
echo.
echo An error occurred. Please check the individual service scripts.
pause
goto MENU
