# trading-papers

Pipeline semanal que busca papers acadêmicos, transforma cada um em uma ideia de trade sistemático e ranqueia, com foco em **equities Brasil**.

- `RUBRIC.md`: como o score é calculado
- `PIPELINE.md`: o que a rodada semanal faz
- `papers/`: uma ficha por paper
- `weekly/`: resumo de cada rodada
- `backtests/`: replicações com dados públicos

## Ranking

| # | Paper | Tipo | Mercado | Sharpe original | Sharpe c/ desconto | Score | Veredito | Backtest |
|---|---|---|---|---|---|---|---|---|
| | *(vazio até a primeira rodada)* | | | | | | | |

O Sharpe original é o reportado no paper. O Sharpe com desconto aplica o haircut definido em `RUBRIC.md` e eventuais custos Brasil; é ele que entra no score.
