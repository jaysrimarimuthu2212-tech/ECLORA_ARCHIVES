# ÉCLORA Cosmic Archives
Windows: Extract All, then double-click run.bat (Python 3.10+, internet for first run).
VS Code terminal (folder containing manage.py):
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py load_history
    python manage.py runserver
Open http://127.0.0.1:8000/   Tests: python manage.py test

API: /api/search/?q=  /api/incidents/  /api/incidents/<id>/  /api/timeline/?year=  /api/achievements/  /api/missions/compare/?first=1&second=2

Not built yet: AI assistant, agency/planet APIs, separate models for each type, detailed history/impact/facts per event,
saving external results, NASA API. Sources are Wikipedia pages; verify before academic use.
