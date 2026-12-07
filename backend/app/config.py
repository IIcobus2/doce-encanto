"""Configuração por ambiente, lida das variáveis de ambiente."""

import os
import secrets
from decimal import Decimal

from sqlalchemy.pool import NullPool


def normalizar_url_banco(url: str | None) -> str | None:
    """Direciona URLs `postgres://` e `postgresql://` para o driver psycopg 3."""
    if not url:
        return url
    for prefixo in ("postgres://", "postgresql://"):
        if url.startswith(prefixo):
            return "postgresql+psycopg://" + url.removeprefix(prefixo)
    return url


def _variavel(nome: str, padrao: str) -> str:
    """Valor da variável de ambiente; ausente ou vazia resulta no padrão."""
    return os.environ.get(nome) or padrao


class Config:
    """Configuração comum. Os valores são lidos no momento da criação da aplicação."""

    VARIAVEL_BANCO = "DATABASE_URL"

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "hide_parameters": True}

    def __init__(self) -> None:
        self.SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
        self.SQLALCHEMY_DATABASE_URI = normalizar_url_banco(os.environ.get(self.VARIAVEL_BANCO))
        self.TAXA_ENTREGA = Decimal(_variavel("TAXA_ENTREGA", "8.00"))
        self.ENDERECO_LOJA = _variavel("ENDERECO_LOJA", "Rua Fictícia, 100")


class DevConfig(Config):
    """Desenvolvimento local."""


class TestConfig(Config):
    """Testes automatizados (CSRF permanece ativo)."""

    TESTING = True
    VARIAVEL_BANCO = "TEST_DATABASE_URL"


class ProdConfig(Config):
    """Produção: exige a chave secreta e cookies somente por HTTPS."""

    SESSION_COOKIE_SECURE = True
    # Pooler do Supabase em modo transação: sem prepared statements e sem pool local
    # (cada instância serverless abriria o próprio pool; o pooler já reutiliza conexões).
    SQLALCHEMY_ENGINE_OPTIONS = {
        **Config.SQLALCHEMY_ENGINE_OPTIONS,
        "connect_args": {"prepare_threshold": None},
        "poolclass": NullPool,
    }

    def __init__(self) -> None:
        if not os.environ.get("SECRET_KEY"):
            raise RuntimeError("Defina a variável de ambiente SECRET_KEY em produção.")
        super().__init__()


CONFIGURACOES = {"development": DevConfig, "testing": TestConfig, "production": ProdConfig}
