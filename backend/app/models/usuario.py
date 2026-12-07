"""Entidade Usuario (tabela `usuario` do schema.sql)."""

from datetime import datetime

from flask_login import UserMixin
from sqlalchemy import DateTime, Enum, FetchedValue, Identity, String, func, true
from sqlalchemy.orm import Mapped, mapped_column
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db, login_manager
from app.models.enums import Perfil


class Usuario(UserMixin, db.Model):
    """Conta de cliente ou administrador."""

    __tablename__ = "usuario"

    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)
    nome: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(254), unique=True)
    senha_hash: Mapped[str] = mapped_column(String(255))
    telefone: Mapped[str | None] = mapped_column(String(11))
    perfil: Mapped[Perfil] = mapped_column(
        Enum(Perfil, native_enum=False, length=10),
        default=Perfil.CLIENTE,
        server_default=Perfil.CLIENTE.value,
    )
    ativo: Mapped[bool] = mapped_column(default=True, server_default=true())
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), server_onupdate=FetchedValue()
    )

    @property
    def is_active(self) -> bool:
        return self.ativo

    def definir_senha(self, senha: str) -> None:
        """Armazena somente o hash com sal da senha (RNF004)."""
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha: str) -> bool:
        return check_password_hash(self.senha_hash, senha)

    def eh_admin(self) -> bool:
        return self.perfil == Perfil.ADMIN


@login_manager.user_loader
def carregar_usuario(usuario_id: str) -> Usuario | None:
    """Recarrega o usuário da sessão; contas desativadas perdem o acesso (RN021)."""
    usuario = db.session.get(Usuario, int(usuario_id))
    return usuario if usuario and usuario.ativo else None
