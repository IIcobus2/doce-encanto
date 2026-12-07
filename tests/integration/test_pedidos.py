"""RF07 e RF08 — finalização e acompanhamento dos pedidos."""

from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest

from app.models.enums import FormaPagamento, Modalidade
from app.services import pedido_service
from app.services.excecoes import EstoqueInsuficienteError, RegraNegocioError

ENDERECO = "Rua Exemplo, 10 - Centro"
ENTREGA = {"modalidade": "ENTREGA", "endereco": ENDERECO, "forma_pagamento": "PIX"}


def carrinho_da_sessao(cliente) -> dict:
    with cliente.session_transaction() as sessao:
        return sessao.get("carrinho", {})


@pytest.fixture
def produto(enviar, criar_produto):
    """Produto com estoque 10 e duas unidades já no carrinho."""
    produto_id = criar_produto()
    enviar(f"/carrinho/adicionar/{produto_id}", {"quantidade": "2"})
    return produto_id


def test_visitante_vai_ao_login_e_volta(cliente, enviar, criar_usuario, produto):
    """CT12 — sem login não há finalização; o carrinho é mantido (RN03)."""
    resposta = cliente.get("/pedidos/finalizar")
    assert resposta.status_code == 302
    assert resposta.location == "/entrar?next=%2Fpedidos%2Ffinalizar"
    assert enviar("/pedidos/finalizar", ENTREGA).status_code == 302

    criar_usuario()
    login = enviar(
        "/entrar",
        {"email": "cliente@exemplo.com", "senha": "senha1234", "next": "/pedidos/finalizar"},
    )
    assert login.location == "/pedidos/finalizar"
    assert carrinho_da_sessao(cliente) == {str(produto): 2}
    html = cliente.get(login.location).get_data(as_text=True)
    assert "O pagamento é simulado" in html
    assert "Rua Fictícia, 100" in html
    assert "R$ 17,00" in html  # subtotal 9,00 + taxa 8,00


def test_finalizar_com_entrega(cliente, enviar, autenticar, consultar, produto):
    """CT13 — pedido Recebido, taxa, preço gravado, estoque baixado e carrinho vazio."""
    autenticar()
    resposta = enviar("/pedidos/finalizar", {**ENTREGA, "observacao": "Sem granulado"})
    assert resposta.status_code == 303
    numero = consultar("SELECT id FROM pedido")
    assert resposta.location == f"/pedidos/{numero}"
    html = cliente.get(resposta.location).get_data(as_text=True)
    assert f"Pedido nº {numero} recebido!" in html
    for trecho in ("Recebido", ENDERECO, "R$ 8,00", "R$ 17,00", "Pix (simulado)", "Sem granulado"):
        assert trecho in html

    assert consultar("SELECT status FROM pedido") == "RECEBIDO"
    assert consultar("SELECT taxa_entrega::text FROM pedido") == "8.00"
    assert consultar("SELECT preco_unitario::text FROM item_pedido") == "4.50"
    assert consultar("SELECT quantidade FROM item_pedido") == 2
    assert consultar("SELECT estoque FROM produto") == 8
    assert carrinho_da_sessao(cliente) == {}


def test_finalizar_com_retirada(cliente, enviar, autenticar, consultar, produto):
    """CT14 — retirada sem endereço e sem taxa, mesmo que o campo seja enviado."""
    autenticar()
    resposta = enviar(
        "/pedidos/finalizar", {**ENTREGA, "modalidade": "RETIRADA", "forma_pagamento": "CARTAO"}
    )
    assert resposta.status_code == 303
    assert consultar("SELECT endereco_entrega FROM pedido") is None
    assert consultar("SELECT taxa_entrega::text FROM pedido") == "0.00"
    html = cliente.get(resposta.location).get_data(as_text=True)
    assert "Retirada na loja" in html
    assert "Rua Fictícia, 100" in html
    assert "R$ 9,00" in html


@pytest.mark.parametrize(
    ("dados", "mensagem"),
    [
        ({"endereco": ""}, "Informe o endereço de entrega."),
        ({"endereco": "   "}, "Informe o endereço de entrega."),
        ({"endereco": "Rua A, 1"}, "O endereço deve ter pelo menos 10 caracteres."),
        ({"forma_pagamento": ""}, 'id="forma_pagamento-erro"'),
        ({"modalidade": "DRONE"}, 'id="modalidade-erro"'),
        ({"observacao": "x" * 301}, "A observação deve ter no máximo 300 caracteres."),
    ],
)
def test_dados_invalidos(cliente, enviar, autenticar, consultar, produto, dados, mensagem):
    """CT15 — mensagem junto ao campo, dados mantidos e nada gravado."""
    autenticar()
    resposta = enviar("/pedidos/finalizar", {**ENTREGA, "observacao": "Manter isto", **dados})
    assert resposta.status_code == 422
    html = resposta.get_data(as_text=True)
    assert mensagem in html
    if "observacao" not in dados:
        assert "Manter isto" in html
    assert consultar("SELECT count(*) FROM pedido") == 0
    assert carrinho_da_sessao(cliente) == {str(produto): 2}


