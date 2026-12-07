"""Vitrine, categorias e produtos (RF01 a RF03, RF09 e RF10)."""

from sqlalchemy import exists, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import contains_eager, joinedload

from app.extensions import db
from app.models.categoria import Categoria
from app.models.pedido import ItemPedido
from app.models.produto import Produto
from app.services.excecoes import RegraNegocioError

MSG_CATEGORIA_REPETIDA = "Já existe uma categoria com este nome."
MSG_ESTOQUE_ALTERADO = (
    "O estoque deste produto mudou enquanto o formulário estava aberto (atual: {})."
    " Revise os dados e salve novamente."
)
MSG_PRODUTO_VENDIDO = "Este produto já foi vendido; desative-o em vez de excluir."


def _produtos_visiveis():
    """Produtos ativos de categorias ativas (RN01)."""
    return (
        select(Produto)
        .join(Produto.categoria)
        .options(contains_eager(Produto.categoria))
        .where(Produto.ativo, Categoria.ativa)
    )


def listar_vitrine(categoria_id: int | None = None) -> list[Produto]:
    consulta = _produtos_visiveis().order_by(Produto.nome, Produto.id)
    if categoria_id is not None:
        consulta = consulta.where(Categoria.id == categoria_id)
    return list(db.session.scalars(consulta))


def buscar_produto_visivel(produto_id: int) -> Produto | None:
    return db.session.scalar(_produtos_visiveis().where(Produto.id == produto_id))


def listar_categorias(somente_ativas: bool = False) -> list[Categoria]:
    consulta = select(Categoria).order_by(Categoria.nome)
    if somente_ativas:
        consulta = consulta.where(Categoria.ativa)
    return list(db.session.scalars(consulta))


def listar_produtos() -> list[Produto]:
    consulta = select(Produto).options(joinedload(Produto.categoria))
    return list(db.session.scalars(consulta.order_by(Produto.nome, Produto.id)))


def salvar_categoria(nome: str, categoria: Categoria | None = None) -> Categoria:
    """Cria ou renomeia; o nome é único sem diferenciar maiúsculas."""
    repetida = select(Categoria.id).where(func.lower(Categoria.nome) == func.lower(nome))
    if categoria is not None:
        repetida = repetida.where(Categoria.id != categoria.id)
    if db.session.scalar(repetida) is not None:
        raise RegraNegocioError(MSG_CATEGORIA_REPETIDA)
    if categoria is None:
        categoria = Categoria()
        db.session.add(categoria)
    categoria.nome = nome
    try:
        db.session.commit()
    except IntegrityError as erro:
        db.session.rollback()
        if erro.orig.diag.constraint_name == "uq_categoria_nome":
            raise RegraNegocioError(MSG_CATEGORIA_REPETIDA) from erro
        raise
    return categoria


def definir_situacao_categoria(categoria: Categoria, ativa: bool) -> None:
    categoria.ativa = ativa
    db.session.commit()


def salvar_produto(
    dados: dict, produto: Produto | None = None, estoque_original: str | None = None
) -> Produto:
    """Cria ou atualiza um produto com os dados já validados pelo formulário.

    Na edição, recusa a gravação se o estoque mudou desde a abertura do formulário
    (uma venda nesse intervalo seria desfeita pelo valor antigo).
    """
    if produto is None:
        produto = Produto()
        db.session.add(produto)
    else:
        db.session.refresh(produto, with_for_update=True)
        if estoque_original is not None and str(produto.estoque) != estoque_original:
            db.session.rollback()
            raise RegraNegocioError(MSG_ESTOQUE_ALTERADO.format(produto.estoque))
    for campo, valor in dados.items():
        setattr(produto, campo, valor)
    db.session.commit()
    return produto


def definir_situacao_produto(produto: Produto, ativo: bool) -> None:
    produto.ativo = ativo
    db.session.commit()


def excluir_produto(produto: Produto) -> None:
    """Só exclui produto nunca vendido; o histórico dos pedidos é preservado."""
    if db.session.scalar(select(exists().where(ItemPedido.produto_id == produto.id))):
        raise RegraNegocioError(MSG_PRODUTO_VENDIDO)
    db.session.delete(produto)
    try:
        db.session.commit()
    except IntegrityError as erro:
        db.session.rollback()
        # Vendido entre a consulta e a exclusão.
        if erro.orig.diag.constraint_name == "fk_item_pedido_produto":
            raise RegraNegocioError(MSG_PRODUTO_VENDIDO) from erro
        raise
