"""Ponto de entrada na Vercel: expõe a instância `app` do Flask."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from app import create_app  # noqa: E402  (depende do caminho acima)

app = create_app("production")
