---
titulo: "'Beat the Market' Revisited: An Independent Replication and Statistical Audit of an Intraday Momentum Strategy"
autores: "Delgado"
ano: 2026
link: https://doi.org/10.2139/ssrn.7323419
id: "ssrn:7323419"
tipo: direcional
mercado_original: "SPY, dados de 1 minuto 2000-2026"
aplicavel_brasil: parcial
score: 71
veredito: "focar"
data_analise: 2026-12-12
---

## Resumo da estratégia
Replica a estratégia de momentum intradiário de série temporal de Zarattini, Aziz e Barbon (SPY): entrada por rompimento de 'noise band' com confirmação por VWAP (preço típico), saída no fechamento ou stop; uma ou poucas operações por dia, long/short no índice. Avalia o período pós-publicação e filtros adicionais com controle de overfitting (PBO, Deflated Sharpe).

## Como replicar no Brasil
WIN/IND (ou BOVA11), dados de 1 minuto da B3. Não replicável com dados diários.

## Lucratividade
- Sharpe original (como reportado no paper): Replicação na janela do paper (mai/2007-abr/2024): Sharpe 1,317 (original reportado 1,33). Pós-publicação: mai/2024-ago/2025 Sharpe 1,057 (ou 1,284 desde a data exata de publicação); set/2025-ago/2026 Sharpe -0,461; agrupado mai/2024-ago/2026 0,35. Especificação final: Sharpe 1,274 (2000-2026).
- Retorno anualizado original: Retorno total 1.989% na janela do paper (original: 1.985%, 19,6% a.a.); 2024: 31,8%; jan-ago/2025: 1,4%; set/2025-ago/2026: -8,1%. Especificação final: 2.110,6% total 2000-2026, drawdown máx. -14,8%. PBO 38,49%-40,87%.
- Período e out-of-sample: Pós-publicação mai/2024-ago/2026 (genuinamente OOS para a regra original); filtros adicionais escolhidos olhando 2024-2026 (não são OOS).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,66
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não especificado no resumo.
- Sharpe final usado no score: 0,66

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | EUA, portável para WIN |
| Replicabilidade | 4 | código de referência dos autores originais é público; exige dados de 1 minuto |
| Lucratividade esperada | 3 | Sharpe final 0,66. |
| Robustez | 3 | auditoria séria (PBO, DSR), mas regime recente negativo |
| Custos e capacidade | 5 | futuro líquido, poucas operações/dia |

Score = 25×3/5 + 25×4/5 + 20×3/5 + 15×3/5 + 15×5/5 = **71**

## Riscos e pontos de atenção
Regime recente negativo (Sharpe -0,46 em set/2025-ago/2026) e explosão de opções 0DTE nos EUA, que não tem paralelo igual na B3 (mas a B3 tem opções semanais de Ibovespa/BOVA11). Só o resumo foi lido.

Fontes lidas:
- https://api.crossref.org/works/10.2139/ssrn.7323419 (resumo verbatim via Crossref (primária, só resumo; PDF do SSRN não acessado))

## Backtest
Status: não feito: estratégia intradiária (dados de 1 minuto)

