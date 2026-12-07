"""RF01 a RF03 — vitrine e detalhe do produto."""

import pytest


def pagina(cliente, url="/") -> str:
    return cliente.get(url).get_data(as_text=True)


def test_vitrine_mostra_nome_e_preco(cliente, criar_produto):
    """CT01 — produtos ativos de categorias ativas, com nome, preço e imagem."""
    criar_produto()
    criar_produto(nome="Caixa presente", preco="1234.56")
    html = pagina(cliente)
    assert "Brigadeiro tradicional" in html
    assert "R$ 4,50" in html
    assert "R$ 1.234,56" in html
    assert "/static/img/sem-imagem.svg" in html
    assert cliente.get("/static/img/sem-imagem.svg").status_code == 200


def test_vitrine_sem_produtos(cliente):
    """CT01 — estado sem dados."""
    assert "Ainda não há doces disponíveis" in pagina(cliente)


def test_inativos_nao_aparecem(cliente, criar_produto):
    """CT02 — produto inativo ou de categoria inativa fica oculto (RN01)."""
    inativo = criar_produto(nome="Doce desativado", ativo=False)
    oculto = criar_produto(nome="Doce oculto", categoria="Antigos", categoria_ativa=False)
    html = pagina(cliente)
    assert "Doce desativado" not in html
    assert "Doce oculto" not in html
    assert "Antigos" not in html
    assert cliente.get(f"/produtos/{inativo}").status_code == 404
    assert cliente.get(f"/produtos/{oculto}").status_code == 404


def test_esgotado_sem_opcao_de_compra(cliente, criar_produto):
    """CT03 — estoque zero aparece como "Esgotado", sem botão de compra."""
    produto = criar_produto(estoque=0)
    assert "Esgotado" in pagina(cliente)
    detalhe = pagina(cliente, f"/produtos/{produto}")
    assert "Este produto está esgotado." in detalhe
    assert "Adicionar ao carrinho" not in detalhe


def test_filtro_por_categoria(cliente, criar_produto, consultar):
    """CT04 — somente os produtos da categoria escolhida."""
    criar_produto()
    criar_produto(nome="Cupcake de limão", categoria="Cupcakes")
    categoria = consultar("SELECT id FROM categoria WHERE nome = 'Cupcakes'")
    html = pagina(cliente, f"/?categoria={categoria}")
    assert "Cupcake de limão" in html
    assert "Brigadeiro tradicional" not in html


@pytest.mark.parametrize("valor", ["abc", "99999999999999999999", "-1"])
def test_filtro_invalido_e_ignorado(cliente, criar_produto, valor):
    """CT04 — parâmetro inválido não gera erro."""
    criar_produto()
    resposta = cliente.get(f"/?categoria={valor}")
    assert resposta.status_code == 200
    assert "Brigadeiro tradicional" in resposta.get_data(as_text=True)


def test_detalhe_do_produto(cliente, criar_produto):
    """CT05 — detalhes com quantidade limitada pelo estoque."""
    produto = criar_produto(estoque=7)
    html = pagina(cliente, f"/produtos/{produto}")
    assert "Brigadeiro tradicional" in html
    assert "R$ 4,50" in html
    assert 'max="7"' in html
    assert "Adicionar ao carrinho" in html


@pytest.mark.parametrize("numero", ["999999", "99999999999999999999"])
def test_produto_inexistente(cliente, numero):
    """CT05 — produto inexistente resulta em 404."""
    resposta = cliente.get(f"/produtos/{numero}")
    assert resposta.status_code == 404
    assert "Página não encontrada." in resposta.get_data(as_text=True)
