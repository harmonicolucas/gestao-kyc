import json
import unittest
from pathlib import Path

from kyc import avaliar

AMOSTRAS = json.loads(
    (Path(__file__).resolve().parents[1] / "dados" / "amostras.json").read_text(encoding="utf-8")
)


class KycTeste(unittest.TestCase):
    def test_aprovado(self):
        self.assertEqual(avaliar(AMOSTRAS[0], "2026-12-01")["estado"], "aprovado")

    def test_expirado(self):
        resultado = avaliar(AMOSTRAS[1], "2026-12-01")
        self.assertEqual(resultado["estado"], "rejeitado")
        self.assertTrue(any("validade" in motivo for motivo in resultado["motivos"]))

    def test_incompleto(self):
        self.assertEqual(avaliar(AMOSTRAS[2], "2026-12-01")["estado"], "pendente")

    def test_documento_invalido(self):
        self.assertEqual(avaliar(AMOSTRAS[3], "2026-12-01")["estado"], "rejeitado")


if __name__ == "__main__":
    unittest.main()
