"""Páginas de erro amigáveis (403, 404, 500 e sessão expirada), sem detalhes técnicos."""

import secrets
import traceback

from flask import Blueprint, current_app, render_template, request
from flask_wtf.csrf import CSRFError

from app.extensions import db

bp = Blueprint("erros", __name__)


@bp.app_errorhandler(403)
def acesso_negado(_erro):
    return render_template("erros/403.html"), 403


@bp.app_errorhandler(404)
def nao_encontrada(_erro):
    return render_template("erros/404.html"), 404


@bp.app_errorhandler(405)
def metodo_nao_permitido(erro):
    cabecalhos = {"Allow": ", ".join(erro.valid_methods or [])}
    return render_template("erros/404.html"), 405, cabecalhos


@bp.app_errorhandler(CSRFError)
def sessao_expirada(_erro):
    return render_template("erros/csrf.html"), 400


@bp.app_errorhandler(500)
def erro_inesperado(erro):
    codigo = secrets.token_hex(4).upper()
    original = getattr(erro, "original_exception", None) or erro
    # Somente tipo e pilha: a mensagem da exceção pode conter dados pessoais.
    current_app.logger.error(
        "Erro inesperado codigo=%s metodo=%s rota=%s tipo=%s\n%s",
        codigo,
        request.method,
        request.url_rule,
        type(original).__name__,
        "".join(traceback.format_tb(original.__traceback__)),
    )
    db.session.rollback()
    # Renderização sem processadores de contexto: não consulta o usuário nem o banco.
    modelo = current_app.jinja_env.get_template("erros/500.html")
    return modelo.render(codigo=codigo), 500
