# Backtest: Reversão de curto prazo semanal (quintis, 5 dias)

Ficha relacionada: [`papers/2026-reversao-curto-prazo-ajustada-industria.md`](../../papers/2026-reversao-curto-prazo-ajustada-industria.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 163,7x
- Custo de transação médio: 143,0% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,0% a.a.
- Correlação diária com o mercado igual-ponderado: 0,16

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 16,8% | 22,6% | 0,80 | 3,96 | -61,8% | -20,8% | 72,0% |
| bruto, executa no fechamento seguinte | 10,7% | 21,6% | 0,58 | 2,87 | -68,9% | -27,1% | 56,0% |
| **líquido (base)** | -71,7% | 31,7% | -3,81 | -18,86 | -100,0% | -41,4% | 0,0% |
| líquido, custos e aluguel x2 | -93,2% | 50,5% | -5,03 | -24,90 | -100,0% | -65,5% | 0,0% |
| líquido, sem doar a ponta comprada | -72,3% | 31,7% | -3,88 | -19,23 | -100,0% | -41,4% | 0,0% |
| líquido, capital R$ 10 mi por ponta | -56,8% | 27,4% | -2,93 | -14,50 | -100,0% | -35,0% | 4,0% |
| líquido, capital R$ 200 mi por ponta | -84,6% | 37,5% | -4,78 | -23,68 | -100,0% | -47,0% | 0,0% |
| líquido, universo top 50 | -64,6% | 32,6% | -3,01 | -14,90 | -100,0% | -41,4% | 0,0% |
| líquido, universo top 200 | -92,8% | 41,1% | -6,14 | -30,42 | -100,0% | -42,7% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -249,6% | -5,34 |
| período | 2008-2009 | -121,7% | -3,67 |
| período | 2010-2015 | -79,4% | -3,88 |
| período | 2016-2019 | -80,3% | -4,12 |
| período | 2020-2021 | -64,4% | -2,05 |
| período | 2022-2026 | -69,0% | -2,71 |
| regime | mercado em alta (mês) | -114,0% | -3,85 |
| regime | mercado em queda (mês) | -109,6% | -3,57 |
| regime | vol alta (acima da mediana) | -106,1% | -3,60 |
| regime | vol baixa | -118,3% | -3,87 |
| regime | juro alto (CDI acima da mediana) | -159,0% | -4,70 |
| regime | juro baixo | -65,5% | -3,77 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
