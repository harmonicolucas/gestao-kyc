"""Decide aprovado, pendente ou rejeitado."""

from .campos import em_falta
from .regras import documento_expirado, documento_invalido


def avaliar(cliente, hoje):
    motivos = [f"Falta preencher {campo}." for campo in em_falta(cliente)]
    for regra in (documento_invalido(cliente), documento_expirado(cliente, hoje)):
        if regra:
            motivos.append(regra)
    if any(motivo.startswith("O documento") for motivo in motivos):
        estado = "rejeitado"
    elif motivos:
        estado = "pendente"
    else:
        estado = "aprovado"
    return {"estado": estado, "motivos": motivos}


def resumir(clientes, hoje):
    return [{"nome": cliente.get("nome") or "(sem nome)", **avaliar(cliente, hoje)} for cliente in clientes]
