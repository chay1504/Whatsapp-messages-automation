@echo off
title WhatsApp Bulk Sender
echo ================================================
echo       WhatsApp Bulk Message Sender
echo              Python Desktop App
echo ================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

:: Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

:: Activate venv
call venv\Scripts\activate.bat

:: Install dependencies if needed
if not exist "venv\Lib\site-packages\customtkinter" (
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo.
echo Starting WhatsApp Bulk Sender...
echo.
python main.py
pause
