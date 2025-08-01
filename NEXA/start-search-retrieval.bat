@echo off
echo Starting DocuMind AI (Search Retrieval)...
echo.

cd /d "%~dp0..\Search_retrival_OB1"

REM Check if requirements are installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing Python dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Failed to install dependencies!
        pause
        exit /b 1
    )
)

echo Starting Streamlit app on http://localhost:8501
echo Press Ctrl+C to stop the service
echo.

streamlit run app.py --server.port 8501

pause
