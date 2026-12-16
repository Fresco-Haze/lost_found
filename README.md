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

## How it works

1. A student reports a lost or found item, optionally with a photo (JPG, PNG or WEBP).
2. CampusFind pairs the new item with opposite items in the same category.
3. Gemini compares title, description, location, date and category.
4. A match is saved as `pending`, and the person who lost the item gets an SMS if they gave a phone number.
5. An admin approves or rejects the match.

Matching runs in the background after each new report.

## Routes

| Route | Methods | Access | Purpose |
|---|---|---|---|
| `/register`, `/login` | GET, POST | Public | Create an account, sign in |
| `/logout` | GET | Public | Sign out |
| `/` | GET | Logged in | Browse, search and filter items |
| `/items` | GET | Logged in | Redirects to `/` |
| `/report_lost`, `/report_found` | GET, POST | Logged in | Report an item |
| `/item/<id>` | GET | Logged in | Item details |
| `/item/<id>/claim` | POST | Reporter or admin | Mark an item as claimed |
| `/item/<id>/delete` | POST | Item owner | Delete your item |
| `/my-items` | GET | Logged in | Your reports |
| `/profile` | GET, POST | Logged in | Edit name and phone |
| `/matches` | GET | Logged in | View matches |
| `/matches/<id>/status` | POST | Admin | Approve or reject a match |
| `/admin/` | GET | Admin | Dashboard and statistics |
| `/admin/item/<id>/edit` | GET, POST | Admin | Edit an item |
| `/admin/item/<id>/status` | POST | Admin | Change item status |
| `/admin/item/<id>/delete` | POST | Admin | Delete an item |
| `/admin/user/<id>/promote` | POST | Admin | Make a user an admin |
| `/admin/user/<id>/delete` | POST | Admin | Delete a user |

## Data model

- **User:** name, email, password hash, student ID, phone, role, admin and verified flags
- **Item:** title, description, category, status (`lost`, `found`, `claimed`), location, date, image, owner
- **Match:** a lost item, a found item and a status (`pending`, `approved`, `rejected`)

## Architecture

- `app.py`: application factory
- `config.py`: settings from environment variables
- `models.py`: `User`, `Item` and `Match` (SQLite through SQLAlchemy)
- `routes/`: blueprints for auth, items and admin
- `utils.py`: Gemini matching and SMS
- `templates/`, `static/`: Jinja2 pages and CSS

## Setup

```powershell
git clone https://github.com/Fresco-Haze/lost_found.git
cd lost_found
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Optionally create a `.env` file:

```
SECRET_KEY=
GEMINI_API_KEY=
AT_USERNAME=sandbox
AT_API_KEY=
```

Run the app:

```powershell
python app.py
```

For debug mode while developing, add `FLASK_DEBUG=1` to `.env`.

To add sample data: `python seed.py` (prints the test login once; set `SEED_PASSWORD` to choose the password)

To make a registered user an admin: `python -m scripts.make_admin user@students.ku.ac.ke` (log in again afterwards).

## Testing

The files in `scripts/` are manual checks, not an automated suite. Run one from the project root, for example `python -m scripts.test_sms`. Some call the real APIs, and `test_db_match` writes to the local database.

## Known limitations

- Email addresses are not verified, only the domain is checked
- Without `SECRET_KEY`, a random key is generated, so a restart logs everyone out
- Matching runs in a background thread, so a check is lost if the app stops
