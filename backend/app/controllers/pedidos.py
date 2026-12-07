"""Finalização e acompanhamento dos pedidos do cliente (T06 a T08)."""

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.controllers.vitrine import ID_MAXIMO
from app.forms.loja import FinalizarForm
from app.models.enums import FormaPagamento, Modalidade
from app.services import carrinho, pedido_service
from app.services.excecoes import EstoqueInsuficienteError

bp = Blueprint("pedidos", __name__, url_prefix="/pedidos")

MSG_PEDIDO_CRIADO = "Pedido nº {} recebido!"


@bp.route("/finalizar", methods=["GET", "POST"])
@login_required
def finalizar():
    # Lida antes de itens(), que retira da sessão produtos excluídos: assim o
    # serviço percebe a ausência e recusa o pedido em vez de confirmá-lo parcialmente.
    confirmado = carrinho.quantidades()
    itens = carrinho.itens()
    if not itens:
        return redirect(url_for("carrinho.ver"), code=303)
    form = FinalizarForm()
    if form.validate_on_submit():
        try:
            pedido = pedido_service.finalizar(
                current_user.id,
                confirmado,
                Modalidade(form.modalidade.data),
                FormaPagamento(form.forma_pagamento.data),
                form.endereco.data,
                form.observacao.data,
            )
        except EstoqueInsuficienteError as erro:
            flash(str(erro), "erro")
            return redirect(url_for("carrinho.ver"), code=303)
        carrinho.esvaziar()
        flash(MSG_PEDIDO_CRIADO.format(pedido.id), "sucesso")
        return redirect(url_for("pedidos.detalhe", pedido_id=pedido.id), code=303)
    return (
        render_template(
            "pedidos/finalizar.html",
            form=form,
            itens=itens,
            subtotal=carrinho.subtotal(itens),
            taxa=current_app.config["TAXA_ENTREGA"],
            endereco_loja=current_app.config["ENDERECO_LOJA"],
        ),
        422 if request.method == "POST" else 200,
    )


@bp.get("")
@login_required
def lista():
    pedidos = pedido_service.listar_do_cliente(current_user.id)
    return render_template("pedidos/lista.html", pedidos=pedidos)


@bp.get(f"/<int(max={ID_MAXIMO}):pedido_id>")
@login_required
def detalhe(pedido_id: int):
    pedido = pedido_service.buscar_do_cliente(pedido_id, current_user.id)
    if pedido is None:
        abort(404)
    return render_template(
        "pedidos/detalhe.html",
        pedido=pedido,
        endereco_loja=current_app.config["ENDERECO_LOJA"],
    )
