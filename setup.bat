@echo off
REM Script to create and activate virtual environment on Windows
REM This script creates a venv, activates it, and installs dependencies

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ✓ Virtual environment configured successfully
echo.
echo To activate the virtual environment in the future, run:
echo   venv\Scripts\activate.bat
echo.
echo To deactivate the virtual environment:
echo   deactivate
echo.
echo To run the script:
echo   python resize_images.py
echo.
pause
