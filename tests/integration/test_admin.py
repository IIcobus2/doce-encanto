"""RF09 a RF11 — categorias, produtos e pedidos na área administrativa."""

import pytest

from app.models.enums import FormaPagamento, Modalidade
from app.services import pedido_service

PRODUTO = {
    "nome": "Beijinho de coco",
    "descricao": "Coco e cravo.",
    "preco": "4,50",
    "estoque": "30",
    "imagem_url": "",
    "ativo": "y",
}


@pytest.fixture
def admin(autenticar):
    return autenticar(email="admin@exemplo.com", admin=True)


@pytest.fixture
def pedido(app, criar_usuario, criar_produto):
    """Pedido de 3 unidades; o estoque passa de 10 para 7."""
    usuario = criar_usuario()
    produto = criar_produto()
    with app.app_context():
        return pedido_service.finalizar(
            usuario,
            {produto: 3},
            Modalidade.ENTREGA,
            FormaPagamento.PIX,
            "Rua Exemplo, 10 - Centro",
        ).id


def mudar(enviar, numero, status) -> str:
    resposta = enviar(f"/admin/pedidos/{numero}/status", {"status": status}, follow_redirects=True)
    return resposta.get_data(as_text=True)


def test_categorias(cliente, enviar, admin, consultar):
    """CT18 — criar, editar, desativar e ativar; nome repetido é recusado."""
    assert enviar("/admin/categorias", {"nome": "Bolos"}).status_code == 303
    numero = consultar("SELECT id FROM categoria")
    assert enviar(f"/admin/categorias/{numero}", {"nome": "Bolos no pote"}).status_code == 303
    assert consultar("SELECT nome FROM categoria") == "Bolos no pote"
    # Salvar sem mudar o nome não é repetição.
    assert enviar(f"/admin/categorias/{numero}", {"nome": "Bolos no pote"}).status_code == 303

    repetida = enviar("/admin/categorias", {"nome": "BOLOS NO POTE"})
    assert repetida.status_code == 422
    assert "Já existe uma categoria com este nome." in repetida.get_data(as_text=True)
    assert enviar("/admin/categorias", {"nome": "B"}).status_code == 422
    assert consultar("SELECT count(*) FROM categoria") == 1

    enviar(f"/admin/categorias/{numero}/situacao", {"ativa": "0"})
    assert consultar("SELECT ativa FROM categoria") is False
    enviar(f"/admin/categorias/{numero}/situacao", {"ativa": "1"})
    assert consultar("SELECT ativa FROM categoria") is True
    assert "Bolos no pote" in cliente.get("/admin/categorias").get_data(as_text=True)
    assert cliente.get("/admin/categorias/999999").status_code == 404


def test_produtos(cliente, enviar, admin, consultar):
    """CT19 — criar, editar, desativar e excluir um produto."""
    enviar("/admin/categorias", {"nome": "Brigadeiros"})
    categoria = consultar("SELECT id FROM categoria")
    dados = {**PRODUTO, "categoria_id": str(categoria)}

    assert enviar("/admin/produtos/novo", dados).status_code == 303
    numero = consultar("SELECT id FROM produto")
    assert consultar("SELECT preco::text FROM produto") == "4.50"
    assert 'value="4,50"' in cliente.get(f"/admin/produtos/{numero}").get_data(as_text=True)

    editado = {
        **dados,
        "preco": "1.234,56",
        "estoque": "0",
        "imagem_url": "https://exemplo.com/doce.jpg",
    }
    assert enviar(f"/admin/produtos/{numero}", editado).status_code == 303
    assert consultar("SELECT preco::text FROM produto") == "1234.56"
    assert consultar("SELECT estoque FROM produto") == 0
    assert "R$ 1.234,56" in cliente.get("/admin/produtos").get_data(as_text=True)
    assert 'src="https://exemplo.com/doce.jpg"' in cliente.get("/").get_data(as_text=True)

    enviar(f"/admin/produtos/{numero}/situacao", {"ativo": "0"})
    assert consultar("SELECT ativo FROM produto") is False
    enviar(f"/admin/produtos/{numero}/excluir")
    assert consultar("SELECT count(*) FROM produto") == 0


