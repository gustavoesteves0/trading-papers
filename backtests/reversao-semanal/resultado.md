# Backtest: Reversão de curto prazo semanal (quintis, 5 dias)

Ficha relacionada: [`papers/2026-reversao-curto-prazo-ajustada-industria.md`](../../papers/2026-reversao-curto-prazo-ajustada-industria.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 163,7x
- Custo de transação médio: 145,4% a.a.; aluguel médio: 2,3% a.a.
- Correlação diária com o mercado igual-ponderado: 0,16

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 16,8% | 22,6% | 0,80 | 3,96 | -61,8% | -20,8% | 72,0% |
| bruto, executa no fechamento seguinte | 10,7% | 21,6% | 0,58 | 2,87 | -68,9% | -27,1% | 56,0% |
| **líquido (base)** | -73,0% | 31,8% | -3,94 | -19,50 | -100,0% | -41,6% | 0,0% |
| líquido, custos e aluguel x2 | -93,8% | 50,9% | -5,17 | -25,63 | -100,0% | -65,9% | 0,0% |
| líquido, capital R$ 10 mi por ponta | -58,8% | 27,5% | -3,08 | -15,28 | -100,0% | -35,2% | 0,0% |
| líquido, capital R$ 200 mi por ponta | -85,4% | 37,7% | -4,88 | -24,18 | -100,0% | -47,2% | 0,0% |
| líquido, universo top 50 | -65,9% | 32,8% | -3,11 | -15,40 | -100,0% | -41,6% | 0,0% |
| líquido, universo top 200 | -93,2% | 41,4% | -6,27 | -31,05 | -100,0% | -43,1% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -254,7% | -5,42 |
| período | 2008-2009 | -126,5% | -3,79 |
| período | 2010-2015 | -84,1% | -4,08 |
| período | 2016-2019 | -84,9% | -4,32 |
| período | 2020-2021 | -68,8% | -2,19 |
| período | 2022-2026 | -73,6% | -2,88 |
| regime | mercado em alta (mês) | -118,3% | -4,00 |
| regime | mercado em queda (mês) | -113,8% | -3,71 |
| regime | vol alta (acima da mediana) | -110,3% | -3,75 |
| regime | vol baixa | -122,6% | -4,02 |
| regime | juro alto (CDI acima da mediana) | -163,1% | -4,84 |
| regime | juro baixo | -69,8% | -4,03 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
