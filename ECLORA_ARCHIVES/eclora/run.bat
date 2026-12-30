@echo off
cd /d "%~dp0"
if not exist venv python -m venv venv
call venv\Scripts\activate
python -m pip install -r requirements.txt || goto end
python manage.py migrate || goto end
python manage.py load_history || goto end
echo Open http://127.0.0.1:8000/
python manage.py runserver
:end
pause
