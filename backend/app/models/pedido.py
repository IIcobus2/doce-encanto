"""Entidades Pedido e ItemPedido (tabelas `pedido` e `item_pedido` do schema.sql)."""

from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    DateTime,
    Enum,
    FetchedValue,
    ForeignKey,
    Identity,
    Numeric,
    SmallInteger,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db
from app.models.enums import FormaPagamento, Modalidade, StatusPedido
from app.models.produto import Produto
from app.models.usuario import Usuario

# Mudanças de status permitidas (RN07).
TRANSICOES = {
    StatusPedido.RECEBIDO: (StatusPedido.EM_PREPARO, StatusPedido.CANCELADO),
    StatusPedido.EM_PREPARO: (StatusPedido.PRONTO, StatusPedido.CANCELADO),
    StatusPedido.PRONTO: (StatusPedido.ENTREGUE,),
    StatusPedido.ENTREGUE: (),
    StatusPedido.CANCELADO: (),
}


class ItemPedido(db.Model):
    """Produto de um pedido, com o preço praticado na compra (RN05)."""

    __tablename__ = "item_pedido"

    pedido_id: Mapped[int] = mapped_column(
        ForeignKey("pedido.id", ondelete="CASCADE"), primary_key=True
    )
    produto_id: Mapped[int] = mapped_column(ForeignKey("produto.id"), primary_key=True)
    quantidade: Mapped[int] = mapped_column(SmallInteger)
    preco_unitario: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    produto: Mapped[Produto] = relationship()

    def subtotal(self) -> Decimal:
        return self.preco_unitario * self.quantidade


class Pedido(db.Model):
    """Compra de um cliente."""

    __tablename__ = "pedido"

    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"))
    modalidade: Mapped[Modalidade] = mapped_column(Enum(Modalidade, native_enum=False, length=10))
    endereco_entrega: Mapped[str | None] = mapped_column(String(200))
    forma_pagamento: Mapped[FormaPagamento] = mapped_column(
        Enum(FormaPagamento, native_enum=False, length=10)
    )
    status: Mapped[StatusPedido] = mapped_column(
        Enum(StatusPedido, native_enum=False, length=12),
        default=StatusPedido.RECEBIDO,
        server_default=StatusPedido.RECEBIDO.value,
    )
    taxa_entrega: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), default=Decimal("0"), server_default="0"
    )
    observacao: Mapped[str | None] = mapped_column(String(300))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), server_onupdate=FetchedValue()
    )

    usuario: Mapped[Usuario] = relationship()
    itens: Mapped[list[ItemPedido]] = relationship(
        cascade="all, delete-orphan", order_by=ItemPedido.produto_id
    )

    def subtotal(self) -> Decimal:
        return sum((item.subtotal() for item in self.itens), Decimal("0.00"))

    def total(self) -> Decimal:
        return self.subtotal() + self.taxa_entrega

    def proximos_status(self) -> list[StatusPedido]:
        return list(TRANSICOES[self.status])
