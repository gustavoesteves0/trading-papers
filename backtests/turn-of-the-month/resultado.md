# Backtest: Turn-of-the-month no BOVA11

Ficha relacionada: [`papers/2023-turn-of-the-month-etfs.md`](../../papers/2023-turn-of-the-month-etfs.md).

Regra: comprado em BOVA11 no último pregão do mês e nos 3 primeiros do mês seguinte (entra no fechamento do penúltimo pregão,
sai no fechamento do 3º); no resto do tempo, CDI. Datas conhecidas de antemão (sem look-ahead).
Custo: 5 bps de taxas + 2 bps de meio-spread por lado, 2 trocas por mês. BOVA11 a partir de 2009 (não há antes no COTAHIST).
Sharpe sobre o excesso de CDI.

| Estratégia | Retorno a.a. | Vol a.a. | Sharpe (excesso CDI) | Drawdown máx. |
|---|---|---|---|---|
| Buy-and-hold BOVA11 | 8,2% | 24,1% | 0,05 | -49,7% |
| TOM bruto (CDI fora) | 13,9% | 10,3% | 0,39 | -13,6% |
| **TOM líquido** | 12,0% | 10,3% | 0,23 | -15,2% |
| CDI | 10,0% | 0,2% | n/d | 0,0% |

Por período (TOM líquido, excesso sobre CDI):

| Período | Excesso a.a. | Sharpe |
|---|---|---|
| 2008-2009 | 26,0% | 1,78 |
| 2010-2015 | 2,2% | 0,21 |
| 2016-2019 | 2,0% | 0,20 |
| 2020-2021 | 0,9% | 0,08 |
| 2022-2026 | -1,3% | -0,15 |

Observação: o BOVA11 cotado no COTAHIST não inclui proventos (o ETF reinveste, então o impacto é pequeno).
