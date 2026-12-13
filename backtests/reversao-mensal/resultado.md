# Backtest: Reversão de curto prazo mensal (quintis, 21 dias, ajustada ao mercado)

Ficha relacionada: [`papers/2026-reversao-curto-prazo-ajustada-industria.md`](../../papers/2026-reversao-curto-prazo-ajustada-industria.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 38,1x
- Custo de transação médio: 34,5% a.a.; aluguel médio: 2,4% a.a.
- Correlação diária com o mercado igual-ponderado: 0,07

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -8,1% | 23,8% | -0,24 | -1,20 | -95,6% | -25,7% | 28,0% |
| bruto, executa no fechamento seguinte | -7,8% | 23,6% | -0,23 | -1,13 | -94,6% | -25,2% | 24,0% |
| **líquido (base)** | -36,0% | 26,9% | -1,52 | -7,55 | -100,0% | -30,0% | 4,0% |
| líquido, custos e aluguel x2 | -56,5% | 34,7% | -2,21 | -10,94 | -100,0% | -40,2% | 4,0% |
| líquido, capital R$ 10 mi por ponta | -29,1% | 25,5% | -1,22 | -6,05 | -100,0% | -29,1% | 4,0% |
| líquido, capital R$ 200 mi por ponta | -44,9% | 29,1% | -1,90 | -9,42 | -100,0% | -30,9% | 4,0% |
| líquido, universo top 50 | -30,2% | 28,7% | -1,11 | -5,48 | -100,0% | -30,0% | 12,0% |
| líquido, universo top 200 | -55,7% | 28,5% | -2,70 | -13,40 | -100,0% | -30,0% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -81,5% | -2,44 |
| período | 2008-2009 | -38,4% | -1,47 |
| período | 2010-2015 | -31,2% | -1,65 |
| período | 2016-2019 | -38,1% | -1,91 |
| período | 2020-2021 | -24,9% | -0,97 |
| período | 2022-2026 | -14,0% | -0,45 |
| regime | mercado em alta (mês) | -35,3% | -1,37 |
| regime | mercado em queda (mês) | -47,0% | -2,24 |
| regime | vol alta (acima da mediana) | -28,0% | -1,00 |
| regime | vol baixa | -52,2% | -2,79 |
| regime | juro alto (CDI acima da mediana) | -53,0% | -1,91 |
| regime | juro baixo | -27,2% | -1,43 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
