"""Application factory da loja Doce Encanto."""

import logging
import os
from pathlib import Path

from flask import Flask, Response

from app.config import CONFIGURACOES
from app.extensions import csrf, db, login_manager
from app.formatacao import data_hora, moeda

PASTA_VIEW = Path(__file__).resolve().parents[2] / "frontend"

CABECALHOS_SEGURANCA = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    # img-src: "data:" para os ícones do CSS do Bootstrap e "https:" para fotos de produtos.
    "Content-Security-Policy": (
        "default-src 'self'; img-src 'self' data: https:; object-src 'none'; "
        "base-uri 'self'; form-action 'self'; frame-ancestors 'none'"
    ),
}


class _Aplicacao(Flask):
    def log_exception(self, exc_info) -> None:
        """Substituído pelo handler 500, que registra o erro sem dados pessoais."""


def create_app(nome_config: str | None = None) -> Flask:
    """Cria a aplicação com a configuração `development`, `testing` ou `production`."""
    nome_config = (
        nome_config or os.environ.get("APP_CONFIG") or os.environ.get("FLASK_ENV") or "development"
    )
    app = _Aplicacao(
        __name__,
        template_folder=str(PASTA_VIEW / "templates"),
        static_folder=str(PASTA_VIEW / "static"),
    )
    app.config.from_object(CONFIGURACOES[nome_config]())
    app.logger.setLevel(logging.INFO)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.entrar"
    login_manager.login_message = None
    csrf.init_app(app)

    from app.cli import registrar_comandos
    from app.controllers import admin, auth, carrinho, erros, pedidos, vitrine
    from app.services import carrinho as carrinho_service

    for modulo in (vitrine, carrinho, pedidos, auth, admin, erros):
        app.register_blueprint(modulo.bp)
    registrar_comandos(app)

    app.add_template_filter(moeda)
    app.add_template_filter(data_hora)

    @app.context_processor
    def dados_do_cabecalho() -> dict:
        return {"unidades_no_carrinho": carrinho_service.total_unidades()}

    @app.after_request
    def aplicar_cabecalhos_seguranca(resposta: Response) -> Response:
        resposta.headers.update(CABECALHOS_SEGURANCA)
        return resposta

    return app
