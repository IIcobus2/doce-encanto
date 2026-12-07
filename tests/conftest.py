"""Infraestrutura de testes: PostgreSQL descartável criado a partir de database/schema.sql.

Com `TEST_DATABASE_URL` definida (CI), o servidor indicado é usado; sem ela, um servidor
local temporário é iniciado pelo pacote pgserver. Em ambos os casos os testes trabalham em
bancos recém-criados e removidos ao final, sem tocar em dados existentes.
"""

import os
import re
import uuid
from contextlib import contextmanager
from decimal import Decimal
from pathlib import Path

import psycopg
import pytest
from psycopg.conninfo import make_conninfo
from sqlalchemy.engine import make_url

from app import create_app
from app.config import normalizar_url_banco
from app.extensions import db
from app.models.categoria import Categoria
from app.models.produto import Produto
from app.services import auth_service

RAIZ = Path(__file__).resolve().parents[1]
SENHA = "senha1234"


def ler_sql(caminho: str) -> str:
    return (RAIZ / caminho).read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def url_servidor(tmp_path_factory):
    url = os.environ.get("TEST_DATABASE_URL")
    if url:
        yield url
        return
    import pgserver

    servidor = pgserver.get_server(tmp_path_factory.mktemp("pgdata"), cleanup_mode="stop")
    yield servidor.get_uri()
    servidor.cleanup()


@pytest.fixture(scope="session")
def criar_banco(url_servidor):
    """Gerenciador de contexto que cria um banco vazio e o remove ao sair."""
    base = make_url(url_servidor).set(drivername="postgresql")
    admin = base.render_as_string(hide_password=False)

    @contextmanager
    def _criar():
        nome = f"doce_teste_{uuid.uuid4().hex[:12]}"
        with psycopg.connect(admin, autocommit=True) as conexao:
            conexao.execute(f"CREATE DATABASE {nome} ENCODING 'UTF8' TEMPLATE template0")
        try:
            yield make_conninfo(admin, dbname=nome), base.set(database=nome)
        finally:
            with psycopg.connect(admin, autocommit=True) as conexao:
                conexao.execute(f"DROP DATABASE {nome} WITH (FORCE)")

    return _criar


@pytest.fixture(scope="session")
def banco(criar_banco):
    """URL SQLAlchemy do banco da sessão, com o esquema oficial."""
    with criar_banco() as (conninfo, url):
        with psycopg.connect(conninfo, autocommit=True) as conexao:
            conexao.execute(ler_sql("database/schema.sql"))
        yield normalizar_url_banco(url.render_as_string(hide_password=False))


@pytest.fixture
def app(banco, monkeypatch):
    monkeypatch.setenv("TEST_DATABASE_URL", banco)
    aplicacao = create_app("testing")
    yield aplicacao
    with aplicacao.app_context():
        db.session.execute(db.text("TRUNCATE usuario, categoria RESTART IDENTITY CASCADE"))
        db.session.commit()
        db.engine.dispose()


@pytest.fixture
def cliente(app):
    return app.test_client()


@pytest.fixture
def obter_token(cliente):
    """Lê o token CSRF de um formulário renderizado pela aplicação."""

    def _obter(url: str = "/entrar") -> str:
        html = cliente.get(url).get_data(as_text=True)
        return re.search(r'name="csrf_token"[^>]*value="([^"]+)"', html).group(1)

    return _obter


@pytest.fixture
def enviar(cliente, obter_token):
    """POST com token CSRF válido."""

    def _enviar(url: str, dados: dict | None = None, **opcoes):
        return cliente.post(url, data={**(dados or {}), "csrf_token": obter_token()}, **opcoes)

    return _enviar


@pytest.fixture
def criar_usuario(app):
    """Cria uma conta fictícia diretamente pelo serviço."""

    def _criar(email="cliente@exemplo.com", admin=False, ativo=True, nome="Cliente Teste"):
        with app.app_context():
            funcao = auth_service.criar_administrador if admin else auth_service.cadastrar_cliente
            usuario = funcao(nome, email, SENHA)
            usuario.ativo = ativo
            db.session.commit()
            return usuario.id

    return _criar


@pytest.fixture
def autenticar(enviar, criar_usuario):
    """Cria a conta, entra com ela e devolve o identificador."""

    def _autenticar(email="cliente@exemplo.com", admin=False) -> int:
        usuario_id = criar_usuario(email=email, admin=admin)
        assert enviar("/entrar", {"email": email, "senha": SENHA}).status_code == 303
        return usuario_id

    return _autenticar


@pytest.fixture
def criar_produto(app):
    """Cria um produto fictício (e a categoria, se ainda não existir)."""

    def _criar(
        nome="Brigadeiro tradicional",
        preco="4.50",
        estoque=10,
        categoria="Brigadeiros",
        ativo=True,
        categoria_ativa=True,
    ) -> int:
        with app.app_context():
            existente = db.session.scalar(db.select(Categoria).where(Categoria.nome == categoria))
            produto = Produto(
                categoria=existente or Categoria(nome=categoria, ativa=categoria_ativa),
                nome=nome,
                preco=Decimal(preco),
                estoque=estoque,
                ativo=ativo,
            )
            db.session.add(produto)
            db.session.commit()
            return produto.id

    return _criar


@pytest.fixture
def consultar(app):
    """Valor único lido diretamente do banco."""

    def _consultar(sql: str, **parametros):
        with app.app_context():
            return db.session.scalar(db.text(sql), parametros)

    return _consultar


@pytest.fixture
def executar(app):
    """Alteração feita diretamente no banco."""

    def _executar(sql: str, **parametros) -> None:
        with app.app_context():
            db.session.execute(db.text(sql), parametros)
            db.session.commit()

    return _executar
