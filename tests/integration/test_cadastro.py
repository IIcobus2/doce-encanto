"""RF04 — Criar conta."""

import pytest
from sqlalchemy import select

from app.extensions import db
from app.models.enums import Perfil
from app.models.usuario import Usuario

DADOS = {
    "nome": "Maria Exemplo",
    "email": "maria@exemplo.com",
    "telefone": "(11) 90000-0000",
    "senha": "abcd1234",
    "confirmacao": "abcd1234",
    "aceite": "y",
}


def usuarios(app) -> list[Usuario]:
    with app.app_context():
        return list(db.session.scalars(select(Usuario)))


def test_cadastro_valido(app, cliente, enviar):
    """CT06 — cria CLIENTE, autentica e guarda apenas o hash."""
    resposta = enviar("/cadastro", DADOS)
    assert resposta.status_code == 303
    pagina = cliente.get(resposta.location).get_data(as_text=True)
    assert "Conta criada com sucesso! Boas compras." in pagina
    assert "Olá, Maria Exemplo" in pagina

    [usuario] = usuarios(app)
    assert usuario.perfil == Perfil.CLIENTE
    assert usuario.telefone == "11900000000"
    assert usuario.senha_hash != DADOS["senha"]
    assert usuario.verificar_senha(DADOS["senha"])


@pytest.mark.parametrize("email", ["maria@exemplo.com", "  Maria@Exemplo.com "])
def test_email_ja_cadastrado(app, enviar, criar_usuario, email):
    """CT07 — e-mail repetido, inclusive com outra caixa (RN09)."""
    criar_usuario(email="maria@exemplo.com")
    resposta = enviar("/cadastro", {**DADOS, "email": email})
    assert resposta.status_code == 422
    html = resposta.get_data(as_text=True)
    assert 'id="email-erro"' in html
    assert "Este e-mail já está cadastrado. Deseja entrar?" in html
    assert len(usuarios(app)) == 1


@pytest.mark.parametrize("senha", ["abc1234", "abcdefgh"])
def test_senha_fora_da_politica(app, enviar, senha):
    """CT07 — a regra da senha é exibida junto ao campo (RN09)."""
    resposta = enviar("/cadastro", {**DADOS, "senha": senha, "confirmacao": senha})
    assert resposta.status_code == 422
    html = resposta.get_data(as_text=True)
    assert 'id="senha-erro"' in html
    assert "A senha deve ter pelo menos 8 caracteres, com letras e números." in html
    assert usuarios(app) == []


def test_confirmacao_diferente_preserva_dados(app, enviar):
    """CT07 — mensagem, campos preservados e senhas vazias."""
    resposta = enviar("/cadastro", {**DADOS, "confirmacao": "outra1234"})
    assert resposta.status_code == 422
    html = resposta.get_data(as_text=True)
    assert "As senhas não coincidem." in html
    assert 'value="Maria Exemplo"' in html
    assert 'value="maria@exemplo.com"' in html
    assert "abcd1234" not in html
    assert "outra1234" not in html
    assert 'aria-invalid="true"' in html
    assert 'role="alert"' in html
    assert usuarios(app) == []


def test_perfil_forjado_e_ignorado(app, cliente, enviar):
    """CT06 — `perfil=ADMIN` no POST resulta em conta CLIENTE (RN10)."""
    assert enviar("/cadastro", {**DADOS, "perfil": "ADMIN"}).status_code == 303
    assert usuarios(app)[0].perfil == Perfil.CLIENTE
    assert cliente.get("/admin").status_code == 403


@pytest.mark.parametrize(
    ("campo", "valor"),
    [
        ("aceite", ""),
        ("telefone", "123"),
        ("telefone", "11abc000000"),
        ("nome", "M"),
        ("email", "sem-arroba"),
    ],
)
def test_campos_invalidos(app, enviar, campo, valor):
    """CT07 — validação no servidor dos demais campos, inclusive o aceite."""
    resposta = enviar("/cadastro", {**DADOS, campo: valor})
    assert resposta.status_code == 422
    assert f'id="{campo}-erro"' in resposta.get_data(as_text=True)
    assert usuarios(app) == []


def test_telefone_e_opcional(app, enviar):
    """CT06 — cadastro sem telefone grava NULL."""
    assert enviar("/cadastro", {**DADOS, "telefone": ""}).status_code == 303
    assert usuarios(app)[0].telefone is None


@pytest.mark.parametrize(
    ("destino", "esperado"),
    [("/pedidos/finalizar", "/pedidos/finalizar"), ("https://externo.exemplo", "/")],
)
def test_cadastro_volta_ao_destino_interno(enviar, destino, esperado):
    """CT12 — quem cria conta durante a compra volta à finalização; destino externo é ignorado."""
    resposta = enviar("/cadastro", {**DADOS, "next": destino})
    assert resposta.status_code == 303
    assert resposta.location == esperado
