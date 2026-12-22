@echo off
setlocal
cd /d "%~dp0"
set "pythonDir=%LocalAppData%\Programs\Python\Python313"
if exist "%pythonDir%\pythonw.exe" (
    start "" "%pythonDir%\pythonw.exe" -m battleship.gui --agent Human
    exit /b
)
python -m battleship.gui --agent Human
if errorlevel 1 pause
