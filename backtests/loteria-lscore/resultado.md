# Backtest: Ações-loteria LSCORE (Barros 2026)

Ficha relacionada: [`papers/2026-lottery-stocks-brasil.md`](../../papers/2026-lottery-stocks-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 200 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 32,0x
- Custo de transação médio: 54,6% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): 2,7% a.a.
- Correlação diária com o mercado igual-ponderado: -0,18

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 5,1% | 22,8% | 0,34 | 1,67 | -69,7% | -19,8% | 56,0% |
| bruto, executa no fechamento seguinte | 4,8% | 23,3% | 0,32 | 1,60 | -71,7% | -20,4% | 56,0% |
| **líquido (base)** | -41,0% | 29,1% | -1,65 | -8,19 | -100,0% | -23,9% | 8,0% |
| líquido, custos e aluguel x2 | -68,0% | 42,0% | -2,47 | -12,26 | -100,0% | -35,1% | 0,0% |
| líquido, sem doar a ponta comprada | -42,8% | 29,2% | -1,76 | -8,70 | -100,0% | -24,1% | 8,0% |
| líquido, capital R$ 10 mi por ponta | -30,1% | 26,5% | -1,21 | -5,98 | -100,0% | -21,5% | 12,0% |
| líquido, capital R$ 200 mi por ponta | -51,3% | 32,4% | -2,04 | -10,12 | -100,0% | -26,2% | 0,0% |
| líquido, universo top 50 | -25,5% | 31,9% | -0,75 | -3,74 | -100,0% | -34,6% | 24,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -71,7% | -1,63 |
| período | 2008-2009 | -68,7% | -2,68 |
| período | 2010-2015 | -30,6% | -1,71 |
| período | 2016-2019 | -78,3% | -3,45 |
| período | 2020-2021 | -46,4% | -1,92 |
| período | 2022-2026 | -9,4% | -0,38 |
| regime | mercado em alta (mês) | -67,0% | -3,02 |
| regime | mercado em queda (mês) | -21,4% | -1,21 |
| regime | vol alta (acima da mediana) | -58,4% | -2,43 |
| regime | vol baixa | -38,1% | -2,12 |
| regime | juro alto (CDI acima da mediana) | -58,8% | -2,37 |
| regime | juro baixo | -37,7% | -2,25 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
