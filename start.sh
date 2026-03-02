# !/bin/bash
source .env

# Grab the PID of Flask to kill it later
flask run &
FLASK_PID=$!

# Run app GUI
python gui/main.py

# Kill Flask when the GUI is closed
kill $FLASK_PID 2>/dev/null || true