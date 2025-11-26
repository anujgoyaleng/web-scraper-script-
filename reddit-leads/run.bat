@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat 2>nul
if errorlevel 1 (
    echo Virtual environment not found, trying global python...
)

python src/main.py >> logs/output.log 2>&1
