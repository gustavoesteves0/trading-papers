# Backtest: Momentum com escala de vol e chave de bear market (SSRN 7763939)

Ficha relacionada: [`papers/2026-momentum-vol-gerenciado.md`](../../papers/2026-momentum-vol-gerenciado.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 7,2x
- Custo de transação médio: 5,1% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): 0,1% a.a.
- Correlação diária com o mercado igual-ponderado: -0,15

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 11,1% | 12,6% | 0,90 | 4,45 | -23,0% | -11,3% | 76,0% |
| bruto, executa no fechamento seguinte | 10,8% | 12,5% | 0,88 | 4,35 | -24,1% | -12,9% | 80,0% |
| **líquido (base)** | 5,0% | 12,7% | 0,44 | 2,19 | -26,0% | -13,2% | 52,0% |
| líquido, custos e aluguel x2 | -0,6% | 13,3% | 0,02 | 0,09 | -65,1% | -13,4% | 44,0% |
| líquido, sem doar a ponta comprada | 3,8% | 12,7% | 0,35 | 1,75 | -30,1% | -13,3% | 52,0% |
| líquido, capital R$ 10 mi por ponta | 6,5% | 12,6% | 0,56 | 2,79 | -25,5% | -13,1% | 64,0% |
| líquido, capital R$ 200 mi por ponta | 2,7% | 12,9% | 0,27 | 1,32 | -39,9% | -13,3% | 44,0% |
| líquido, universo top 50 | 3,8% | 11,4% | 0,38 | 1,89 | -25,8% | -9,3% | 56,0% |
| líquido, universo top 200 | 1,6% | 12,9% | 0,19 | 0,93 | -30,3% | -18,7% | 44,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -0,0% | -0,00 |
| período | 2008-2009 | -5,2% | -0,47 |
| período | 2010-2015 | 12,0% | 1,10 |
| período | 2016-2019 | 5,5% | 0,48 |
| período | 2020-2021 | 3,7% | 0,30 |
| período | 2022-2026 | 10,0% | 0,57 |
| regime | mercado em alta (mês) | 2,1% | 0,20 |
| regime | mercado em queda (mês) | 10,0% | 0,91 |
| regime | vol alta (acima da mediana) | 1,5% | 0,15 |
| regime | vol baixa | 9,1% | 0,79 |
| regime | juro alto (CDI acima da mediana) | 1,7% | 0,17 |
| regime | juro baixo | 8,9% | 0,78 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
