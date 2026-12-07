"""Exceções de domínio."""


class RegraNegocioError(Exception):
    """Base das violações de regra de negócio; a mensagem pode ser exibida ao usuário."""


class EmailJaCadastradoError(RegraNegocioError):
    """Já existe uma conta com o e-mail informado (RN09)."""


class EstoqueInsuficienteError(RegraNegocioError):
    """Algum item do carrinho não pode ser atendido; nada é gravado (RN06)."""

    def __init__(self, itens: list[str]) -> None:
        self.itens = itens
        super().__init__(
            f"Alguns itens não têm estoque suficiente: {', '.join(itens)}. Ajuste seu carrinho."
        )
