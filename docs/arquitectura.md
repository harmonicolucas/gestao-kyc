# Arquitectura

| Peca | Papel |
| --- | --- |
| `dados/amostras.json` | Quatro fichas de exemplo. |
| `campos.py` | Lista de campos e os que faltam. |
| `regras.py` | Formato do documento e validade. Devolve texto ou nada. |
| `avaliador.py` | Junta os motivos e escolhe o estado. |
| `__main__.py` | Imprime o resumo das amostras em 2026-12-01. |

```
PYTHONPATH=src python3 -m kyc
PYTHONPATH=src python3 tests/test_kyc.py
```

Nao ha arquivo de clientes reais nem ligacao a um registo civil.
