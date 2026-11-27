@echo off
rem Start the catat. to-do list on http://127.0.0.1:8000
rem Uses the project virtualenv, so the right Django version is always loaded.
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Virtualenv tidak ditemukan. Jalankan dulu: py -3.14 -m venv .venv
    echo lalu: .venv\Scripts\python.exe -m pip install -r requirements.txt
    exit /b 1
)
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000 %*
