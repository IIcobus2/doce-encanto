"""RF06 — carrinho de compras."""

import pytest


def carrinho_da_sessao(cliente) -> dict:
    with cliente.session_transaction() as sessao:
        return sessao.get("carrinho", {})


def pagina(cliente) -> str:
    return cliente.get("/carrinho").get_data(as_text=True)


def test_adicionar_alterar_e_remover(cliente, enviar, criar_produto):
    """CT10 — itens, subtotal e contador do cabeçalho."""
    brigadeiro = criar_produto()
    pao = criar_produto(nome="Pão de mel", preco="8.00")
    assert "Seu carrinho está vazio." in pagina(cliente)

    resposta = enviar(f"/carrinho/adicionar/{brigadeiro}", {"quantidade": "4"})
    assert resposta.status_code == 303
    assert "Produto adicionado ao carrinho." in pagina(cliente)
    enviar(f"/carrinho/adicionar/{brigadeiro}", {"quantidade": "2"})
    enviar(f"/carrinho/adicionar/{pao}", {"quantidade": "1"})
    html = pagina(cliente)
    assert "R$ 35,00" in html
    assert "Carrinho (7)" in html

    enviar(f"/carrinho/atualizar/{brigadeiro}", {"quantidade": "2"})
    assert "R$ 17,00" in pagina(cliente)

    enviar(f"/carrinho/remover/{pao}")
    assert carrinho_da_sessao(cliente) == {str(brigadeiro): 2}
    enviar(f"/carrinho/remover/{brigadeiro}")
    assert "Seu carrinho está vazio." in pagina(cliente)


@pytest.mark.parametrize(
    ("estoque", "quantidade", "maximo"),
    [(5, "6", 5), (50, "21", 20), (5, "0", 5), (5, "-2", 5), (5, "abc", 5), (5, "", 5)],
)
def test_quantidade_recusada(cliente, enviar, criar_produto, estoque, quantidade, maximo):
    """CT11 — fora de 1 até min(estoque, 20) nada é adicionado (RN02)."""
    produto = criar_produto(estoque=estoque)
    resposta = enviar(
        f"/carrinho/adicionar/{produto}", {"quantidade": quantidade}, follow_redirects=True
    )
    assert f"Quantidade indisponível. Máximo: {maximo}." in resposta.get_data(as_text=True)
    assert carrinho_da_sessao(cliente) == {}


def test_limite_considera_o_que_ja_esta_no_carrinho(cliente, enviar, criar_produto):
    """CT11 — a soma e a atualização também respeitam o limite."""
    produto = criar_produto(estoque=5)
    enviar(f"/carrinho/adicionar/{produto}", {"quantidade": "3"})
    for url, quantidade in (("adicionar", "3"), ("atualizar", "6")):
        enviar(f"/carrinho/{url}/{produto}", {"quantidade": quantidade})
        assert carrinho_da_sessao(cliente) == {str(produto): 3}


def test_produto_esgotado(cliente, enviar, criar_produto):
    """CT11 — produto esgotado não entra no carrinho."""
    produto = criar_produto(estoque=0)
    resposta = enviar(f"/carrinho/adicionar/{produto}", {"quantidade": "1"}, follow_redirects=True)
    assert "Este produto está esgotado." in resposta.get_data(as_text=True)
    assert carrinho_da_sessao(cliente) == {}


def test_preco_e_estoque_relidos_do_banco(cliente, enviar, criar_produto, executar):
    """CT10 — o carrinho mostra o preço atual e avisa quando o estoque diminui."""
    produto = criar_produto()
    enviar(f"/carrinho/adicionar/{produto}", {"quantidade": "4"})
    executar("UPDATE produto SET preco = 5, estoque = 3 WHERE id = :id", id=produto)
    html = pagina(cliente)
    assert "R$ 20,00" in html
    assert "Quantidade indisponível. Máximo: 3." in html


def test_produto_excluido_sai_do_carrinho(cliente, enviar, criar_produto, executar):
    """CT10 — um produto que deixou de existir é descartado."""
    produto = criar_produto()
    enviar(f"/carrinho/adicionar/{produto}", {"quantidade": "1"})
    executar("DELETE FROM produto WHERE id = :id", id=produto)
    assert "Seu carrinho está vazio." in pagina(cliente)
    assert carrinho_da_sessao(cliente) == {}
