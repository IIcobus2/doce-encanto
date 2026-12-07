"""Carrinho guardado na sessão como {produto_id: quantidade} (RF06, RN02).

Preço e estoque são sempre relidos do banco.
"""

from dataclasses import dataclass
from decimal import Decimal

from flask import session
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.extensions import db
from app.models.produto import Produto
from app.services.excecoes import RegraNegocioError

CHAVE = "carrinho"
LIMITE_POR_ITEM = 20
MSG_ESGOTADO = "Este produto está esgotado."
MSG_QUANTIDADE = "Quantidade indisponível. Máximo: {}."


@dataclass
class ItemCarrinho:
    produto: Produto
    quantidade: int

    @property
    def maximo(self) -> int:
        return quantidade_maxima(self.produto)

    @property
    def aviso(self) -> str | None:
        """Motivo pelo qual o item precisa ser ajustado, se houver."""
        if self.maximo == 0:
            return MSG_ESGOTADO
        if self.quantidade > self.maximo:
            return MSG_QUANTIDADE.format(self.maximo)
        return None

    def subtotal(self) -> Decimal:
        return self.produto.preco * self.quantidade


def quantidade_maxima(produto: Produto) -> int:
    return min(produto.estoque, LIMITE_POR_ITEM) if produto.esta_disponivel() else 0


def quantidades() -> dict[int, int]:
    return {int(chave): valor for chave, valor in session.get(CHAVE, {}).items()}


def total_unidades() -> int:
    return sum(session.get(CHAVE, {}).values())


def _gravar(conteudo: dict[int, int]) -> None:
    session[CHAVE] = {str(chave): valor for chave, valor in conteudo.items()}


def _validar(produto: Produto, quantidade: int | None) -> None:
    maximo = quantidade_maxima(produto)
    if maximo == 0:
        raise RegraNegocioError(MSG_ESGOTADO)
    if quantidade is None or not 1 <= quantidade <= maximo:
        raise RegraNegocioError(MSG_QUANTIDADE.format(maximo))


def adicionar(produto: Produto, quantidade: int | None) -> None:
    """Soma à quantidade que já estiver no carrinho."""
    conteudo = quantidades()
    if quantidade is not None and quantidade >= 1:
        quantidade += conteudo.get(produto.id, 0)
    _validar(produto, quantidade)
    conteudo[produto.id] = quantidade
    _gravar(conteudo)


def atualizar(produto: Produto, quantidade: int | None) -> None:
    conteudo = quantidades()
    if produto.id not in conteudo:
        return
    _validar(produto, quantidade)
    conteudo[produto.id] = quantidade
    _gravar(conteudo)


def remover(produto_id: int) -> None:
    conteudo = quantidades()
    if conteudo.pop(produto_id, None) is not None:
        _gravar(conteudo)


def esvaziar() -> None:
    session.pop(CHAVE, None)


def itens() -> list[ItemCarrinho]:
    """Itens com os dados atuais do banco; produtos excluídos saem do carrinho."""
    conteudo = quantidades()
    if not conteudo:
        return []
    consulta = (
        select(Produto)
        .options(joinedload(Produto.categoria))
        .where(Produto.id.in_(conteudo))
        .order_by(Produto.nome, Produto.id)
    )
    produtos = list(db.session.scalars(consulta))
    if len(produtos) != len(conteudo):
        _gravar({produto.id: conteudo[produto.id] for produto in produtos})
    return [ItemCarrinho(produto, conteudo[produto.id]) for produto in produtos]


def subtotal(lista: list[ItemCarrinho]) -> Decimal:
    return sum((item.subtotal() for item in lista), Decimal("0.00"))