@pytest.mark.parametrize(
    "alteracao",
    ["UPDATE produto SET estoque = 1", "UPDATE produto SET ativo = false"],
    ids=["estoque-reduzido", "produto-desativado"],
)
def test_estoque_acabou_antes_da_confirmacao(
    cliente, enviar, autenticar, criar_produto, consultar, executar, produto, alteracao
):
    """CT16 — nada é gravado, nenhum estoque muda e a mensagem cita o item (RN06)."""
    autenticar()
    outro = criar_produto(nome="Pão de mel")
    enviar(f"/carrinho/adicionar/{outro}", {"quantidade": "1"})
    executar(f"{alteracao} WHERE id = :id", id=produto)
    estoque = consultar("SELECT sum(estoque) FROM produto")

    resposta = enviar("/pedidos/finalizar", ENTREGA)
    assert resposta.status_code == 303
    assert resposta.location == "/carrinho"
    assert (
        "Alguns itens não têm estoque suficiente: Brigadeiro tradicional. Ajuste seu carrinho."
        in cliente.get("/carrinho").get_data(as_text=True)
    )
    assert consultar("SELECT count(*) FROM pedido") == 0
    assert consultar("SELECT count(*) FROM item_pedido") == 0
    assert consultar("SELECT sum(estoque) FROM produto") == estoque


def test_compras_simultaneas_da_ultima_unidade(app, criar_usuario, criar_produto, consultar):
    """CT16 — o bloqueio das linhas impede vender a mesma unidade duas vezes."""
    usuario = criar_usuario()
    produto_id = criar_produto(estoque=1)
    largada = Barrier(2)

    def comprar(_indice):
        with app.app_context():
            largada.wait()
            try:
                pedido_service.finalizar(
                    usuario, {produto_id: 1}, Modalidade.RETIRADA, FormaPagamento.PIX
                )
            except EstoqueInsuficienteError:
                return False
            return True

    with ThreadPoolExecutor(2) as executor:
        resultados = list(executor.map(comprar, range(2)))
    assert sorted(resultados) == [False, True]
    assert consultar("SELECT count(*) FROM pedido") == 1
    assert consultar("SELECT estoque FROM produto") == 0


@pytest.mark.parametrize(
    ("quantidades", "endereco"), [({}, ENDERECO), ({1: 1}, ""), ({1: 1}, "curto")]
)
def test_servico_recusa_dados_invalidos(app, quantidades, endereco):
    """CT15 — o serviço valida os dados mesmo sem o formulário."""
    with app.app_context(), pytest.raises(RegraNegocioError):
        pedido_service.finalizar(1, quantidades, Modalidade.ENTREGA, FormaPagamento.PIX, endereco)


def test_carrinho_vazio_nao_finaliza(enviar, autenticar):
    """CT15 — sem itens, volta ao carrinho."""
    autenticar()
    assert enviar("/pedidos/finalizar", ENTREGA).location == "/carrinho"


def test_meus_pedidos(cliente, enviar, autenticar, criar_usuario, consultar, produto, app):
    """CT17 — somente os próprios pedidos, mais recentes primeiro; o alheio é 404 (RN11)."""
    outro = criar_usuario(email="outra@exemplo.com")
    with app.app_context():
        alheio = pedido_service.finalizar(
            outro, {produto: 1}, Modalidade.RETIRADA, FormaPagamento.PIX
        ).id
    autenticar()
    assert "Você ainda não fez pedidos" in cliente.get("/pedidos").get_data(as_text=True)

    primeiro = enviar("/pedidos/finalizar", ENTREGA).location
    enviar(f"/carrinho/adicionar/{produto}", {"quantidade": "1"})
    segundo = enviar("/pedidos/finalizar", ENTREGA).location

    html = cliente.get("/pedidos").get_data(as_text=True)
    assert html.index(f'href="{segundo}"') < html.index(f'href="{primeiro}"')
    assert f'href="/pedidos/{alheio}"' not in html
    assert "Meus pedidos" in html
    assert cliente.get(f"/pedidos/{alheio}").status_code == 404
    assert cliente.get("/pedidos/999999").status_code == 404


def test_meus_pedidos_exige_login(cliente):
    """CT17 — visitante é levado ao login."""
    assert cliente.get("/pedidos").status_code == 302
    assert cliente.get("/pedidos/1").status_code == 302


def test_produto_excluido_durante_a_finalizacao(
    cliente, enviar, autenticar, consultar, executar, criar_produto
):
    """CT16 — produto retirado após a exibição da finalização: nenhum pedido parcial (RN06)."""
    mantido = criar_produto(nome="Brigadeiro tradicional")
    retirado = criar_produto(nome="Beijinho de coco")
    enviar(f"/carrinho/adicionar/{mantido}", {"quantidade": "2"})
    enviar(f"/carrinho/adicionar/{retirado}", {"quantidade": "3"})
    autenticar()
    assert cliente.get("/pedidos/finalizar").status_code == 200

    executar("DELETE FROM produto WHERE id = :id", id=retirado)
    resposta = enviar("/pedidos/finalizar", ENTREGA)

    assert resposta.status_code == 303
    assert resposta.location == "/carrinho"
    assert consultar("SELECT count(*) FROM pedido") == 0
    assert consultar("SELECT estoque FROM produto WHERE id = :id", id=mantido) == 10
    assert "Alguns itens não têm estoque suficiente" in cliente.get("/carrinho").text
