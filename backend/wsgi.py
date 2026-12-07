"""Ponto de entrada da aplicação (Gunicorn e `flask --app backend/wsgi.py`)."""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

from app import create_app  # noqa: E402  (o .env precisa ser lido antes)

app = create_app()
