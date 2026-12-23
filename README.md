# Subtitle Translator

Early Flask prototype for a subtitle translator web app.

## Status

This repository currently contains the application scaffold: a Flask server, a placeholder welcome page, and deployment configuration for Render. Subtitle upload and translation are not implemented yet.

## What is in the repo

- `app.py` — Flask app with CORS enabled
  - `GET /` renders `templates/index.html`
  - `POST /upload` accepts a `file` field and returns a placeholder response naming the uploaded file
- `templates/index.html` — placeholder welcome page
- `requirements.txt` — Flask, Flask-CORS, and Gunicorn
- `render.yaml` — Render web service configuration (Gunicorn start command)
- `runtime.txt` — Python runtime version

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

The development server runs on port 5000 by default, or on the `PORT` environment variable if set.

## Author

[Sujal Shaw](https://github.com/sujal-shaw1)
