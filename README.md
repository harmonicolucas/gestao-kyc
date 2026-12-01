# Plataforma de Gestao de Clientes e Conformidade KYC

Campos, regras e avaliador estao separados em `src/kyc`. As fichas de exemplo vivem em `dados/amostras.json`.

O estado fica aprovado, pendente ou rejeitado. Os documentos ficticios comecam por BI-1000000.

```
PYTHONPATH=src python3 -m kyc
PYTHONPATH=src python3 tests/test_kyc.py
```

## Documentacao

- [Arquitectura](docs/arquitectura.md)
- [Regras](docs/regras.md)

Outubro de 2025 a dezembro de 2026.
