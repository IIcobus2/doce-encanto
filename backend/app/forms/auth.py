"""Formulários de cadastro (TL05) e de entrada (TL04)."""

import re

from flask_wtf import FlaskForm
from wtforms import BooleanField, EmailField, PasswordField, StringField, TelField
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length,
    Optional,
    Regexp,
    ValidationError,
)

from app.services.auth_service import MSG_SENHA_FRACA, senha_valida


def _limpar(valor: str | None) -> str | None:
    """Remove espaços nas pontas e o caractere nulo, que o PostgreSQL não aceita."""
    return valor.replace("\x00", "").strip() if valor else valor


def _somente_digitos(valor: str | None) -> str | None:
    """Descarta a formatação usual de telefone; outros caracteres seguem para a validação."""
    return re.sub(r"[\s()\-.]", "", valor) if valor else valor


def _politica_senha(_form, campo) -> None:
    if not senha_valida(campo.data or ""):
        raise ValidationError(MSG_SENHA_FRACA)


class CadastroForm(FlaskForm):
    """Não há campo de perfil: valores `perfil` enviados são ignorados (RN018)."""

    nome = StringField(
        "Nome completo",
        filters=[_limpar],
        validators=[
            DataRequired("Informe seu nome."),
            Length(min=2, max=100, message="O nome deve ter de 2 a 100 caracteres."),
        ],
    )
    email = EmailField(
        "E-mail",
        filters=[_limpar],
        validators=[
            DataRequired("Informe seu e-mail."),
            Length(max=254, message="O e-mail deve ter no máximo 254 caracteres."),
            Email("Informe um e-mail válido."),
        ],
    )
    telefone = TelField(
        "Telefone",
        filters=[_somente_digitos],
        validators=[
            Optional(),
            Regexp(r"^[0-9]{10,11}\Z", message="Informe o telefone com DDD (10 ou 11 dígitos)."),
        ],
    )
    senha = PasswordField("Senha", validators=[DataRequired("Informe uma senha."), _politica_senha])
    confirmacao = PasswordField(
        "Confirmar senha",
        validators=[
            DataRequired("Confirme sua senha."),
            EqualTo("senha", message="As senhas não coincidem."),
        ],
    )
    aceite = BooleanField(
        "Li o aviso de privacidade",
        validators=[DataRequired("Confirme que você leu o aviso de privacidade.")],
    )


class EntrarForm(FlaskForm):
    email = EmailField(
        "E-mail",
        filters=[_limpar],
        validators=[DataRequired("Informe seu e-mail."), Length(max=254)],
    )
    senha = PasswordField("Senha", validators=[DataRequired("Informe sua senha.")])
