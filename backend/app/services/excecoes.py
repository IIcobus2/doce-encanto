"""Exceções de domínio."""


class RegraNegocioError(Exception):
    """Base das violações de regra de negócio; a mensagem pode ser exibida ao usuário."""


class EmailJaCadastradoError(RegraNegocioError):
    """Já existe uma conta com o e-mail informado (RN013)."""
