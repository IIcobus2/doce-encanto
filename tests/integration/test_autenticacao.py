"""HU06, HU07 e HU21 — entrada, saída e controle de acesso."""

import pytest
from conftest import SENHA

MSG_INVALIDO = "E-mail ou senha inválidos."


def entrar(enviar, email="cliente@exemplo.com", senha=SENHA, **extra):
    return enviar("/entrar", {"email": email, "senha": senha, **extra})


def test_cliente_volta_ao_destino_interno(cliente, enviar, criar_usuario):
    """CT014 — login de cliente segue o `next` interno e mostra o nome no menu."""
    criar_usuario()
    formulario = cliente.get("/entrar?next=/privacidade").get_data(as_text=True)
    assert 'name="next" value="/privacidade"' in formulario

    resposta = entrar(enviar, email=" Cliente@Exemplo.com ", next="/privacidade")
    assert resposta.status_code == 303
    assert resposta.location == "/privacidade"
    assert "Olá, Cliente Teste" in cliente.get("/").get_data(as_text=True)


@pytest.mark.parametrize("destino", ["https://malicioso", "//malicioso", ""])
def test_next_externo_e_ignorado(enviar, criar_usuario, destino):
    """CT014 — `next` externo é descartado."""
    criar_usuario()
    assert entrar(enviar, next=destino).location == "/"


def test_admin_vai_para_o_painel(cliente, enviar, criar_usuario):
    """CT014 — login de administrador vai para /admin."""
    criar_usuario(email="admin@exemplo.com", admin=True, nome="Admin Teste")
    resposta = entrar(enviar, email="admin@exemplo.com", next="/privacidade")
    assert resposta.location == "/admin"
    painel = cliente.get("/admin")
    assert painel.status_code == 200
    assert "Painel administrativo" in painel.get_data(as_text=True)


def test_login_preserva_o_carrinho_e_descarta_o_resto(cliente, enviar, criar_usuario):
    """CT014 — a sessão é renovada no login, mantendo o carrinho (SD03)."""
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
    """CT015 — a mesma mensagem para qualquer falha de login (RN021)."""
    criar_usuario(ativo=ativo)
    resposta = entrar(enviar, email=email, senha=senha)
    assert resposta.status_code == 200
    html = resposta.get_data(as_text=True)
    assert MSG_INVALIDO in html
    assert 'aria-invalid="true"' not in html
    assert cliente.get("/admin").status_code == 302


def test_conta_desativada_perde_a_sessao(app, cliente, enviar, criar_usuario):
    """CT015 — desativar a conta encerra o acesso já autenticado (RN021)."""
    from app.extensions import db

    criar_usuario()
    entrar(enviar)
    with app.app_context():
        db.session.execute(db.text("UPDATE usuario SET ativo = false"))
        db.session.commit()
    assert cliente.get("/admin").status_code == 302


def test_logout(cliente, enviar, criar_usuario):
    """CT016 — sair encerra a sessão; rota protegida volta a exigir login."""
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


@pytest.mark.parametrize("url", ["/cadastro", "/entrar", "/sair"])
def test_post_sem_token_csrf(cliente, url):
    """CT017 — POST sem token CSRF responde 400 com a página TE04."""
    resposta = cliente.post(url, data={"email": "cliente@exemplo.com", "senha": SENHA})
    assert resposta.status_code == 400
    assert "Sua sessão expirou. Recarregue a página e tente novamente." in resposta.get_data(
        as_text=True
    )


@pytest.mark.parametrize("url", ["/admin", "/admin/"])
def test_visitante_no_admin_vai_ao_login(cliente, url):
    """CT050 — visitante é redirecionado ao login (HU21 CA#1)."""
    resposta = cliente.get(url)
    assert resposta.status_code == 302
    assert resposta.location.startswith("/entrar?next=")


def test_cliente_no_admin_recebe_403(cliente, enviar, criar_usuario):
    """CT050 — cliente autenticado vê "Acesso negado" (HU21 CA#2)."""
    criar_usuario()
    entrar(enviar)
    resposta = cliente.get("/admin")
    assert resposta.status_code == 403
    assert "Acesso negado. Esta área é restrita." in resposta.get_data(as_text=True)
