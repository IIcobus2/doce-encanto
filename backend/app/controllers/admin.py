"""Área administrativa (HU21)."""

from functools import wraps

from flask import Blueprint, abort, render_template
from flask_login import current_user

from app.extensions import login_manager

bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_obrigatorio(visao):
    """Visitante é levado ao login; cliente recebe 403 (RF020)."""

    @wraps(visao)
    def protegida(*args, **kwargs):
        if not current_user.is_authenticated:
            return login_manager.unauthorized()
        if not current_user.eh_admin():
            abort(403)
        return visao(*args, **kwargs)

    return protegida


@bp.get("", strict_slashes=False)
@admin_obrigatorio
def painel():
    return render_template("admin/painel.html")
