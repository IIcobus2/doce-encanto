"""Formulários do carrinho (T02, T03) e da finalização do pedido (T06)."""

from flask_wtf import FlaskForm
from wtforms import IntegerField, RadioField, StringField, TextAreaField
from wtforms.fields import SelectChoice
from wtforms.validators import InputRequired, Length, ValidationError

from app.forms.auth import _limpar
from app.models.enums import FormaPagamento, Modalidade
from app.services.pedido_service import MSG_ENDERECO_AUSENTE, MSG_ENDERECO_CURTO


def _quebras_de_linha(valor: str | None) -> str | None:
    """O navegador envia CRLF; cada quebra deve contar como um caractere."""
    return valor.replace("\r\n", "\n") if valor else valor


class QuantidadeForm(FlaskForm):
    """Os limites (RN02) são verificados pelo carrinho, que conhece o estoque."""

    quantidade = IntegerField("Quantidade", default=1)


class FinalizarForm(FlaskForm):
    class Meta:
        locales = ["pt_BR", "pt"]

    modalidade = RadioField(
        "Como deseja receber?",
        choices=[SelectChoice(m.value, m.rotulo) for m in Modalidade],
        default=Modalidade.ENTREGA.value,
        validators=[InputRequired("Escolha entrega ou retirada.")],
    )
    endereco = StringField(
        "Endereço de entrega",
        filters=[_limpar],
        validators=[Length(max=200, message="O endereço deve ter no máximo 200 caracteres.")],
    )
    forma_pagamento = RadioField(
        "Pagamento (simulado)",
        choices=[SelectChoice(f.value, f.rotulo) for f in FormaPagamento],
        default=FormaPagamento.PIX.value,
        validators=[InputRequired("Escolha a forma de pagamento.")],
    )
    observacao = TextAreaField(
        "Observação",
        filters=[_limpar, _quebras_de_linha],
        validators=[Length(max=300, message="A observação deve ter no máximo 300 caracteres.")],
    )

    def validate_endereco(self, campo) -> None:
        """Obrigatório somente na entrega (RN04)."""
        if self.modalidade.data != Modalidade.ENTREGA:
            return
        if not campo.data:
            raise ValidationError(MSG_ENDERECO_AUSENTE)
        if len(campo.data) < 10:
            raise ValidationError(MSG_ENDERECO_CURTO)
