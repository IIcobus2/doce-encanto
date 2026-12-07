"""Formulários de categoria (A05) e de produto (A04)."""

from decimal import Decimal

from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    DecimalField,
    HiddenField,
    IntegerField,
    SelectField,
    StringField,
    TextAreaField,
)
from wtforms.validators import DataRequired, InputRequired, Length, NumberRange, Regexp
from wtforms.widgets import TextInput

from app.forms.auth import _limpar
from app.forms.loja import _quebras_de_linha

MSG_PRECO = "Informe um preço entre R$ 0,01 e R$ 9.999,99."
MSG_ESTOQUE = "Informe um estoque entre 0 e 9999."


class PrecoField(DecimalField):
    """Aceita e exibe o preço no formato brasileiro (4,50)."""

    widget = TextInput()

    def process_formdata(self, valuelist):
        valores = [v.replace(".", "").replace(",", ".") if "," in v else v for v in valuelist]
        super().process_formdata(valores)

    def _value(self):
        if self.raw_data:
            return self.raw_data[0]
        return f"{self.data:.2f}".replace(".", ",") if self.data is not None else ""


class CategoriaForm(FlaskForm):
    nome = StringField(
        "Nome da categoria",
        filters=[_limpar],
        validators=[
            DataRequired("Informe o nome."),
            Length(min=2, max=50, message="O nome deve ter de 2 a 50 caracteres."),
        ],
    )


class ProdutoForm(FlaskForm):
    class Meta:
        locales = ["pt_BR", "pt"]

    # Estoque exibido ao abrir o formulário; detecta vendas ocorridas durante a edição.
    estoque_original = HiddenField()

    nome = StringField(
        "Nome",
        filters=[_limpar],
        validators=[
            DataRequired("Informe o nome."),
            Length(min=3, max=80, message="O nome deve ter de 3 a 80 caracteres."),
        ],
    )
    categoria_id = SelectField("Categoria", coerce=int)
    descricao = TextAreaField(
        "Descrição",
        filters=[_limpar, _quebras_de_linha],
        validators=[Length(max=500, message="A descrição deve ter no máximo 500 caracteres.")],
    )
    preco = PrecoField(
        "Preço (R$)",
        validators=[
            InputRequired(MSG_PRECO),
            NumberRange(min=Decimal("0.01"), max=Decimal("9999.99"), message=MSG_PRECO),
        ],
    )
    estoque = IntegerField(
        "Estoque",
        validators=[InputRequired(MSG_ESTOQUE), NumberRange(min=0, max=9999, message=MSG_ESTOQUE)],
    )
    imagem_url = StringField(
        "Endereço da imagem",
        filters=[_limpar],
        validators=[
            Length(max=500, message="O endereço deve ter no máximo 500 caracteres."),
            Regexp(
                r"^($|https://|/static/)",
                message="O endereço deve começar com https:// ou /static/.",
            ),
        ],
    )
    ativo = BooleanField("Produto ativo (aparece na vitrine)", default=True)
