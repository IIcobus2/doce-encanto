"""Entidade Categoria (tabela `categoria` do schema.sql)."""

from sqlalchemy import Identity, String, true
from sqlalchemy.orm import Mapped, mapped_column

from app.extensions import db


class Categoria(db.Model):
    """Agrupamento dos produtos na vitrine."""

    __tablename__ = "categoria"

    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)
    nome: Mapped[str] = mapped_column(String(50))
    ativa: Mapped[bool] = mapped_column(default=True, server_default=true())
