# Weather App (Django)

A small, minimal Django project that fetches current weather for a given city and stores recent searches.

**Tech Stack:**

- **Language:** Python
- **Web framework:** Django (generated with Django 5.2.8)
- **HTTP client:** `requests` (used to call OpenWeatherMap API)
- **Database:** SQLite (default Django `db.sqlite3`)
- **Frontend:** Django templates (HTML) + CSS

**API used:**

- OpenWeatherMap Current Weather Data API (`https://api.openweathermap.org/data/2.5/weather`).

Quick overview

- The main view is `main.views.index`, which calls OpenWeatherMap and saves searches to the `SearchHistory` model.
- Recent searches are shown on the index page (`main/templates/index.html`).

Getting started (local development)

1. Ensure you have Python 3.10+ installed.
2. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install required packages:

```powershell
pip install django==5.2.8 requests
```

4. Run migrations and start the dev server:

```powershell
python manage.py migrate
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` in your browser and try searching for a city.

Project structure (top-level)

- `manage.py` — Django management script
- `weather/` — Django project settings and WSGI/ASGI
- `main/` — app: models, views, templates, static
- `db.sqlite3` — SQLite database (development)

Enjoy exploring the project!
