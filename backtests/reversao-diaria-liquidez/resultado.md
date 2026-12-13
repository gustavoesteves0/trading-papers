# Backtest: Reversão diária / provisão de liquidez (Larisch 2021; Nagel 2012)

Ficha relacionada: [`papers/2021-evaporating-liquidity-brasil.md`](../../papers/2021-evaporating-liquidity-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 145,0x
- Custo de transação médio: 97,7% a.a.; aluguel médio: 1,1% a.a.
- Correlação diária com o mercado igual-ponderado: 0,13

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 6,0% | 11,0% | 0,59 | 2,91 | -36,6% | -7,3% | 72,0% |
| bruto, executa no fechamento seguinte | 11,7% | 10,6% | 1,10 | 5,46 | -34,1% | -7,1% | 76,0% |
| **líquido (base)** | -55,2% | 12,1% | -6,57 | -32,56 | -100,0% | -42,2% | 0,0% |
| líquido, custos e aluguel x2 | -82,1% | 16,0% | -10,67 | -52,87 | -100,0% | -69,7% | 0,0% |
| líquido, capital R$ 10 mi por ponta | -45,0% | 11,4% | -5,19 | -25,73 | -100,0% | -33,4% | 0,0% |
| líquido, capital R$ 200 mi por ponta | -66,8% | 12,7% | -8,57 | -42,44 | -100,0% | -46,3% | 0,0% |
| líquido, universo top 50 | -45,5% | 13,2% | -4,52 | -22,40 | -100,0% | -42,2% | 0,0% |
| líquido, universo top 200 | -84,0% | 12,4% | -14,62 | -72,46 | -100,0% | -42,2% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -182,8% | -12,67 |
| período | 2008-2009 | -70,2% | -6,06 |
| período | 2010-2015 | -49,4% | -5,42 |
| período | 2016-2019 | -43,5% | -5,20 |
| período | 2020-2021 | -30,5% | -2,46 |
| período | 2022-2026 | -42,5% | -3,61 |
| regime | mercado em alta (mês) | -73,2% | -3,56 |
| regime | mercado em queda (mês) | -74,2% | -3,42 |
| regime | vol alta (acima da mediana) | -68,3% | -3,33 |
| regime | vol baixa | -78,8% | -3,68 |
| regime | juro alto (CDI acima da mediana) | -109,4% | -4,44 |
| regime | juro baixo | -37,8% | -4,79 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
