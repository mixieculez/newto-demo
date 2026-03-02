# Newto - A demo for simple to-do tasks

Newto is a full-stack desktop todo demo app written in Python (Flask RESTful API, SQLite, SQLAlchemy ORM, and Tkinter GUI frontend).

It includes:
- Simple CRUD (create, read, update, delete) tasks.
- Persistent task state for completion
- RESTful API with basic HTTP status validation
- Desktop GUI via Tkinter

## Architecture

```
newto/
├── api/                    # Flask REST API Backend
│   └── app.py             # Flask application & routes
├── gui/                    # Tkinter GUI Frontend
│   └── main.py            # Desktop application interface
├── requirements.txt        # Python dependencies
├── .env                    # Environment configuration
└── start.sh               # Startup script
```

## Getting Started

### Installation

1. Clone the repository and open the directory:
```bash
cd newto-app
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Run

Start everything with one command:
```bash
./start.sh
```

Or, to manually start:
```bash
source .env
flask run
python gui/main.py
```
