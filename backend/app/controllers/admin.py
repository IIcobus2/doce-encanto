"""Área administrativa: pedidos, produtos e categorias (A01 a A05)."""

from functools import wraps

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user
from wtforms.fields import SelectChoice

from app.controllers.vitrine import ID_MAXIMO
from app.extensions import db, login_manager
from app.forms.admin import CategoriaForm, ProdutoForm
from app.models.categoria import Categoria
from app.models.enums import StatusPedido
from app.models.produto import Produto
from app.services import catalogo_service, pedido_service
from app.services.excecoes import RegraNegocioError

bp = Blueprint("admin", __name__, url_prefix="/admin")

ID = f"<int(max={ID_MAXIMO}):registro_id>"
MSG_STATUS_ATUALIZADO = "Status do pedido atualizado para {}."


def admin_obrigatorio(visao):
    """Visitante é levado ao login; cliente recebe 403 (RF12)."""

    @wraps(visao)
    def protegida(*args, **kwargs):
        if not current_user.is_authenticated:
            return login_manager.unauthorized()
        if not current_user.eh_admin():
            abort(403)
        return visao(*args, **kwargs)

    return protegida


def _obter(modelo, registro_id: int):
    registro = db.session.get(modelo, registro_id)
    if registro is None:
        abort(404)
    return registro


@bp.get("", strict_slashes=False)
@admin_obrigatorio
def painel():
    filtro = request.args.get("status")
    status = StatusPedido(filtro) if filtro in list(StatusPedido) else None
    return render_template(
        "admin/pedidos.html",
        pedidos=pedido_service.listar_todos(status),
        status_atual=status,
        todos_status=list(StatusPedido),
    )


@bp.get(f"/pedidos/{ID}")
@admin_obrigatorio
def pedido(registro_id: int):
    encontrado = pedido_service.buscar(registro_id)
    if encontrado is None:
        abort(404)
    return render_template(
        "admin/pedido.html",
        pedido=encontrado,
        endereco_loja=current_app.config["ENDERECO_LOJA"],
    )


@bp.post(f"/pedidos/{ID}/status")
@admin_obrigatorio
def alterar_status(registro_id: int):
    try:
        alterado = pedido_service.alterar_status(registro_id, request.form.get("status", ""))
    except RegraNegocioError as erro:
        flash(str(erro), "erro")
    else:
        if alterado is None:
            abort(404)
        flash(MSG_STATUS_ATUALIZADO.format(alterado.status.rotulo), "sucesso")
    return redirect(url_for("admin.pedido", registro_id=registro_id), code=303)


@bp.get("/produtos")
@admin_obrigatorio
def produtos():
    return render_template("admin/produtos.html", produtos=catalogo_service.listar_produtos())


def _formulario_produto(produto: Produto | None):
    form = ProdutoForm(obj=produto)
    form.categoria_id.choices = [
        SelectChoice(str(c.id), c.nome if c.ativa else f"{c.nome} (inativa)")
        for c in catalogo_service.listar_categorias()
    ]
    if form.validate_on_submit():
        dados = {
            "nome": form.nome.data,
            "categoria_id": form.categoria_id.data,
            "descricao": form.descricao.data or None,
            "preco": form.preco.data,
            "estoque": form.estoque.data,
            "imagem_url": form.imagem_url.data or None,
            "ativo": form.ativo.data,
        }
        try:
            catalogo_service.salvar_produto(dados, produto, form.estoque_original.data)
        except RegraNegocioError as erro:
            flash(str(erro), "erro")
            return redirect(url_for("admin.editar_produto", registro_id=produto.id), code=303)
        flash("Produto salvo.", "sucesso")
        return redirect(url_for("admin.produtos"), code=303)
    if request.method == "GET" and produto is not None:
        form.estoque_original.data = str(produto.estoque)
    status = 422 if request.method == "POST" else 200
    return render_template("admin/produto.html", form=form, produto=produto), status


@bp.route("/produtos/novo", methods=["GET", "POST"])
@admin_obrigatorio
def novo_produto():
    return _formulario_produto(None)


@bp.route(f"/produtos/{ID}", methods=["GET", "POST"])
@admin_obrigatorio
def editar_produto(registro_id: int):
    return _formulario_produto(_obter(Produto, registro_id))


@bp.post(f"/produtos/{ID}/situacao")
@admin_obrigatorio
def situacao_produto(registro_id: int):
    ativo = request.form.get("ativo") == "1"
    catalogo_service.definir_situacao_produto(_obter(Produto, registro_id), ativo)
    flash("Produto ativado." if ativo else "Produto desativado.", "sucesso")
    return redirect(url_for("admin.produtos"), code=303)


@bp.post(f"/produtos/{ID}/excluir")
@admin_obrigatorio
def excluir_produto(registro_id: int):
    try:
        catalogo_service.excluir_produto(_obter(Produto, registro_id))
    except RegraNegocioError as erro:
        flash(str(erro), "erro")
    else:
        flash("Produto excluído.", "sucesso")
    return redirect(url_for("admin.produtos"), code=303)


def _tela_categorias(categoria: Categoria | None):
    form = CategoriaForm(obj=categoria)
    if form.validate_on_submit():
        try:
            catalogo_service.salvar_categoria(form.nome.data, categoria)
        except RegraNegocioError as erro:
            form.nome.errors.append(str(erro))
        else:
            flash("Categoria salva.", "sucesso")
            return redirect(url_for("admin.categorias"), code=303)
    status = 422 if request.method == "POST" else 200
    return (
        render_template(
            "admin/categorias.html",
            form=form,
            categoria=categoria,
            categorias=catalogo_service.listar_categorias(),
        ),
        status,
    )


@bp.route("/categorias", methods=["GET", "POST"])
@admin_obrigatorio
def categorias():
    return _tela_categorias(None)


@bp.route(f"/categorias/{ID}", methods=["GET", "POST"])
@admin_obrigatorio
def editar_categoria(registro_id: int):
    return _tela_categorias(_obter(Categoria, registro_id))


@bp.post(f"/categorias/{ID}/situacao")
@admin_obrigatorio
def situacao_categoria(registro_id: int):
    ativa = request.form.get("ativa") == "1"
    catalogo_service.definir_situacao_categoria(_obter(Categoria, registro_id), ativa)
    flash("Categoria ativada." if ativa else "Categoria desativada.", "sucesso")
    return redirect(url_for("admin.categorias"), code=303)
