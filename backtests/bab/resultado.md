# Backtest: Betting against beta (Balbuena e Roquete 2026)

Ficha relacionada: [`papers/2026-bab-america-latina.md`](../../papers/2026-bab-america-latina.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 200 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 7,2x
- Custo de transação médio: 12,7% a.a.; aluguel médio: 3,8% a.a.
- Correlação diária com o mercado igual-ponderado: -0,60

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -7,0% | 23,4% | -0,20 | -0,98 | -92,4% | -30,4% | 40,0% |
| bruto, executa no fechamento seguinte | -7,3% | 23,3% | -0,21 | -1,06 | -92,7% | -30,2% | 40,0% |
| **líquido (base)** | -22,1% | 23,9% | -0,93 | -4,59 | -99,9% | -31,3% | 36,0% |
| líquido, custos e aluguel x2 | -34,7% | 25,5% | -1,55 | -7,66 | -100,0% | -32,5% | 12,0% |
| líquido, capital R$ 10 mi por ponta | -18,8% | 23,6% | -0,77 | -3,81 | -99,6% | -31,0% | 36,0% |
| líquido, capital R$ 200 mi por ponta | -25,3% | 24,3% | -1,08 | -5,36 | -99,9% | -31,8% | 28,0% |
| líquido, universo top 50 | -16,9% | 28,7% | -0,50 | -2,50 | -99,3% | -35,9% | 36,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -31,8% | -1,65 |
| período | 2008-2009 | -58,1% | -2,51 |
| período | 2010-2015 | -0,9% | -0,05 |
| período | 2016-2019 | -51,9% | -2,51 |
| período | 2020-2021 | -16,5% | -0,60 |
| período | 2022-2026 | -0,4% | -0,01 |
| regime | mercado em alta (mês) | -57,4% | -2,59 |
| regime | mercado em queda (mês) | 30,7% | 1,86 |
| regime | vol alta (acima da mediana) | -34,3% | -1,26 |
| regime | vol baixa | -8,2% | -0,44 |
| regime | juro alto (CDI acima da mediana) | -24,3% | -0,99 |
| regime | juro baixo | -18,3% | -0,80 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
