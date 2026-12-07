"""Comandos administrativos: init-db, seed e criar-admin."""

from pathlib import Path

import click
from flask import Flask
from flask.cli import with_appcontext
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.services import auth_service
from app.services.excecoes import RegraNegocioError

PASTA_BANCO = Path(__file__).resolve().parents[2] / "database"


def executar_script(arquivo: str) -> None:
    """Executa um script SQL de `database/` (o próprio script controla a transação)."""
    sql = (PASTA_BANCO / arquivo).read_text(encoding="utf-8")
    try:
        with db.engine.connect().execution_options(
            isolation_level="AUTOCOMMIT", no_parameters=True
        ) as conexao:
            conexao.exec_driver_sql(sql)
    except SQLAlchemyError as erro:
        causa = getattr(erro, "orig", erro)
        raise click.ClickException(f"Falha ao executar {arquivo}: {causa}") from erro


@click.command("init-db")
@with_appcontext
def init_db() -> None:
    """Cria o esquema a partir de database/schema.sql (banco vazio)."""
    executar_script("schema.sql")
    click.echo("Esquema criado.")


@click.command("seed")
@with_appcontext
def seed() -> None:
    """Carrega o catálogo fictício de database/seed.sql."""
    executar_script("seed.sql")
    click.echo("Dados de exemplo carregados.")


@click.command("criar-admin")
@with_appcontext
def criar_admin() -> None:
    """Cria uma conta com perfil ADMIN (RN018)."""
    nome = click.prompt("Nome")
    email = click.prompt("E-mail")
    senha = click.prompt("Senha", hide_input=True, confirmation_prompt="Confirme a senha")
    try:
        usuario = auth_service.criar_administrador(nome, email, senha)
    except RegraNegocioError as erro:
        raise click.ClickException(str(erro)) from erro
    click.echo(f"Administrador criado: {usuario.email}")


def registrar_comandos(app: Flask) -> None:
    for comando in (init_db, seed, criar_admin):
        app.cli.add_command(comando)
