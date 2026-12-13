# Backtest: MAX: vende quem teve a maior alta diária do mês (RBFin 2022)

Ficha relacionada: [`papers/2022-retornos-extremos-brasil.md`](../../papers/2022-retornos-extremos-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 30,1x
- Custo de transação médio: 25,1% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): 0,1% a.a.
- Correlação diária com o mercado igual-ponderado: -0,47

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -0,4% | 23,5% | 0,09 | 0,46 | -79,4% | -32,3% | 44,0% |
| bruto, executa no fechamento seguinte | -1,6% | 23,3% | 0,04 | 0,21 | -79,8% | -31,8% | 44,0% |
| **líquido (base)** | -23,0% | 25,3% | -0,91 | -4,51 | -99,9% | -32,5% | 24,0% |
| líquido, custos e aluguel x2 | -40,4% | 30,2% | -1,56 | -7,72 | -100,0% | -33,2% | 12,0% |
| líquido, sem doar a ponta comprada | -24,8% | 25,3% | -1,00 | -4,98 | -99,9% | -32,6% | 24,0% |
| líquido, capital R$ 10 mi por ponta | -17,2% | 24,4% | -0,66 | -3,26 | -99,3% | -32,3% | 28,0% |
| líquido, capital R$ 200 mi por ponta | -30,3% | 26,7% | -1,23 | -6,07 | -100,0% | -32,9% | 16,0% |
| líquido, universo top 50 | -21,2% | 25,3% | -0,82 | -4,05 | -99,8% | -31,6% | 24,0% |
| líquido, universo top 200 | -36,8% | 24,8% | -1,72 | -8,54 | -100,0% | -25,6% | 8,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -59,0% | -2,08 |
| período | 2008-2009 | -35,4% | -1,54 |
| período | 2010-2015 | 2,3% | 0,14 |
| período | 2016-2019 | -37,8% | -2,18 |
| período | 2020-2021 | -20,8% | -0,98 |
| período | 2022-2026 | 5,7% | 0,16 |
| regime | mercado em alta (mês) | -51,6% | -2,60 |
| regime | mercado em queda (mês) | 18,3% | 0,99 |
| regime | vol alta (acima da mediana) | -24,5% | -0,95 |
| regime | vol baixa | -21,4% | -1,27 |
| regime | juro alto (CDI acima da mediana) | -35,0% | -1,40 |
| regime | juro baixo | -10,8% | -0,64 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
