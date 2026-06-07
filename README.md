# Flask CS50 Practice Project

A small Flask web application that combines several CS50-style exercises into one project. It demonstrates routing, templates, form handling, sessions, SQLite queries, JSON responses, and basic client-side search.

## Features

- Greeting form with dynamic template rendering
- Frosh IMs registration form backed by SQLite
- Registrant overview with deregistration support
- TV show search endpoint returning JSON for Ajax requests
- Simple login/logout flow using Flask sessions
- Book store example with a session-based shopping cart

## Tech Stack

- Python
- Flask
- SQLite
- HTML/Jinja templates
- CSS
- JavaScript for asynchronous search

## Project Structure

```text
.
|-- app.py
|-- requirements.txt
|-- README.md
|-- froshims.db
|-- shows.db
|-- store.db
|-- static/
|   |-- cat.jpg
|   `-- styles.css
`-- templates/
    |-- layout.html
    |-- index.html
    |-- register.html
    |-- registrants.html
    |-- shows.html
    |-- books.html
    `-- cart.html
```

## Getting Started

### 1. Clone the repository

```powershell
git clone https://github.com/Maxi3010/flask_cs50.git
cd flask_cs50
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the application

For local development, you can set a Flask session secret before starting the app:

```powershell
$env:FLASK_SECRET_KEY = "replace-with-a-local-development-secret"
```

```powershell
flask --app app run --debug
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

## Database Notes

The project uses local SQLite database files:

- `froshims.db` stores sports registrations
- `shows.db` stores TV show data used by the search example
- `store.db` stores book data for the cart example

The `registrants` table is created automatically when the application starts if it does not already exist.

## Security Notes

- The app uses `FLASK_SECRET_KEY` for Flask sessions and falls back to `"dev"` only for local practice runs.
- The project is intended for learning and is not configured as a production deployment.
- SQLite database files are included as small sample datasets for the CS50-style exercises.

## Purpose

This repository is intended as a learning project for practicing Flask fundamentals through small, focused examples inspired by CS50 web programming exercises.