@pytest.mark.parametrize(
    ("campo", "valor"),
    [
        ("preco", "0"),
        ("preco", "-1"),
        ("preco", "10000"),
        ("preco", "abc"),
        ("preco", "NaN"),
        ("preco", ""),
        ("estoque", "-1"),
        ("estoque", "10000"),
        ("estoque", "1,5"),
        ("estoque", ""),
        ("nome", "ab"),
        ("imagem_url", "http://exemplo.com/doce.jpg"),
        ("categoria_id", "999999"),
    ],
)
def test_produto_invalido(enviar, admin, consultar, campo, valor):
    """CT19 — mensagem junto ao campo e nada gravado."""
    enviar("/admin/categorias", {"nome": "Brigadeiros"})
    dados = {**PRODUTO, "categoria_id": str(consultar("SELECT id FROM categoria")), campo: valor}
    resposta = enviar("/admin/produtos/novo", dados)
    assert resposta.status_code == 422
    assert f'id="{campo}-erro"' in resposta.get_data(as_text=True)
    assert consultar("SELECT count(*) FROM produto") == 0


def test_preco_antigo_e_preservado(cliente, enviar, admin, pedido, consultar):
    """CT20 — mudar o preço não altera pedidos já feitos (RN05)."""
    produto = consultar("SELECT id FROM produto")
    categoria = consultar("SELECT id FROM categoria")
    dados = {**PRODUTO, "categoria_id": str(categoria), "preco": "9,99"}
    assert enviar(f"/admin/produtos/{produto}", dados).status_code == 303
    assert consultar("SELECT preco_unitario::text FROM item_pedido") == "4.50"
    html = cliente.get(f"/admin/pedidos/{pedido}").get_data(as_text=True)
    assert "R$ 13,50" in html
    assert "R$ 21,50" in html


def test_produto_vendido_nao_e_excluido(enviar, admin, pedido, consultar):
    """CT20 — produto já vendido só pode ser desativado."""
    produto = consultar("SELECT id FROM produto")
    resposta = enviar(f"/admin/produtos/{produto}/excluir", follow_redirects=True)
    assert "Este produto já foi vendido; desative-o em vez de excluir." in resposta.get_data(
        as_text=True
    )
    assert consultar("SELECT count(*) FROM produto") == 1


def test_lista_e_filtro_de_pedidos(cliente, admin, pedido):
    """CT21 — lista com cliente, total e filtro por status."""
    html = cliente.get("/admin").get_data(as_text=True)
    assert "Cliente Teste" in html
    assert "R$ 21,50" in html
    assert f'href="/admin/pedidos/{pedido}"' in cliente.get("/admin?status=RECEBIDO").text
    assert "Nenhum pedido encontrado" in cliente.get("/admin?status=PRONTO").text
    assert f'href="/admin/pedidos/{pedido}"' in cliente.get("/admin?status=invalido").text
    assert cliente.get("/admin/pedidos/999999").status_code == 404


def test_avancar_status(cliente, enviar, admin, pedido, consultar):
    """CT21 — Recebido → Em preparo → Pronto → Entregue, visível ao cliente (RN07)."""
    detalhe = cliente.get(f"/admin/pedidos/{pedido}").text
    assert "Marcar como Em preparo" in detalhe
    assert "Cancelar pedido" in detalhe
    assert "data-confirmar" in detalhe
    assert "Marcar como Pronto" not in detalhe

    for status, rotulo in (
        ("EM_PREPARO", "Em preparo"),
        ("PRONTO", "Pronto"),
        ("ENTREGUE", "Entregue"),
    ):
        assert f"Status do pedido atualizado para {rotulo}." in mudar(enviar, pedido, status)
        assert consultar("SELECT status FROM pedido") == status
    assert "Alterar status" not in cliente.get(f"/admin/pedidos/{pedido}").text

    enviar("/sair")
    enviar("/entrar", {"email": "cliente@exemplo.com", "senha": "senha1234"})
    assert "Entregue" in cliente.get(f"/pedidos/{pedido}").text


