# CampusFind

**Author:** Jeremiah

A lost and found web app for Kenyatta University, built with Python and Flask.

Students report lost or found items with photos. CampusFind compares lost and found reports in the same category using Google Gemini, and texts the owner of the lost item about a new match through Africa's Talking.

**Status: prototype.** SMS uses the Africa's Talking sandbox by default.

## Features

- **Accounts:** registration and login limited to `@students.ku.ac.ke` addresses, with hashed passwords
- **Items:** report lost or found items with photos, search by title, filter by status or category
- **Matching:** Gemini scores each pair, and 70% confidence or higher creates a match. Without Gemini, or if a call fails, items in the same category are matched
- **Alerts:** SMS to the person who reported the item lost
- **Admin:** edit and delete items, promote and delete users, approve or reject matches

## Architecture

- `app.py`: application factory
- `config.py`: settings from environment variables
- `models.py`: `User`, `Item` and `Match` (SQLite through SQLAlchemy)
- `routes/`: blueprints for auth, items and admin
- `utils.py`: Gemini matching and SMS
- `templates/`, `static/`: Jinja2 pages and CSS

## Testing

The `test_*.py` files are manual scripts, not an automated suite. Some call the real APIs, and `test_db_match.py` writes to the local database.

## Usage

```
pip install flask flask-sqlalchemy python-dotenv requests google-genai
python app.py
```

Optional `.env` values: `SECRET_KEY`, `GEMINI_API_KEY`, `AT_USERNAME`, `AT_API_KEY`.

To add sample data: `python seed.py`
