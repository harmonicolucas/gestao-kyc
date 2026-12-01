import json
from pathlib import Path

from .avaliador import resumir


def main():
    origem = Path(__file__).resolve().parents[2] / "dados" / "amostras.json"
    clientes = json.loads(origem.read_text(encoding="utf-8"))
    for ficha in resumir(clientes, "2026-12-01"):
        print(f"{ficha['nome']}: {ficha['estado']}")
        for motivo in ficha["motivos"]:
            print(f"  - {motivo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
