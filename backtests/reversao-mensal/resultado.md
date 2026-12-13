# Backtest: Reversão de curto prazo mensal (quintis, 21 dias, ajustada ao mercado)

Ficha relacionada: [`papers/2026-reversao-curto-prazo-ajustada-industria.md`](../../papers/2026-reversao-curto-prazo-ajustada-industria.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 38,1x
- Custo de transação médio: 34,0% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,1% a.a.
- Correlação diária com o mercado igual-ponderado: 0,07

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -8,1% | 23,8% | -0,24 | -1,20 | -95,6% | -25,7% | 28,0% |
| bruto, executa no fechamento seguinte | -7,8% | 23,6% | -0,23 | -1,13 | -94,6% | -25,2% | 24,0% |
| **líquido (base)** | -34,1% | 26,9% | -1,41 | -7,01 | -100,0% | -29,9% | 4,0% |
| líquido, custos e aluguel x2 | -53,7% | 34,6% | -2,04 | -10,13 | -100,0% | -39,9% | 4,0% |
| líquido, sem doar a ponta comprada | -35,7% | 26,9% | -1,51 | -7,46 | -100,0% | -30,0% | 4,0% |
| líquido, capital R$ 10 mi por ponta | -26,9% | 25,5% | -1,10 | -5,47 | -100,0% | -29,0% | 8,0% |
| líquido, capital R$ 200 mi por ponta | -43,2% | 29,0% | -1,80 | -8,93 | -100,0% | -30,8% | 4,0% |
| líquido, universo top 50 | -28,8% | 28,7% | -1,04 | -5,15 | -100,0% | -29,9% | 12,0% |
| líquido, universo top 200 | -53,3% | 28,4% | -2,53 | -12,56 | -100,0% | -29,9% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -78,2% | -2,35 |
| período | 2008-2009 | -35,2% | -1,35 |
| período | 2010-2015 | -28,3% | -1,50 |
| período | 2016-2019 | -35,2% | -1,77 |
| período | 2020-2021 | -22,1% | -0,86 |
| período | 2022-2026 | -11,2% | -0,35 |
| regime | mercado em alta (mês) | -32,4% | -1,25 |
| regime | mercado em queda (mês) | -44,2% | -2,10 |
| regime | vol alta (acima da mediana) | -25,1% | -0,90 |
| regime | vol baixa | -49,3% | -2,63 |
| regime | juro alto (CDI acima da mediana) | -50,1% | -1,81 |
| regime | juro baixo | -24,4% | -1,28 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
