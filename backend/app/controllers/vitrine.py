"""Vitrine, detalhe do produto, aviso de privacidade e verificação de saúde."""

from flask import Blueprint, abort, current_app, render_template, request
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.forms.loja import QuantidadeForm
from app.services import carrinho, catalogo_service

bp = Blueprint("vitrine", __name__)

# Maior valor de uma coluna INTEGER; acima disso o banco recusa a consulta.
ID_MAXIMO = 2**31 - 1


@bp.get("/")
def inicio():
    categoria_id = request.args.get("categoria", type=int)
    if categoria_id is not None and not 0 < categoria_id <= ID_MAXIMO:
        categoria_id = None
    return render_template(
        "vitrine/inicio.html",
        categorias=catalogo_service.listar_categorias(somente_ativas=True),
        categoria_id=categoria_id,
        produtos=catalogo_service.listar_vitrine(categoria_id),
    )


@bp.get(f"/produtos/<int(max={ID_MAXIMO}):produto_id>")
def produto(produto_id: int):
    encontrado = catalogo_service.buscar_produto_visivel(produto_id)
    if encontrado is None:
        abort(404)
    return render_template(
        "vitrine/produto.html",
        produto=encontrado,
        maximo=carrinho.quantidade_maxima(encontrado),
        form=QuantidadeForm(),
    )


@bp.get("/privacidade")
def privacidade():
    return render_template("vitrine/privacidade.html")


@bp.get("/saude")
def saude():
    """Usada para conferir a implantação: aplicação no ar e banco acessível."""
    try:
        db.session.execute(text("SELECT 1"))
    except SQLAlchemyError as erro:
        current_app.logger.error("Banco indisponível: %s", type(erro).__name__)
        return {"status": "indisponivel"}, 503
    return {"status": "ok"}
