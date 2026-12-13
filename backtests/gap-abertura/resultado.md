# Backtest: Volatilidade do gap de abertura (RBE 2026 / BCB WP 644)

Ficha relacionada: [`papers/2026-gap-abertura-brasil.md`](../../papers/2026-gap-abertura-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 2,5x
- Custo de transação médio: 2,4% a.a.; aluguel médio: 2,5% a.a.
- Correlação diária com o mercado igual-ponderado: 0,36

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -2,6% | 17,7% | -0,06 | -0,29 | -73,8% | -17,6% | 36,0% |
| bruto, executa no fechamento seguinte | -3,0% | 17,7% | -0,08 | -0,40 | -73,7% | -18,1% | 32,0% |
| **líquido (base)** | -7,8% | 18,1% | -0,36 | -1,78 | -88,1% | -18,4% | 28,0% |
| líquido, custos e aluguel x2 | -12,6% | 19,0% | -0,61 | -3,02 | -96,5% | -21,1% | 24,0% |
| líquido, capital R$ 10 mi por ponta | -7,2% | 17,9% | -0,33 | -1,63 | -86,4% | -18,4% | 28,0% |
| líquido, capital R$ 200 mi por ponta | -8,6% | 18,3% | -0,40 | -1,98 | -90,3% | -18,4% | 28,0% |
| líquido, universo top 50 | -10,7% | 19,5% | -0,48 | -2,39 | -94,5% | -20,6% | 24,0% |
| líquido, universo top 200 | -9,7% | 15,6% | -0,57 | -2,84 | -92,7% | -13,5% | 20,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -6,6% | -0,32 |
| período | 2008-2009 | 6,0% | 0,32 |
| período | 2010-2015 | -22,8% | -1,65 |
| período | 2016-2019 | 19,7% | 1,05 |
| período | 2020-2021 | 5,3% | 0,36 |
| período | 2022-2026 | -17,4% | -0,88 |
| regime | mercado em alta (mês) | 13,8% | 0,79 |
| regime | mercado em queda (mês) | -35,5% | -2,41 |
| regime | vol alta (acima da mediana) | 2,2% | 0,11 |
| regime | vol baixa | -15,0% | -0,98 |
| regime | juro alto (CDI acima da mediana) | -8,6% | -0,45 |
| regime | juro baixo | -4,2% | -0,26 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
