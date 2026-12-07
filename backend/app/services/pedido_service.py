"""Finalização, consulta e mudança de status dos pedidos (RF07, RF08 e RF11)."""

from decimal import Decimal

from flask import current_app
from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload

from app.extensions import db
from app.models.enums import FormaPagamento, Modalidade, StatusPedido
from app.models.pedido import ItemPedido, Pedido
from app.models.produto import Produto
from app.services import carrinho
from app.services.excecoes import EstoqueInsuficienteError, RegraNegocioError

MSG_STATUS_INVALIDO = "Não é possível mudar o pedido para este status."
MSG_ENDERECO_AUSENTE = "Informe o endereço de entrega."
MSG_ENDERECO_CURTO = "O endereço deve ter pelo menos 10 caracteres."
MSG_CARRINHO_VAZIO = "Seu carrinho está vazio."
ESTOQUE_MAXIMO = 9999
MSG_ESTOQUE_MAXIMO = (
    "Não é possível cancelar: o estoque de {} passaria de 9999 unidades."
    " Ajuste o estoque do produto e tente novamente."
)


def _travar_produtos(ids) -> dict[int, Produto]:
    """SELECT ... FOR UPDATE, sempre na mesma ordem para evitar bloqueio mútuo."""
    consulta = (
        select(Produto)
        .where(Produto.id.in_(ids))
        .order_by(Produto.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    return {produto.id: produto for produto in db.session.scalars(consulta)}


def finalizar(
    usuario_id: int,
    quantidades: dict[int, int],
    modalidade: Modalidade,
    forma_pagamento: FormaPagamento,
    endereco: str | None = None,
    observacao: str | None = None,
) -> Pedido:
    """Grava o pedido e baixa o estoque em uma única transação (RN04 a RN06)."""
    if not quantidades:
        raise RegraNegocioError(MSG_CARRINHO_VAZIO)
    if modalidade == Modalidade.ENTREGA:
        endereco = (endereco or "").strip()
        if not endereco:
            raise RegraNegocioError(MSG_ENDERECO_AUSENTE)
        if len(endereco) < 10:
            raise RegraNegocioError(MSG_ENDERECO_CURTO)
        taxa = current_app.config["TAXA_ENTREGA"]
    else:
        endereco, taxa = None, Decimal("0.00")

    try:
        produtos = _travar_produtos(quantidades)
        faltantes = []
        for produto_id, quantidade in quantidades.items():
            produto = produtos.get(produto_id)
            if produto is None:
                faltantes.append("produto retirado da loja")
            elif not 1 <= quantidade <= carrinho.quantidade_maxima(produto):
                faltantes.append(produto.nome)
        if faltantes:
            raise EstoqueInsuficienteError(faltantes)

        pedido = Pedido(
            usuario_id=usuario_id,
            modalidade=modalidade,
            endereco_entrega=endereco,
            forma_pagamento=forma_pagamento,
            taxa_entrega=taxa,
            observacao=observacao or None,
        )
        db.session.add(pedido)
        for produto_id, quantidade in quantidades.items():
            produto = produtos[produto_id]
            pedido.itens.append(
                ItemPedido(produto=produto, quantidade=quantidade, preco_unitario=produto.preco)
            )
            produto.estoque -= quantidade
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return pedido


def alterar_status(pedido_id: int, novo_status: str) -> Pedido | None:
    """Aplica uma transição válida (RN07); o cancelamento devolve o estoque (RN06)."""
    consulta = (
        select(Pedido)
        .where(Pedido.id == pedido_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    try:
        # O bloqueio do pedido impede que dois cancelamentos devolvam o estoque duas vezes.
        pedido = db.session.scalar(consulta)
        if pedido is None:
            db.session.rollback()
            return None
        if novo_status not in pedido.proximos_status():
            raise RegraNegocioError(MSG_STATUS_INVALIDO)
        pedido.status = StatusPedido(novo_status)
        if pedido.status == StatusPedido.CANCELADO:
            produtos = _travar_produtos([item.produto_id for item in pedido.itens])
            for item in pedido.itens:
                produto = produtos[item.produto_id]
                if produto.estoque + item.quantidade > ESTOQUE_MAXIMO:
                    raise RegraNegocioError(MSG_ESTOQUE_MAXIMO.format(produto.nome))
                produto.estoque += item.quantidade
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return pedido


def _consulta_pedidos():
    return (
        select(Pedido)
        .options(
            joinedload(Pedido.usuario),
            selectinload(Pedido.itens).joinedload(ItemPedido.produto),
        )
        .order_by(Pedido.criado_em.desc(), Pedido.id.desc())
    )


def listar_do_cliente(usuario_id: int) -> list[Pedido]:
    consulta = _consulta_pedidos().where(Pedido.usuario_id == usuario_id)
    return list(db.session.scalars(consulta))


def buscar_do_cliente(pedido_id: int, usuario_id: int) -> Pedido | None:
    """O cliente só acessa os próprios pedidos (RN11)."""
    consulta = _consulta_pedidos().where(Pedido.id == pedido_id, Pedido.usuario_id == usuario_id)
    return db.session.scalar(consulta)


def listar_todos(status: StatusPedido | None = None) -> list[Pedido]:
    consulta = _consulta_pedidos()
    if status is not None:
        consulta = consulta.where(Pedido.status == status)
    return list(db.session.scalars(consulta))


def buscar(pedido_id: int) -> Pedido | None:
    return db.session.scalar(_consulta_pedidos().where(Pedido.id == pedido_id))
