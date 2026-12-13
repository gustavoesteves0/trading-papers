# Backtest: MIN: compra o quartil com a pior queda diária no mês, vende o de menor queda (RBFin 2022)

Ficha relacionada: [`papers/2022-retornos-extremos-brasil.md`](../../papers/2022-retornos-extremos-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 29,8x
- Custo de transação médio: 25,4% a.a.; aluguel médio: 2,4% a.a.
- Correlação diária com o mercado igual-ponderado: 0,50

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -7,9% | 20,3% | -0,30 | -1,50 | -91,5% | -26,1% | 32,0% |
| bruto, executa no fechamento seguinte | -7,9% | 20,3% | -0,30 | -1,51 | -90,3% | -27,3% | 36,0% |
| **líquido (base)** | -29,6% | 22,2% | -1,46 | -7,26 | -100,0% | -35,2% | 12,0% |
| líquido, custos e aluguel x2 | -46,7% | 27,5% | -2,14 | -10,61 | -100,0% | -43,0% | 4,0% |
| líquido, capital R$ 10 mi por ponta | -24,5% | 21,3% | -1,21 | -6,00 | -99,9% | -33,1% | 12,0% |
| líquido, capital R$ 200 mi por ponta | -36,0% | 23,5% | -1,78 | -8,81 | -100,0% | -36,5% | 8,0% |
| líquido, universo top 50 | -21,7% | 23,6% | -0,92 | -4,54 | -99,8% | -35,2% | 24,0% |
| líquido, universo top 200 | -45,7% | 22,3% | -2,63 | -13,02 | -100,0% | -35,2% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -61,5% | -2,36 |
| período | 2008-2009 | -32,6% | -1,44 |
| período | 2010-2015 | -36,2% | -2,12 |
| período | 2016-2019 | -0,1% | -0,01 |
| período | 2020-2021 | -7,5% | -0,30 |
| período | 2022-2026 | -29,2% | -1,16 |
| regime | mercado em alta (mês) | -5,5% | -0,25 |
| regime | mercado em queda (mês) | -68,4% | -3,54 |
| regime | vol alta (acima da mediana) | -21,7% | -0,78 |
| regime | vol baixa | -40,8% | -2,56 |
| regime | juro alto (CDI acima da mediana) | -40,2% | -1,50 |
| regime | juro baixo | -22,4% | -1,24 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
