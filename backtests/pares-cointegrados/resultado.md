# Backtest: Pares cointegrados (Caldeira e Moura 2013)

Ficha relacionada: [`papers/2013-selection-of-a-portfolio-of.md`](../../papers/2013-selection-of-a-portfolio-of.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 50 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 23,1x
- Custo de transação médio: 9,6% a.a.; aluguel médio: 0,5% a.a.
- Correlação diária com o mercado igual-ponderado: 0,08

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 1,8% | 10,2% | 0,22 | 1,11 | -40,9% | -7,9% | 52,0% |
| bruto, executa no fechamento seguinte | -0,2% | 10,2% | 0,03 | 0,14 | -48,7% | -8,2% | 40,0% |
| **líquido (base)** | -10,2% | 10,2% | -1,00 | -4,95 | -92,9% | -9,3% | 24,0% |
| líquido, custos e aluguel x2 | -19,1% | 10,5% | -1,98 | -9,81 | -99,5% | -11,7% | 4,0% |
| líquido, capital R$ 10 mi por ponta | -8,2% | 10,2% | -0,79 | -3,91 | -87,9% | -8,9% | 32,0% |
| líquido, capital R$ 200 mi por ponta | -13,6% | 10,3% | -1,37 | -6,80 | -97,3% | -10,3% | 16,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -17,0% | -1,83 |
| período | 2008-2009 | 3,9% | 0,26 |
| período | 2010-2015 | -9,0% | -0,97 |
| período | 2016-2019 | -2,2% | -0,27 |
| período | 2020-2021 | -18,3% | -1,37 |
| período | 2022-2026 | -12,4% | -1,24 |
| regime | mercado em alta (mês) | -7,6% | -0,69 |
| regime | mercado em queda (mês) | -13,4% | -1,42 |
| regime | vol alta (acima da mediana) | -5,7% | -0,47 |
| regime | vol baixa | -14,2% | -1,78 |
| regime | juro alto (CDI acima da mediana) | -9,4% | -0,88 |
| regime | juro baixo | -10,5% | -1,04 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
