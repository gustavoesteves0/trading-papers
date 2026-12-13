# Backtest: Pares cointegrados (Caldeira e Moura 2013)

Ficha relacionada: [`papers/2013-selection-of-a-portfolio-of.md`](../../papers/2013-selection-of-a-portfolio-of.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 50 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 23,1x
- Custo de transação médio: 9,3% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,1% a.a.
- Correlação diária com o mercado igual-ponderado: 0,08

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 1,8% | 10,2% | 0,22 | 1,11 | -40,9% | -7,9% | 52,0% |
| bruto, executa no fechamento seguinte | -0,2% | 10,2% | 0,03 | 0,14 | -48,7% | -8,2% | 40,0% |
| **líquido (base)** | -9,3% | 10,2% | -0,91 | -4,50 | -91,1% | -9,2% | 32,0% |
| líquido, custos e aluguel x2 | -17,6% | 10,4% | -1,80 | -8,93 | -99,1% | -11,4% | 4,0% |
| líquido, sem doar a ponta comprada | -9,9% | 10,2% | -0,97 | -4,78 | -92,3% | -9,2% | 24,0% |
| líquido, capital R$ 10 mi por ponta | -7,3% | 10,2% | -0,70 | -3,45 | -84,8% | -8,8% | 32,0% |
| líquido, capital R$ 200 mi por ponta | -12,8% | 10,3% | -1,28 | -6,35 | -96,6% | -10,2% | 16,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -16,0% | -1,73 |
| período | 2008-2009 | 5,0% | 0,33 |
| período | 2010-2015 | -8,0% | -0,87 |
| período | 2016-2019 | -1,3% | -0,16 |
| período | 2020-2021 | -17,5% | -1,31 |
| período | 2022-2026 | -11,4% | -1,14 |
| regime | mercado em alta (mês) | -6,7% | -0,61 |
| regime | mercado em queda (mês) | -12,4% | -1,32 |
| regime | vol alta (acima da mediana) | -4,8% | -0,39 |
| regime | vol baixa | -13,3% | -1,67 |
| regime | juro alto (CDI acima da mediana) | -8,4% | -0,79 |
| regime | juro baixo | -9,6% | -0,96 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
