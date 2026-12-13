# Backtest: Betting against beta (Balbuena e Roquete 2026)

Ficha relacionada: [`papers/2026-bab-america-latina.md`](../../papers/2026-bab-america-latina.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 200 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 7,2x
- Custo de transação médio: 12,6% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,3% a.a.
- Correlação diária com o mercado igual-ponderado: -0,60

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -7,0% | 23,4% | -0,20 | -0,98 | -92,4% | -30,4% | 40,0% |
| bruto, executa no fechamento seguinte | -7,3% | 23,3% | -0,21 | -1,06 | -92,7% | -30,2% | 40,0% |
| **líquido (base)** | -18,6% | 23,9% | -0,74 | -3,69 | -99,6% | -31,1% | 36,0% |
| líquido, custos e aluguel x2 | -28,7% | 25,4% | -1,21 | -5,97 | -100,0% | -32,1% | 24,0% |
| líquido, sem doar a ponta comprada | -22,0% | 23,9% | -0,92 | -4,57 | -99,9% | -31,3% | 36,0% |
| líquido, capital R$ 10 mi por ponta | -15,2% | 23,6% | -0,58 | -2,90 | -98,9% | -30,8% | 40,0% |
| líquido, capital R$ 200 mi por ponta | -22,0% | 24,3% | -0,90 | -4,47 | -99,9% | -31,5% | 36,0% |
| líquido, universo top 50 | -15,6% | 28,7% | -0,45 | -2,25 | -99,1% | -35,8% | 36,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -28,7% | -1,49 |
| período | 2008-2009 | -53,8% | -2,33 |
| período | 2010-2015 | 4,4% | 0,28 |
| período | 2016-2019 | -46,6% | -2,25 |
| período | 2020-2021 | -12,1% | -0,44 |
| período | 2022-2026 | 3,7% | 0,10 |
| regime | mercado em alta (mês) | -53,3% | -2,40 |
| regime | mercado em queda (mês) | 35,1% | 2,11 |
| regime | vol alta (acima da mediana) | -30,2% | -1,11 |
| regime | vol baixa | -3,9% | -0,21 |
| regime | juro alto (CDI acima da mediana) | -20,6% | -0,84 |
| regime | juro baixo | -13,5% | -0,59 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
