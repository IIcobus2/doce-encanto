"""Página inicial provisória, aviso de privacidade e verificação de saúde."""

from flask import Blueprint, current_app, render_template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db

bp = Blueprint("vitrine", __name__)


@bp.get("/")
def inicio():
    return render_template("vitrine/inicio.html")


@bp.get("/privacidade")
def privacidade():
    return render_template("vitrine/privacidade.html")


@bp.get("/saude")
def saude():
    """Usada para conferir a implantação: aplicação no ar e banco acessível."""
    try:
        db.session.execute(text("SELECT 1"))
    except SQLAlchemyError as erro:
        current_app.logger.error("Banco indisponível: %s", type(erro).__name__)
        return {"status": "indisponivel"}, 503
    return {"status": "ok"}
