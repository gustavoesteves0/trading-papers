# Backtest: Momentum 12-1 clássico (quintis)

Ficha relacionada: [`papers/2026-momentum-vol-gerenciado.md`](../../papers/2026-momentum-vol-gerenciado.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 14,0x
- Custo de transação médio: 12,9% a.a.; aluguel médio: 2,5% a.a.
- Correlação diária com o mercado igual-ponderado: -0,28

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 12,2% | 25,8% | 0,57 | 2,83 | -73,9% | -42,3% | 80,0% |
| bruto, executa no fechamento seguinte | 10,3% | 25,8% | 0,51 | 2,52 | -77,0% | -41,2% | 80,0% |
| **líquido (base)** | -5,9% | 26,5% | -0,10 | -0,50 | -94,4% | -42,2% | 52,0% |
| líquido, custos e aluguel x2 | -20,1% | 28,3% | -0,65 | -3,22 | -99,7% | -43,1% | 40,0% |
| líquido, capital R$ 10 mi por ponta | -2,2% | 26,2% | 0,04 | 0,21 | -89,5% | -41,9% | 56,0% |
| líquido, capital R$ 200 mi por ponta | -10,6% | 26,9% | -0,28 | -1,40 | -97,2% | -42,6% | 48,0% |
| líquido, universo top 50 | -6,6% | 29,9% | -0,08 | -0,40 | -90,4% | -41,5% | 60,0% |
| líquido, universo top 200 | -13,8% | 23,0% | -0,53 | -2,63 | -98,2% | -42,1% | 40,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -16,2% | -0,63 |
| período | 2008-2009 | -80,5% | -2,80 |
| período | 2010-2015 | 24,5% | 1,21 |
| período | 2016-2019 | -8,4% | -0,38 |
| período | 2020-2021 | 14,3% | 0,51 |
| período | 2022-2026 | 10,0% | 0,29 |
| regime | mercado em alta (mês) | -22,6% | -0,81 |
| regime | mercado em queda (mês) | 26,9% | 1,33 |
| regime | vol alta (acima da mediana) | -16,9% | -0,55 |
| regime | vol baixa | 12,3% | 0,64 |
| regime | juro alto (CDI acima da mediana) | -12,2% | -0,46 |
| regime | juro baixo | 7,6% | 0,31 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
