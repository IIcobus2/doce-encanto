"""Valores de domínio, idênticos aos CHECK do schema.sql."""

from enum import StrEnum


class Perfil(StrEnum):
    CLIENTE = "CLIENTE"
    ADMIN = "ADMIN"


class Modalidade(StrEnum):
    ENTREGA = "ENTREGA"
    RETIRADA = "RETIRADA"

    @property
    def rotulo(self) -> str:
        return {"ENTREGA": "Entrega", "RETIRADA": "Retirada"}[self.value]


class FormaPagamento(StrEnum):
    PIX = "PIX"
    CARTAO = "CARTAO"
    NA_ENTREGA = "NA_ENTREGA"

    @property
    def rotulo(self) -> str:
        return {
            "PIX": "Pix (simulado)",
            "CARTAO": "Cartão (simulado)",
            "NA_ENTREGA": "Na entrega (simulado)",
        }[self.value]


class StatusPedido(StrEnum):
    RECEBIDO = "RECEBIDO"
    EM_PREPARO = "EM_PREPARO"
    PRONTO = "PRONTO"
    ENTREGUE = "ENTREGUE"
    CANCELADO = "CANCELADO"

    @property
    def rotulo(self) -> str:
        return {
            "RECEBIDO": "Recebido",
            "EM_PREPARO": "Em preparo",
            "PRONTO": "Pronto",
            "ENTREGUE": "Entregue",
            "CANCELADO": "Cancelado",
        }[self.value]
