"""Carrinho de compras (T03)."""

from flask import Blueprint, abort, flash, redirect, render_template, url_for

from app.controllers.vitrine import ID_MAXIMO
from app.extensions import db
from app.forms.loja import QuantidadeForm
from app.models.produto import Produto
from app.services import carrinho, catalogo_service
from app.services.excecoes import RegraNegocioError

bp = Blueprint("carrinho", __name__, url_prefix="/carrinho")

PRODUTO = f"<int(max={ID_MAXIMO}):produto_id>"
MSG_ADICIONADO = "Produto adicionado ao carrinho."


@bp.get("")
def ver():
    itens = carrinho.itens()
    return render_template("carrinho/ver.html", itens=itens, subtotal=carrinho.subtotal(itens))


@bp.post(f"/adicionar/{PRODUTO}")
def adicionar(produto_id: int):
    produto = catalogo_service.buscar_produto_visivel(produto_id)
    if produto is None:
        abort(404)
    try:
        carrinho.adicionar(produto, QuantidadeForm().quantidade.data)
    except RegraNegocioError as erro:
        flash(str(erro), "erro")
        return redirect(url_for("vitrine.produto", produto_id=produto_id), code=303)
    flash(MSG_ADICIONADO, "sucesso")
    return redirect(url_for("carrinho.ver"), code=303)


@bp.post(f"/atualizar/{PRODUTO}")
def atualizar(produto_id: int):
    produto = db.session.get(Produto, produto_id)
    if produto is None:
        abort(404)
    try:
        carrinho.atualizar(produto, QuantidadeForm().quantidade.data)
    except RegraNegocioError as erro:
        flash(str(erro), "erro")
    return redirect(url_for("carrinho.ver"), code=303)


@bp.post(f"/remover/{PRODUTO}")
def remover(produto_id: int):
    carrinho.remover(produto_id)
    return redirect(url_for("carrinho.ver"), code=303)
