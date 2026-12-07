"""Páginas públicas, erros, cabeçalhos, saúde e configuração."""

import logging

import pytest
from sqlalchemy.exc import OperationalError

from app import create_app
from app.extensions import db


@pytest.mark.parametrize("url", ["/", "/cadastro", "/entrar", "/privacidade", "/saude"])
def test_paginas_publicas_e_cabecalhos(cliente, url):
    """CT017 — respostas com cabeçalhos de segurança (docs/06 §8)."""
    resposta = cliente.get(url)
    assert resposta.status_code == 200
    assert resposta.headers["X-Content-Type-Options"] == "nosniff"
    assert resposta.headers["X-Frame-Options"] == "DENY"
    assert resposta.headers["Referrer-Policy"]
    assert "default-src 'self'" in resposta.headers["Content-Security-Policy"]


def test_cookie_de_sessao(cliente):
    """CT017 — cookie HttpOnly e SameSite=Lax (RNF005)."""
    cookie = cliente.get("/entrar").headers["Set-Cookie"]
    assert "HttpOnly" in cookie
    assert "SameSite=Lax" in cookie


def test_paginas_404_e_405(cliente):
    """CT050 — páginas amigáveis para endereço ou método inválido (RNF012)."""
    inexistente = cliente.get("/nao-existe")
    assert inexistente.status_code == 404
    assert "Página não encontrada." in inexistente.get_data(as_text=True)
    metodo = cliente.get("/sair")
    assert metodo.status_code == 405
    assert "POST" in metodo.headers["Allow"]


def test_erro_inesperado_sem_dados_pessoais(app, cliente, caplog):
    """CT050 — página 500 com código e log sem a mensagem da exceção (RNF011, RNF012)."""

    # Montado em tempo de execução para não aparecer no código-fonte exibido pela pilha.
    dado_pessoal = "@".join(["pessoa", "exemplo.com"])

    @app.get("/falha")
    def falha():
        raise RuntimeError(dado_pessoal)

    app.testing = False
    with caplog.at_level(logging.ERROR):
        resposta = cliente.get("/falha")
    assert resposta.status_code == 500
    html = resposta.get_data(as_text=True)
    assert "Algo deu errado do nosso lado." in html
    assert dado_pessoal not in html
    codigo = html.split("(Código: ")[1].split(")")[0]
    assert codigo in caplog.text
    assert "RuntimeError" in caplog.text
    assert dado_pessoal not in caplog.text


def test_saude_sem_banco(app, cliente, monkeypatch):
    """CT050 — /saude responde 503 quando o banco falha."""

    def falhar(*_args, **_kwargs):
        raise OperationalError("SELECT 1", {}, Exception("fora do ar"))

    monkeypatch.setattr(db.session, "execute", falhar)
    assert cliente.get("/saude").status_code == 503
    monkeypatch.undo()


def test_producao_exige_secret_key(monkeypatch):
    """RNF013 — produção não inicia sem SECRET_KEY."""
    monkeypatch.delenv("SECRET_KEY", raising=False)
    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app("production")


def test_producao_usa_cookie_seguro(monkeypatch):
    """RNF005 — cookie Secure em produção."""
    monkeypatch.setenv("SECRET_KEY", "chave-somente-de-teste")
    monkeypatch.setenv("DATABASE_URL", "postgresql://u@localhost/db")
    app = create_app("production")
    assert app.config["SESSION_COOKIE_SECURE"] is True
    assert not app.debug
