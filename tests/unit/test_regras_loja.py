"""Regras isoladas da loja, sem banco de dados."""

from datetime import UTC, datetime
from decimal import Decimal

import pytest
from flask import Flask

from app.formatacao import data_hora, moeda
from app.models.categoria import Categoria
from app.models.enums import FormaPagamento, Modalidade, StatusPedido
from app.models.pedido import ItemPedido, Pedido
from app.models.produto import Produto
from app.services import carrinho
from app.services.excecoes import RegraNegocioError


def produto(estoque=10, ativo=True, categoria_ativa=True) -> Produto:
    return Produto(
        id=1,
        nome="Doce",
        preco=Decimal("4.50"),
        estoque=estoque,
        ativo=ativo,
        categoria=Categoria(nome="Teste", ativa=categoria_ativa),
    )


@pytest.mark.parametrize(
    ("dados", "esperado"),
    [
        ({}, True),
        ({"estoque": 0}, False),
        ({"ativo": False}, False),
        ({"categoria_ativa": False}, False),
    ],
)
def test_disponibilidade(dados, esperado):
    """CT03 — disponível somente se ativo, de categoria ativa e com estoque."""
    assert produto(**dados).esta_disponivel() is esperado


def test_limites_do_carrinho():
    """CT11 — de 1 até min(estoque, 20) (RN02)."""
    app = Flask(__name__)
    app.secret_key = "chave-somente-de-teste"
    with app.test_request_context():
        carrinho.adicionar(produto(estoque=50), 20)
        assert carrinho.total_unidades() == 20
        with pytest.raises(RegraNegocioError, match="Máximo: 20"):
            carrinho.adicionar(produto(estoque=50), 1)
        with pytest.raises(RegraNegocioError, match="Máximo: 3"):
            carrinho.atualizar(produto(estoque=3), 4)
        with pytest.raises(RegraNegocioError, match="esgotado"):
            carrinho.atualizar(produto(estoque=0), 1)
        carrinho.remover(1)
        assert carrinho.quantidades() == {}


def test_totais_do_pedido():
    """CT13 — subtotal e total em Decimal."""
    pedido = Pedido(
        taxa_entrega=Decimal("8.00"),
        itens=[
            ItemPedido(quantidade=6, preco_unitario=Decimal("4.50")),
            ItemPedido(quantidade=1, preco_unitario=Decimal("8.00")),
        ],
    )
    assert pedido.itens[0].subtotal() == Decimal("27.00")
    assert pedido.subtotal() == Decimal("35.00")
    assert pedido.total() == Decimal("43.00")


@pytest.mark.parametrize(
    ("status", "proximos"),
    [
        ("RECEBIDO", ["EM_PREPARO", "CANCELADO"]),
        ("EM_PREPARO", ["PRONTO", "CANCELADO"]),
        ("PRONTO", ["ENTREGUE"]),
        ("ENTREGUE", []),
        ("CANCELADO", []),
    ],
)
def test_transicoes_de_status(status, proximos):
    """CT21, CT22 — mudanças permitidas (RN07)."""
    assert Pedido(status=StatusPedido(status)).proximos_status() == proximos


def test_rotulos():
    """CT21 — nomes exibidos dos valores de domínio."""
    assert StatusPedido.EM_PREPARO.rotulo == "Em preparo"
    assert FormaPagamento.PIX.rotulo == "Pix (simulado)"
    assert Modalidade.RETIRADA.rotulo == "Retirada"


def test_formatacao():
    """CT01 — moeda brasileira e data no horário de São Paulo."""
    assert moeda(Decimal("1234.5")) == "R$ 1.234,50"
    assert moeda(0) == "R$ 0,00"
    assert data_hora(datetime(2026, 3, 1, 2, 30, tzinfo=UTC)) == "28/02/2026 23:30"
