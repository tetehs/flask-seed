# flask-seed

Languages: English | [Português (BR)](README.pt-BR.md)

A minimal starter structure for organizing Flask projects with HTML, CSS, and optional JavaScript.

## Project Structure

```text
.
├── app.py              # Application entry point (kept minimal)
├── sql.py              # Database connection and helpers (SQLite)
├── routes/             # Routes separated into Blueprints
│   ├── __init__.py
│   └── main.py
├── templates/          # HTML templates (Jinja2)
│   ├── base.html
│   └── index.html
├── static/             # Front-end assets: CSS, JS, images, and icons
│   ├── css/style.css
│   ├── js/main.js
│   ├── img/
│   └── icons/
├── requirements.txt    # Core project dependencies
├── .env.example        # Environment variables template
├── .env                # Secrets, passwords, IPs, and sensitive data (do not commit)
└── .gitignore          # Ignores .env, venv, cache, and local files
```

## Project Conventions

- **`app.py`**: keep this file strictly as the application entry point. Avoid piling up logic here; only load `.env`, create the Flask app, and register blueprints from `routes/`.
- **`routes/`**: holds the application routes as Flask Blueprints, registered in `app.py`. If you rename this folder to match your project name, use a **single lowercase word without spaces or `.py`** (e.g. `store/`). Avoid naming it `instance`, as Flask reserves `instance/` for local files and the database.
- **`sql.py`**: centralizes the database connection. SQLite is stored by default at `instance/app.db` (or at the path configured via `DATABASE_PATH`).
- **`static/`**: stores all front-end assets (`css/`, `js/`, `img/`, `icons/`, etc.).
- **`templates/`**: stores the HTML templates.
- **`requirements.txt`**: core Flask dependencies.
- **`.env`**: stores secret keys, passwords, IPs, and sensitive configuration. Always copy `.env.example` to `.env` locally and never commit `.env` to Git.

## Getting Started

1. Copy this folder to your new project (or clone the repository).
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   On Linux/macOS:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure your `.env` file using `.env.example` as a reference.
5. Run the application:
   ```bash
   python app.py
   ```
