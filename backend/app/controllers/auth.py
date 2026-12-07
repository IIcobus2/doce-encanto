"""Cadastro, entrada e saída (RF04, RF05)."""

from urllib.parse import urlsplit

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from flask_login import login_user, logout_user

from app.forms.auth import CadastroForm, EntrarForm
from app.models.usuario import Usuario
from app.services import auth_service
from app.services.excecoes import EmailJaCadastradoError, RegraNegocioError

bp = Blueprint("auth", __name__)

MSG_CONTA_CRIADA = "Conta criada com sucesso! Boas compras."
MSG_LOGIN_INVALIDO = "E-mail ou senha inválidos."
MSG_SAIU = "Você saiu da sua conta."


def caminho_interno(destino: str | None) -> str | None:
    """Aceita somente caminhos da própria aplicação (evita redirecionamento aberto)."""
    if not destino or not destino.startswith("/") or destino.startswith("//"):
        return None
    # Navegadores tratam "\" como "/" e descartam caracteres de controle.
    if "\\" in destino or not destino.isprintable():
        return None
    partes = urlsplit(destino)
    if partes.scheme or partes.netloc:
        return None
    return destino


def _iniciar_sessao(usuario: Usuario) -> None:
    """Descarta a sessão anterior, preservando o carrinho, e autentica."""
    carrinho = session.get("carrinho")
    session.clear()
    if carrinho is not None:
        session["carrinho"] = carrinho
    login_user(usuario)


@bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    form = CadastroForm()
    destino = caminho_interno(request.values.get("next"))
    if form.validate_on_submit():
        try:
            usuario = auth_service.cadastrar_cliente(
                form.nome.data, form.email.data, form.senha.data, form.telefone.data
            )
        except EmailJaCadastradoError as erro:
            form.email.errors.append(str(erro))
        except RegraNegocioError as erro:
            flash(str(erro), "erro")
        else:
            _iniciar_sessao(usuario)
            flash(MSG_CONTA_CRIADA, "sucesso")
            return redirect(destino or url_for("vitrine.inicio"), code=303)
    status = 422 if request.method == "POST" else 200
    return render_template("auth/cadastro.html", form=form, destino=destino), status


@bp.route("/entrar", methods=["GET", "POST"])
def entrar():
    form = EntrarForm()
    destino = caminho_interno(request.values.get("next"))
    erro_login = None
    status = 200
    if form.validate_on_submit():
        usuario = auth_service.autenticar(form.email.data, form.senha.data)
        if usuario is None:
            erro_login = MSG_LOGIN_INVALIDO
        else:
            _iniciar_sessao(usuario)
            if usuario.eh_admin():
                return redirect(url_for("admin.painel"), code=303)
            return redirect(destino or url_for("vitrine.inicio"), code=303)
    elif request.method == "POST":
        status = 422
    return (
        render_template("auth/entrar.html", form=form, destino=destino, erro_login=erro_login),
        status,
    )


@bp.post("/sair")
def sair():
    logout_user()
    session.clear()
    flash(MSG_SAIU, "info")
    return redirect(url_for("vitrine.inicio"), code=303)
