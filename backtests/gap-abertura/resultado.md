# Backtest: Volatilidade do gap de abertura (RBE 2026 / BCB WP 644)

Ficha relacionada: [`papers/2026-gap-abertura-brasil.md`](../../papers/2026-gap-abertura-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 2,5x
- Custo de transação médio: 2,4% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,6% a.a.
- Correlação diária com o mercado igual-ponderado: 0,36

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -2,6% | 17,7% | -0,06 | -0,29 | -73,8% | -17,6% | 36,0% |
| bruto, executa no fechamento seguinte | -3,0% | 17,7% | -0,08 | -0,40 | -73,7% | -18,1% | 32,0% |
| **líquido (base)** | -4,8% | 18,1% | -0,18 | -0,91 | -78,5% | -18,2% | 28,0% |
| líquido, custos e aluguel x2 | -6,8% | 19,0% | -0,27 | -1,36 | -84,0% | -20,4% | 28,0% |
| líquido, sem doar a ponta comprada | -7,8% | 18,1% | -0,36 | -1,77 | -88,0% | -18,4% | 28,0% |
| líquido, capital R$ 10 mi por ponta | -4,2% | 17,9% | -0,15 | -0,75 | -75,9% | -18,2% | 32,0% |
| líquido, capital R$ 200 mi por ponta | -5,7% | 18,3% | -0,23 | -1,12 | -81,6% | -18,2% | 28,0% |
| líquido, universo top 50 | -8,7% | 19,5% | -0,37 | -1,84 | -90,7% | -20,5% | 24,0% |
| líquido, universo top 200 | -4,0% | 15,6% | -0,18 | -0,91 | -67,8% | -13,0% | 32,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -1,8% | -0,09 |
| período | 2008-2009 | 8,4% | 0,45 |
| período | 2010-2015 | -19,8% | -1,43 |
| período | 2016-2019 | 22,0% | 1,18 |
| período | 2020-2021 | 7,1% | 0,49 |
| período | 2022-2026 | -14,5% | -0,74 |
| regime | mercado em alta (mês) | 17,0% | 0,98 |
| regime | mercado em queda (mês) | -32,6% | -2,20 |
| regime | vol alta (acima da mediana) | 5,1% | 0,26 |
| regime | vol baixa | -11,7% | -0,77 |
| regime | juro alto (CDI acima da mediana) | -5,2% | -0,27 |
| regime | juro baixo | -1,4% | -0,09 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
