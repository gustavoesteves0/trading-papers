# Backtest: Ordenação por retorno overnight de 12 meses (Lou, Polk e Skouras 2019)

Ficha relacionada: [`papers/2019-tug-of-war-overnight.md`](../../papers/2019-tug-of-war-overnight.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 10,2x
- Custo de transação médio: 9,5% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,2% a.a.
- Correlação diária com o mercado igual-ponderado: 0,22

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -1,2% | 18,5% | 0,03 | 0,13 | -70,5% | -32,8% | 44,0% |
| bruto, executa no fechamento seguinte | -1,2% | 18,6% | 0,03 | 0,14 | -68,8% | -34,4% | 44,0% |
| **líquido (base)** | -10,0% | 18,9% | -0,46 | -2,28 | -94,9% | -38,1% | 32,0% |
| líquido, custos e aluguel x2 | -18,1% | 20,2% | -0,89 | -4,40 | -99,3% | -41,7% | 28,0% |
| líquido, sem doar a ponta comprada | -12,3% | 18,9% | -0,60 | -2,95 | -96,5% | -38,1% | 28,0% |
| líquido, capital R$ 10 mi por ponta | -7,5% | 18,8% | -0,32 | -1,59 | -91,4% | -37,7% | 32,0% |
| líquido, capital R$ 200 mi por ponta | -13,3% | 19,2% | -0,65 | -3,20 | -97,3% | -38,8% | 28,0% |
| líquido, universo top 50 | -10,3% | 21,8% | -0,39 | -1,92 | -95,4% | -38,1% | 28,0% |
| líquido, universo top 200 | -20,6% | 17,5% | -1,23 | -6,09 | -99,7% | -38,1% | 4,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -24,7% | -1,05 |
| período | 2008-2009 | -13,8% | -0,71 |
| período | 2010-2015 | -13,9% | -0,98 |
| período | 2016-2019 | 25,7% | 1,68 |
| período | 2020-2021 | 7,9% | 0,43 |
| período | 2022-2026 | -15,4% | -0,77 |
| regime | mercado em alta (mês) | 8,7% | 0,47 |
| regime | mercado em queda (mês) | -32,3% | -1,55 |
| regime | vol alta (acima da mediana) | -6,9% | -0,29 |
| regime | vol baixa | -9,2% | -0,58 |
| regime | juro alto (CDI acima da mediana) | -17,5% | -0,77 |
| regime | juro baixo | 1,3% | 0,08 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
