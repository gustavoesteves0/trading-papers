# Backtest: MAX: vende quem teve a maior alta diária do mês (RBFin 2022)

Ficha relacionada: [`papers/2022-retornos-extremos-brasil.md`](../../papers/2022-retornos-extremos-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 30,1x
- Custo de transação médio: 25,6% a.a.; aluguel médio: 2,5% a.a.
- Correlação diária com o mercado igual-ponderado: -0,47

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -0,4% | 23,5% | 0,09 | 0,46 | -79,4% | -32,3% | 44,0% |
| bruto, executa no fechamento seguinte | -1,6% | 23,3% | 0,04 | 0,21 | -79,8% | -31,8% | 44,0% |
| **líquido (base)** | -25,2% | 25,4% | -1,02 | -5,05 | -99,9% | -32,7% | 24,0% |
| líquido, custos e aluguel x2 | -43,7% | 30,3% | -1,74 | -8,61 | -100,0% | -33,5% | 12,0% |
| líquido, capital R$ 10 mi por ponta | -19,6% | 24,4% | -0,77 | -3,83 | -99,6% | -32,4% | 24,0% |
| líquido, capital R$ 200 mi por ponta | -32,3% | 26,7% | -1,33 | -6,59 | -100,0% | -33,1% | 16,0% |
| líquido, universo top 50 | -22,7% | 25,4% | -0,89 | -4,40 | -99,8% | -31,7% | 24,0% |
| líquido, universo top 200 | -39,6% | 24,9% | -1,90 | -9,42 | -100,0% | -25,9% | 8,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -62,3% | -2,19 |
| período | 2008-2009 | -38,5% | -1,67 |
| período | 2010-2015 | -0,4% | -0,02 |
| período | 2016-2019 | -40,6% | -2,33 |
| período | 2020-2021 | -23,6% | -1,12 |
| período | 2022-2026 | 3,2% | 0,09 |
| regime | mercado em alta (mês) | -54,3% | -2,74 |
| regime | mercado em queda (mês) | 15,6% | 0,84 |
| regime | vol alta (acima da mediana) | -27,2% | -1,06 |
| regime | vol baixa | -24,1% | -1,44 |
| regime | juro alto (CDI acima da mediana) | -37,8% | -1,51 |
| regime | juro baixo | -13,5% | -0,80 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
