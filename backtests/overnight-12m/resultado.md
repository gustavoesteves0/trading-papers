# Backtest: Ordenação por retorno overnight de 12 meses (Lou, Polk e Skouras 2019)

Ficha relacionada: [`papers/2019-tug-of-war-overnight.md`](../../papers/2019-tug-of-war-overnight.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 10,2x
- Custo de transação médio: 9,7% a.a.; aluguel médio: 2,3% a.a.
- Correlação diária com o mercado igual-ponderado: 0,22

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -1,2% | 18,5% | 0,03 | 0,13 | -70,5% | -32,8% | 44,0% |
| bruto, executa no fechamento seguinte | -1,2% | 18,6% | 0,03 | 0,14 | -68,8% | -34,4% | 44,0% |
| **líquido (base)** | -12,4% | 18,9% | -0,60 | -2,99 | -96,6% | -38,1% | 28,0% |
| líquido, custos e aluguel x2 | -22,5% | 20,2% | -1,16 | -5,73 | -99,8% | -41,9% | 24,0% |
| líquido, capital R$ 10 mi por ponta | -10,0% | 18,8% | -0,47 | -2,31 | -94,3% | -37,8% | 32,0% |
| líquido, capital R$ 200 mi por ponta | -15,6% | 19,2% | -0,79 | -3,90 | -98,5% | -38,8% | 24,0% |
| líquido, universo top 50 | -11,6% | 21,8% | -0,46 | -2,26 | -96,4% | -38,1% | 28,0% |
| líquido, universo top 200 | -24,7% | 17,5% | -1,53 | -7,56 | -99,9% | -38,1% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -27,3% | -1,16 |
| período | 2008-2009 | -17,4% | -0,89 |
| período | 2010-2015 | -16,9% | -1,20 |
| período | 2016-2019 | 23,4% | 1,52 |
| período | 2020-2021 | 5,4% | 0,29 |
| período | 2022-2026 | -17,8% | -0,89 |
| regime | mercado em alta (mês) | 6,0% | 0,32 |
| regime | mercado em queda (mês) | -34,8% | -1,68 |
| regime | vol alta (acima da mediana) | -9,7% | -0,40 |
| regime | vol baixa | -11,8% | -0,75 |
| regime | juro alto (CDI acima da mediana) | -20,1% | -0,89 |
| regime | juro baixo | -1,4% | -0,08 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
