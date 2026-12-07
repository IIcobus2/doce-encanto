"""RF05 e RF12 — entrada, saída e controle de acesso."""

import pytest
from conftest import SENHA

MSG_INVALIDO = "E-mail ou senha inválidos."


def entrar(enviar, email="cliente@exemplo.com", senha=SENHA, **extra):
    return enviar("/entrar", {"email": email, "senha": senha, **extra})


def test_cliente_volta_ao_destino_interno(cliente, enviar, criar_usuario):
    """CT08 — login de cliente segue o `next` interno e mostra o nome no menu."""
    criar_usuario()
    formulario = cliente.get("/entrar?next=/privacidade").get_data(as_text=True)
    assert 'name="next" value="/privacidade"' in formulario

    resposta = entrar(enviar, email=" Cliente@Exemplo.com ", next="/privacidade")
    assert resposta.status_code == 303
    assert resposta.location == "/privacidade"
    assert "Olá, Cliente Teste" in cliente.get("/").get_data(as_text=True)


@pytest.mark.parametrize("destino", ["https://malicioso", "//malicioso", ""])
def test_next_externo_e_ignorado(enviar, criar_usuario, destino):
    """CT08 — `next` externo é descartado."""
    criar_usuario()
    assert entrar(enviar, next=destino).location == "/"


def test_admin_vai_para_o_painel(cliente, enviar, criar_usuario):
    """CT08 — login de administrador vai para /admin."""
    criar_usuario(email="admin@exemplo.com", admin=True, nome="Admin Teste")
    resposta = entrar(enviar, email="admin@exemplo.com", next="/privacidade")
    assert resposta.location == "/admin"
    painel = cliente.get("/admin")
    assert painel.status_code == 200
    assert "Pedidos da loja" in painel.get_data(as_text=True)


def test_login_preserva_o_carrinho_e_descarta_o_resto(cliente, enviar, criar_usuario):
    """CT12 — a sessão é renovada no login, mantendo o carrinho (RN03)."""
    criar_usuario()
    with cliente.session_transaction() as sessao:
        sessao["carrinho"] = {"1": 2}
        sessao["outro"] = "x"
    entrar(enviar)
    with cliente.session_transaction() as sessao:
        assert sessao["carrinho"] == {"1": 2}
        assert "outro" not in sessao


@pytest.mark.parametrize(
    ("email", "senha", "ativo"),
    [
        ("cliente@exemplo.com", "errada123", True),
        ("ninguem@exemplo.com", SENHA, True),
        ("cliente@exemplo.com", SENHA, False),
    ],
    ids=["senha-errada", "email-inexistente", "conta-inativa"],
)
def test_mensagem_generica(cliente, enviar, criar_usuario, email, senha, ativo):
    """CT08 — a mesma mensagem para qualquer falha de login."""
    criar_usuario(ativo=ativo)
    resposta = entrar(enviar, email=email, senha=senha)
    assert resposta.status_code == 200
    html = resposta.get_data(as_text=True)
    assert MSG_INVALIDO in html
    assert 'aria-invalid="true"' not in html
    assert cliente.get("/admin").status_code == 302


def test_conta_desativada_perde_a_sessao(app, cliente, enviar, criar_usuario):
    """CT08 — desativar a conta encerra o acesso já autenticado."""
    from app.extensions import db

    criar_usuario()
    entrar(enviar)
    with app.app_context():
        db.session.execute(db.text("UPDATE usuario SET ativo = false"))
        db.session.commit()
    assert cliente.get("/admin").status_code == 302


def test_logout(cliente, enviar, criar_usuario):
    """CT09 — sair encerra a sessão; rota protegida volta a exigir login."""
    criar_usuario(email="admin@exemplo.com", admin=True)
    entrar(enviar, email="admin@exemplo.com")
    assert cliente.get("/admin").status_code == 200

    resposta = enviar("/sair")
    assert resposta.status_code == 303
    assert resposta.location == "/"
    assert "Você saiu da sua conta." in cliente.get("/").get_data(as_text=True)

    protegida = cliente.get("/admin")
    assert protegida.status_code == 302
    assert protegida.location == "/entrar?next=%2Fadmin"


@pytest.mark.parametrize(
    "url",
    [
        "/cadastro",
        "/entrar",
        "/sair",
        "/carrinho/adicionar/1",
        "/carrinho/atualizar/1",
        "/carrinho/remover/1",
        "/pedidos/finalizar",
        "/admin/categorias",
        "/admin/produtos/novo",
        "/admin/pedidos/1/status",
    ],
)
def test_post_sem_token_csrf(cliente, url):
    """CT24 — POST sem token CSRF é recusado com "Sessão expirada"."""
    resposta = cliente.post(url, data={"email": "cliente@exemplo.com", "senha": SENHA})
    assert resposta.status_code == 400
    assert "Sua sessão expirou. Recarregue a página e tente novamente." in resposta.get_data(
        as_text=True
    )


PAGINAS_ADMIN = [
    "/admin",
    "/admin/",
    "/admin/pedidos/1",
    "/admin/produtos",
    "/admin/produtos/novo",
    "/admin/produtos/1",
    "/admin/categorias",
    "/admin/categorias/1",
]
ACOES_ADMIN = [
    "/admin/pedidos/1/status",
    "/admin/produtos/1/situacao",
    "/admin/produtos/1/excluir",
    "/admin/categorias/1/situacao",
]


@pytest.mark.parametrize("url", ACOES_ADMIN)
@pytest.mark.parametrize("perfil", ["visitante", "cliente"])
def test_acoes_do_admin_sao_protegidas(cliente, enviar, autenticar, url, perfil):
    """CT23 — nem visitante nem cliente executam ações administrativas."""
    if perfil == "cliente":
        autenticar()
    assert enviar(url).status_code == (403 if perfil == "cliente" else 302)


@pytest.mark.parametrize("url", PAGINAS_ADMIN)
def test_visitante_no_admin_vai_ao_login(cliente, url):
    """CT23 — visitante é redirecionado ao login."""
    resposta = cliente.get(url)
    assert resposta.status_code == 302
    assert resposta.location.startswith("/entrar?next=")


@pytest.mark.parametrize("url", PAGINAS_ADMIN)
def test_cliente_no_admin_recebe_403(cliente, enviar, criar_usuario, url):
    """CT23 — cliente autenticado vê "Acesso negado"."""
    criar_usuario()
    entrar(enviar)
    resposta = cliente.get(url, follow_redirects=True)
    assert resposta.status_code == 403
    assert "Acesso negado. Esta área é restrita." in resposta.get_data(as_text=True)
