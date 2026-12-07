"""Cadastro e autenticação (RF005, RF006; RN013, RN014, RN018, RN021)."""

import secrets

from email_validator import EmailNotValidError, validate_email
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db
from app.models.enums import Perfil
from app.models.usuario import Usuario
from app.services.excecoes import EmailJaCadastradoError, RegraNegocioError

MSG_EMAIL_CADASTRADO = "Este e-mail já está cadastrado. Deseja entrar?"
MSG_SENHA_FRACA = "A senha deve ter pelo menos 8 caracteres, com letras e números."

# Usado quando o e-mail não existe, para igualar o tempo de resposta (SD03).
_HASH_FICTICIO = generate_password_hash(secrets.token_hex(16))


def normalizar_email(email: str) -> str:
    """Remove espaços e converte para minúsculas (RN013)."""
    return email.strip().lower()


def senha_valida(senha: str) -> bool:
    """Mínimo de 8 caracteres, com pelo menos uma letra e um número (RN014)."""
    return len(senha) >= 8 and any(c.isalpha() for c in senha) and any(c.isdecimal() for c in senha)


def cadastrar_cliente(nome: str, email: str, senha: str, telefone: str | None = None) -> Usuario:
    """Cadastro público: o perfil é sempre CLIENTE (RN018)."""
    return _criar_usuario(nome, email, senha, telefone, Perfil.CLIENTE)


def criar_administrador(nome: str, email: str, senha: str) -> Usuario:
    """Uso exclusivo do comando `flask criar-admin` (RN018)."""
    return _criar_usuario(nome, email, senha, None, Perfil.ADMIN)


def autenticar(email: str, senha: str) -> Usuario | None:
    """Retorna o usuário ou None, sem revelar o motivo da falha (RN021)."""
    usuario = _buscar_por_email(normalizar_email(email))
    if usuario is None:
        check_password_hash(_HASH_FICTICIO, senha)
        return None
    if not usuario.verificar_senha(senha) or not usuario.ativo:
        return None
    return usuario


def _buscar_por_email(email: str) -> Usuario | None:
    return db.session.scalar(select(Usuario).where(Usuario.email == email))


def _criar_usuario(
    nome: str, email: str, senha: str, telefone: str | None, perfil: Perfil
) -> Usuario:
    nome = nome.strip()
    email = normalizar_email(email)
    if not 2 <= len(nome) <= 100:
        raise RegraNegocioError("O nome deve ter de 2 a 100 caracteres.")
    try:
        validate_email(email, check_deliverability=False)
    except EmailNotValidError as erro:
        raise RegraNegocioError("Informe um e-mail válido.") from erro
    if not senha_valida(senha):
        raise RegraNegocioError(MSG_SENHA_FRACA)
    if _buscar_por_email(email):
        raise EmailJaCadastradoError(MSG_EMAIL_CADASTRADO)

    usuario = Usuario(nome=nome, email=email, telefone=telefone or None, perfil=perfil)
    usuario.definir_senha(senha)
    db.session.add(usuario)
    try:
        db.session.commit()
    except IntegrityError as erro:
        db.session.rollback()
        # Dois cadastros simultâneos com o mesmo e-mail.
        if erro.orig.diag.constraint_name == "uq_usuario_email":
            raise EmailJaCadastradoError(MSG_EMAIL_CADASTRADO) from erro
        raise
    return usuario
