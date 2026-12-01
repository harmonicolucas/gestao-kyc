"""Regras que recusam a ficha, mesmo com os campos preenchidos."""


def documento_invalido(cliente):
    documento = str(cliente.get("documento") or "").strip()
    if documento and not documento.startswith("BI-"):
        return "O documento deve comecar por BI-."
    return None


def documento_expirado(cliente, hoje):
    validade = str(cliente.get("validade") or "").strip()
    if validade and validade < hoje:
        return "O documento esta fora de validade."
    return None
