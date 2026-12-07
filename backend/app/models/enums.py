"""Valores de domínio, idênticos aos CHECK do schema.sql."""

from enum import StrEnum


class Perfil(StrEnum):
    CLIENTE = "CLIENTE"
    ADMIN = "ADMIN"
