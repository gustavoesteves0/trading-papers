# Backtest: Ações-loteria LSCORE (Barros 2026)

Ficha relacionada: [`papers/2026-lottery-stocks-brasil.md`](../../papers/2026-lottery-stocks-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 200 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 32,0x
- Custo de transação médio: 55,1% a.a.; aluguel médio: 5,6% a.a.
- Correlação diária com o mercado igual-ponderado: -0,18

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 5,1% | 22,8% | 0,34 | 1,67 | -69,7% | -19,8% | 56,0% |
| bruto, executa no fechamento seguinte | 4,8% | 23,3% | 0,32 | 1,60 | -71,7% | -20,4% | 56,0% |
| **líquido (base)** | -43,0% | 29,2% | -1,77 | -8,76 | -100,0% | -24,2% | 8,0% |
| líquido, custos e aluguel x2 | -70,2% | 42,2% | -2,63 | -13,01 | -100,0% | -35,3% | 0,0% |
| líquido, capital R$ 10 mi por ponta | -32,5% | 26,6% | -1,33 | -6,61 | -100,0% | -21,9% | 12,0% |
| líquido, capital R$ 200 mi por ponta | -52,9% | 32,5% | -2,14 | -10,62 | -100,0% | -26,4% | 0,0% |
| líquido, universo top 50 | -26,7% | 31,9% | -0,81 | -4,00 | -100,0% | -34,7% | 24,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -74,2% | -1,69 |
| período | 2008-2009 | -72,5% | -2,82 |
| período | 2010-2015 | -34,3% | -1,91 |
| período | 2016-2019 | -81,9% | -3,60 |
| período | 2020-2021 | -50,5% | -2,09 |
| período | 2022-2026 | -13,2% | -0,53 |
| regime | mercado em alta (mês) | -70,2% | -3,17 |
| regime | mercado em queda (mês) | -24,7% | -1,41 |
| regime | vol alta (acima da mediana) | -61,8% | -2,58 |
| regime | vol baixa | -41,3% | -2,31 |
| regime | juro alto (CDI acima da mediana) | -61,7% | -2,49 |
| regime | juro baixo | -41,3% | -2,46 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
