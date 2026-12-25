# Shadow ID Generator

A Flask web app that generates random name suggestions in this format:

`Shadow_Ab12X9qP`

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000`.

## Deploy to Python hosting

- Install command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- The included `Procfile` contains the same start command.
- The app listens on the hosting platform's `PORT` environment variable.

## Scope

This generates names only. It does not register Free Fire accounts, automate guest-account creation, or connect to game servers.