@pytest.mark.parametrize("anteriores", [[], ["EM_PREPARO"]], ids=["recebido", "em-preparo"])
def test_cancelar_devolve_estoque(enviar, admin, pedido, consultar, anteriores):
    """CT22 — o cancelamento devolve o estoque uma única vez (RN06)."""
    for status in anteriores:
        mudar(enviar, pedido, status)
    assert consultar("SELECT estoque FROM produto") == 7
    assert "Status do pedido atualizado para Cancelado." in mudar(enviar, pedido, "CANCELADO")
    assert consultar("SELECT estoque FROM produto") == 10
    assert "Não é possível mudar o pedido para este status." in mudar(enviar, pedido, "CANCELADO")
    assert consultar("SELECT estoque FROM produto") == 10


@pytest.mark.parametrize("status", ["CANCELADO", "RECEBIDO", "PRONTO", "XYZ", ""])
def test_pedido_entregue_e_final(enviar, admin, pedido, consultar, status):
    """CT22 — pedido Entregue não aceita nova mudança."""
    for anterior in ("EM_PREPARO", "PRONTO", "ENTREGUE"):
        mudar(enviar, pedido, anterior)
    assert "Não é possível mudar o pedido para este status." in mudar(enviar, pedido, status)
    assert consultar("SELECT status FROM pedido") == "ENTREGUE"
    assert consultar("SELECT estoque FROM produto") == 7


def test_status_de_pedido_inexistente(enviar, admin):
    """CT22 — pedido inexistente resulta em 404."""
    assert enviar("/admin/pedidos/999999/status", {"status": "PRONTO"}).status_code == 404


def test_edicao_com_estoque_desatualizado(
    cliente, enviar, admin, consultar, executar, criar_produto
):
    """CT19 — formulário aberto antes de uma venda não sobrescreve o estoque."""
    numero = criar_produto()
    pagina = cliente.get(f"/admin/produtos/{numero}").text
    assert 'name="estoque_original" type="hidden" value="10"' in pagina
    categoria = consultar("SELECT categoria_id FROM produto")
    dados = {**PRODUTO, "categoria_id": str(categoria), "estoque": "10", "estoque_original": "10"}

    executar("UPDATE produto SET estoque = 9")  # venda ocorrida durante a edição
    resposta = enviar(f"/admin/produtos/{numero}", dados, follow_redirects=True)
    assert "O estoque deste produto mudou enquanto o formulário estava aberto (atual: 9)" in (
        resposta.text
    )
    assert consultar("SELECT estoque FROM produto") == 9
    assert consultar("SELECT descricao FROM produto") is None

    dados["estoque_original"] = "9"
    dados["estoque"] = "9"
    assert enviar(f"/admin/produtos/{numero}", dados).status_code == 303
    assert consultar("SELECT descricao FROM produto") == "Coco e cravo."


def test_cancelamento_que_ultrapassaria_o_estoque_maximo(
    enviar, admin, pedido, consultar, executar
):
    """CT22 — sem devolução parcial: o cancelamento é recusado e nada muda (RN06)."""
    executar("UPDATE produto SET estoque = 9998")
    html = mudar(enviar, pedido, "CANCELADO")
    assert "passaria de 9999 unidades" in html
    assert consultar("SELECT status FROM pedido") == "RECEBIDO"
    assert consultar("SELECT estoque FROM produto") == 9998

    executar("UPDATE produto SET estoque = 9996")
    assert "Status do pedido atualizado para Cancelado." in mudar(enviar, pedido, "CANCELADO")
    assert consultar("SELECT estoque FROM produto") == 9999
