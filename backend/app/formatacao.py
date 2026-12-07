"""Filtros de exibição das páginas: moeda e data/hora."""

from datetime import datetime
from decimal import Decimal
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Sao_Paulo")


def moeda(valor: Decimal) -> str:
    """Formato brasileiro: R$ 1.234,56."""
    texto = f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))
    return f"R$ {texto}"


def data_hora(valor: datetime) -> str:
    """dd/mm/aaaa hh:mm no horário de São Paulo."""
    return valor.astimezone(FUSO).strftime("%d/%m/%Y %H:%M")
