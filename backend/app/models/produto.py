"""Entidade Produto (tabela `produto` do schema.sql)."""

from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, FetchedValue, ForeignKey, Identity, Numeric, String, func, true
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db
from app.models.categoria import Categoria


class Produto(db.Model):
    """Doce vendido pela loja."""

    __tablename__ = "produto"

    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categoria.id"))
    nome: Mapped[str] = mapped_column(String(80))
    descricao: Mapped[str | None] = mapped_column(String(500))
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    estoque: Mapped[int] = mapped_column(default=0, server_default="0")
    imagem_url: Mapped[str | None] = mapped_column(String(500))
    ativo: Mapped[bool] = mapped_column(default=True, server_default=true())
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), server_onupdate=FetchedValue()
    )

    categoria: Mapped[Categoria] = relationship()

    def esta_disponivel(self) -> bool:
        """Pode ser comprado: ativo, de categoria ativa e com estoque (RN01)."""
        return self.ativo and self.categoria.ativa and self.estoque > 0
