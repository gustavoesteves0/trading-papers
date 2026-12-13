# Backtest: Momentum com escala de vol e chave de bear market (SSRN 7763939)

Ficha relacionada: [`papers/2026-momentum-vol-gerenciado.md`](../../papers/2026-momentum-vol-gerenciado.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 7,2x
- Custo de transação médio: 5,2% a.a.; aluguel médio: 1,2% a.a.
- Correlação diária com o mercado igual-ponderado: -0,15

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 11,1% | 12,6% | 0,90 | 4,45 | -23,0% | -11,3% | 76,0% |
| bruto, executa no fechamento seguinte | 10,8% | 12,5% | 0,88 | 4,35 | -24,1% | -12,9% | 80,0% |
| **líquido (base)** | 3,7% | 12,7% | 0,34 | 1,71 | -30,7% | -13,3% | 52,0% |
| líquido, custos e aluguel x2 | -3,0% | 13,3% | -0,17 | -0,83 | -72,6% | -13,7% | 24,0% |
| líquido, capital R$ 10 mi por ponta | 5,2% | 12,6% | 0,47 | 2,31 | -26,2% | -13,2% | 52,0% |
| líquido, capital R$ 200 mi por ponta | 1,4% | 12,9% | 0,17 | 0,84 | -46,0% | -13,4% | 44,0% |
| líquido, universo top 50 | 3,2% | 11,4% | 0,33 | 1,64 | -26,7% | -9,4% | 52,0% |
| líquido, universo top 200 | -0,9% | 13,0% | -0,01 | -0,05 | -43,6% | -19,0% | 40,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -1,6% | -0,15 |
| período | 2008-2009 | -6,1% | -0,56 |
| período | 2010-2015 | 10,6% | 0,98 |
| período | 2016-2019 | 4,2% | 0,36 |
| período | 2020-2021 | 2,7% | 0,22 |
| período | 2022-2026 | 9,2% | 0,52 |
| regime | mercado em alta (mês) | 0,9% | 0,09 |
| regime | mercado em queda (mês) | 8,7% | 0,80 |
| regime | vol alta (acima da mediana) | 0,6% | 0,06 |
| regime | vol baixa | 7,7% | 0,67 |
| regime | juro alto (CDI acima da mediana) | 0,7% | 0,07 |
| regime | juro baixo | 7,5% | 0,66 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
