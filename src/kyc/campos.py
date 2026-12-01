"""Campos que uma ficha de exemplo tem de trazer."""

CAMPOS = ("nome", "documento", "nascimento", "nacionalidade", "validade")


def em_falta(cliente):
    return [campo for campo in CAMPOS if not str(cliente.get(campo) or "").strip()]
