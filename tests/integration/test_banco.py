"""Esquema do banco e comandos de linha."""

import psycopg
from click.testing import Result
from conftest import ler_sql
from sqlalchemy import func, select

from app import create_app
from app.config import normalizar_url_banco
from app.extensions import db
from app.models.enums import Perfil
from app.models.usuario import Usuario


def test_validacao_do_schema(criar_banco):
    """CT060 — validacao_schema.sql termina com "VALIDAÇÃO CONCLUÍDA"."""
    avisos: list[str] = []
    with criar_banco() as (conninfo, _url):
        with psycopg.connect(conninfo, autocommit=True) as conexao:
            conexao.add_notice_handler(lambda aviso: avisos.append(aviso.message_primary))
            for script in (
                "database/schema.sql",
                "database/seed.sql",
                "tests/database/validacao_schema.sql",
            ):
                conexao.execute(ler_sql(script))
    assert any(aviso.startswith("VALIDAÇÃO CONCLUÍDA") for aviso in avisos)


def test_comandos_cli(criar_banco, monkeypatch):
    """CT009 — init-db, seed e criar-admin em um banco vazio (T03, RN013, RN014, RN018)."""
    with criar_banco() as (_conninfo, url):
        monkeypatch.setenv(
            "TEST_DATABASE_URL", normalizar_url_banco(url.render_as_string(hide_password=False))
        )
        app = create_app("testing")
        cli = app.test_cli_runner()

        def criar_admin(email: str, senha: str) -> Result:
            return cli.invoke(
                args=["criar-admin"], input=f"Admin Teste\n{email}\n{senha}\n{senha}\n"
            )

        assert cli.invoke(args=["init-db"]).exit_code == 0
        assert cli.invoke(args=["seed"]).exit_code == 0
        assert cli.invoke(args=["init-db"]).exit_code != 0  # banco já tem o esquema

        criado = criar_admin(" Admin@Exemplo.com ", "abcd1234")
        assert criado.exit_code == 0, criado.output
        assert "abcd1234" not in criado.output
        assert criar_admin("admin@exemplo.com", "abcd1234").exit_code != 0
        assert criar_admin("outro@exemplo.com", "fraca").exit_code != 0

        with app.app_context():
            assert db.session.scalar(db.text("SELECT count(*) FROM produto")) == 10
            assert db.session.scalar(select(func.count(Usuario.id))) == 1
            admin = db.session.scalar(select(Usuario))
            assert (admin.email, admin.perfil) == ("admin@exemplo.com", Perfil.ADMIN)
            db.engine.dispose()
