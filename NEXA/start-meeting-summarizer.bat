@echo off
echo Opening AI Meeting Summarizer...
echo.

REM Get the full path to the HTML file
set "HTML_FILE=%~dp0..\MeetingSummarizer_OB3\meeting_summarizer.html"

REM Check if file exists
if not exist "%HTML_FILE%" (
    echo Error: Meeting Summarizer HTML file not found!
    echo Expected location: %HTML_FILE%
    pause
    exit /b 1
)

echo Opening Meeting Summarizer in your default browser...
start "" "%HTML_FILE%"

echo Meeting Summarizer opened successfully!
pause
