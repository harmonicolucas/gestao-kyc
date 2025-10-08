"""Confere se a ficha de um cliente de exemplo esta completa."""

CAMPOS = ("nome", "documento", "nascimento", "nacionalidade", "validade")

AMOSTRAS = [
    {
        "nome": "Ana Mabjaia",
        "documento": "BI-10000001",
        "nascimento": "1998-04-12",
        "nacionalidade": "Mocambicana",
        "validade": "2030-04-12",
    },
    {
        "nome": "Carlos Sitoe",
        "documento": "BI-10000002",
        "nascimento": "2001-11-03",
        "nacionalidade": "Mocambicana",
        "validade": "2020-01-01",
    },
    {
        "nome": "",
        "documento": "BI-10000003",
        "nascimento": "1990-01-01",
        "nacionalidade": "Mocambicana",
        "validade": "2028-01-01",
    },
    {
        "nome": "Lina Cossa",
        "documento": "12345",
        "nascimento": "1995-06-06",
        "nacionalidade": "Mocambicana",
        "validade": "2029-06-06",
    },
]


def avaliar(cliente, hoje):
    motivos = []
    for campo in CAMPOS:
        if not str(cliente.get(campo) or "").strip():
            motivos.append(f"Falta preencher {campo}.")
    documento = str(cliente.get("documento") or "").strip()
    if documento and not documento.startswith("BI-"):
        motivos.append("O documento deve comecar por BI-.")
    validade = str(cliente.get("validade") or "").strip()
    if validade and validade < hoje:
        motivos.append("O documento esta fora de validade.")
    if any(motivo.startswith("O documento") for motivo in motivos):
        estado = "rejeitado"
    elif motivos:
        estado = "pendente"
    else:
        estado = "aprovado"
    return {"estado": estado, "motivos": motivos}


def resumir(clientes, hoje):
    return [{"nome": cliente.get("nome") or "(sem nome)", **avaliar(cliente, hoje)} for cliente in clientes]


if __name__ == "__main__":
    for ficha in resumir(AMOSTRAS, "2026-12-01"):
        print(f"{ficha['nome']}: {ficha['estado']}")
        for motivo in ficha["motivos"]:
            print(f"  - {motivo}")
