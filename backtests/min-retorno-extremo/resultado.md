# Backtest: MIN: compra o quartil com a pior queda diária no mês, vende o de menor queda (RBFin 2022)

Ficha relacionada: [`papers/2022-retornos-extremos-brasil.md`](../../papers/2022-retornos-extremos-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 29,8x
- Custo de transação médio: 25,0% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,0% a.a.
- Correlação diária com o mercado igual-ponderado: 0,50

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | -7,9% | 20,3% | -0,30 | -1,50 | -91,5% | -26,1% | 32,0% |
| bruto, executa no fechamento seguinte | -7,9% | 20,3% | -0,30 | -1,51 | -90,3% | -27,3% | 36,0% |
| **líquido (base)** | -27,5% | 22,2% | -1,34 | -6,63 | -100,0% | -35,1% | 12,0% |
| líquido, custos e aluguel x2 | -43,5% | 27,4% | -1,94 | -9,62 | -100,0% | -42,8% | 4,0% |
| líquido, sem doar a ponta comprada | -29,3% | 22,2% | -1,45 | -7,17 | -100,0% | -35,1% | 12,0% |
| líquido, capital R$ 10 mi por ponta | -22,3% | 21,2% | -1,08 | -5,34 | -99,8% | -33,0% | 12,0% |
| líquido, capital R$ 200 mi por ponta | -34,2% | 23,5% | -1,66 | -8,23 | -100,0% | -36,4% | 8,0% |
| líquido, universo top 50 | -20,2% | 23,5% | -0,84 | -4,16 | -99,7% | -35,1% | 24,0% |
| líquido, universo top 200 | -42,8% | 22,2% | -2,40 | -11,88 | -100,0% | -35,1% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -58,2% | -2,24 |
| período | 2008-2009 | -29,7% | -1,31 |
| período | 2010-2015 | -33,5% | -1,96 |
| período | 2016-2019 | 2,5% | 0,15 |
| período | 2020-2021 | -4,9% | -0,20 |
| período | 2022-2026 | -26,4% | -1,05 |
| regime | mercado em alta (mês) | -2,6% | -0,12 |
| regime | mercado em queda (mês) | -65,8% | -3,40 |
| regime | vol alta (acima da mediana) | -19,0% | -0,68 |
| regime | vol baixa | -38,0% | -2,38 |
| regime | juro alto (CDI acima da mediana) | -37,3% | -1,39 |
| regime | juro baixo | -19,7% | -1,09 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
