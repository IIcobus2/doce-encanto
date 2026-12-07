"""Regras puras de autenticação, sem banco de dados."""

import pytest

from app.config import normalizar_url_banco
from app.controllers.auth import caminho_interno
from app.models.enums import Perfil
from app.models.usuario import Usuario
from app.services.auth_service import normalizar_email, senha_valida


@pytest.mark.parametrize(
    ("senha", "esperado"),
    [
        ("abc1234", False),
        ("abcdefgh", False),
        ("12345678", False),
        ("abcd1234", True),
        ("abcd12345", True),
        ("", False),
    ],
)
def test_politica_de_senha(senha, esperado):
    """CT011 — valores-limite da política de senha (RN014)."""
    assert senha_valida(senha) is esperado


def test_normalizacao_de_email():
    """CT010 — e-mail sem espaços e em minúsculas (RN013)."""
    assert normalizar_email("  Cliente@Exemplo.COM ") == "cliente@exemplo.com"


@pytest.mark.parametrize("destino", ["/", "/admin", "/pedidos/finalizar?x=1"])
def test_next_interno_e_aceito(destino):
    """CT014 — caminhos internos são aceitos."""
    assert caminho_interno(destino) == destino


@pytest.mark.parametrize(
    "destino",
    [
        None,
        "",
        "https://malicioso.exemplo",
        "//malicioso.exemplo",
        "/\\malicioso.exemplo",
        "/\t/malicioso.exemplo",
        "javascript:alert(1)",
        "admin",
    ],
)
def test_next_externo_e_ignorado(destino):
    """CT014 — destinos externos ou ambíguos são recusados."""
    assert caminho_interno(destino) is None


def test_senha_armazenada_como_hash():
    """CT009 — somente o hash com sal é guardado (RNF004)."""
    usuario = Usuario(perfil=Perfil.CLIENTE)
    usuario.definir_senha("abcd1234")
    assert usuario.senha_hash != "abcd1234"
    assert usuario.verificar_senha("abcd1234")
    assert not usuario.verificar_senha("abcd1235")
    assert not usuario.eh_admin()


@pytest.mark.parametrize("prefixo", ["postgres://", "postgresql://", "postgresql+psycopg://"])
def test_url_do_banco_usa_psycopg(prefixo):
    """RNF013 — a URL fornecida pelo provedor é direcionada ao driver psycopg 3."""
    assert normalizar_url_banco(prefixo + "u@h/db") == "postgresql+psycopg://u@h/db"
