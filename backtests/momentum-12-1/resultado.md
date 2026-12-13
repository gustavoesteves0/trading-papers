# Backtest: Momentum 12-1 clássico (quintis)

Ficha relacionada: [`papers/2026-momentum-vol-gerenciado.md`](../../papers/2026-momentum-vol-gerenciado.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 14,0x
- Custo de transação médio: 12,7% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): 0,4% a.a.
- Correlação diária com o mercado igual-ponderado: -0,28

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 12,2% | 25,8% | 0,57 | 2,83 | -73,9% | -42,3% | 80,0% |
| bruto, executa no fechamento seguinte | 10,3% | 25,8% | 0,51 | 2,52 | -77,0% | -41,2% | 80,0% |
| **líquido (base)** | -3,6% | 26,5% | -0,01 | -0,04 | -93,0% | -42,0% | 56,0% |
| líquido, custos e aluguel x2 | -16,0% | 28,3% | -0,48 | -2,36 | -99,3% | -42,8% | 48,0% |
| líquido, sem doar a ponta comprada | -5,7% | 26,5% | -0,09 | -0,46 | -94,2% | -42,2% | 52,0% |
| líquido, capital R$ 10 mi por ponta | 0,2% | 26,2% | 0,14 | 0,67 | -87,1% | -41,7% | 56,0% |
| líquido, capital R$ 200 mi por ponta | -8,4% | 26,9% | -0,19 | -0,95 | -96,5% | -42,4% | 48,0% |
| líquido, universo top 50 | -5,2% | 29,9% | -0,03 | -0,15 | -87,7% | -41,4% | 60,0% |
| líquido, universo top 200 | -10,2% | 23,0% | -0,35 | -1,74 | -95,8% | -41,9% | 48,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -13,5% | -0,52 |
| período | 2008-2009 | -78,0% | -2,71 |
| período | 2010-2015 | 27,0% | 1,34 |
| período | 2016-2019 | -6,1% | -0,28 |
| período | 2020-2021 | 16,5% | 0,58 |
| período | 2022-2026 | 12,4% | 0,36 |
| regime | mercado em alta (mês) | -20,2% | -0,72 |
| regime | mercado em queda (mês) | 29,3% | 1,45 |
| regime | vol alta (acima da mediana) | -14,6% | -0,48 |
| regime | vol baixa | 14,8% | 0,77 |
| regime | juro alto (CDI acima da mediana) | -9,8% | -0,37 |
| regime | juro baixo | 10,0% | 0,40 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
