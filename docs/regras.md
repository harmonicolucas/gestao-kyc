# Regras

A data de hoje entra como `AAAA-MM-DD`. Os numeros de documento dos exemplos sao ficticios.

1. Cada campo vazio gera `Falta preencher <campo>`.
2. Documento preenchido que nao comeca por `BI-` gera rejeicao.
3. Validade anterior a hoje gera rejeicao.
4. Se algum motivo comeca por `O documento`, o estado e `rejeitado`.
5. Se so faltam campos, o estado e `pendente`.
6. Sem motivos, o estado e `aprovado`.

Uma ficha expirada e incompleta fica rejeitada. O prazo pesa mais do que o campo em falta.
