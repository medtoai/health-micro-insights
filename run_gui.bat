@echo off
setlocal
cd /d "%~dp0"

REM If a virtual environment exists, use it; otherwise use system Python
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" gui_micro_insights.py
) else (
  python gui_micro_insights.py
)

pause
