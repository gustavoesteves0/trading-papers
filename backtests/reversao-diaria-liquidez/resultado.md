# Backtest: Reversão diária / provisão de liquidez (Larisch 2021; Nagel 2012)

Ficha relacionada: [`papers/2021-evaporating-liquidity-brasil.md`](../../papers/2021-evaporating-liquidity-brasil.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top 100 ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até 2026-12-11 (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): 145,0x
- Custo de transação médio: 95,6% a.a.; aluguel líquido (pago na ponta vendida menos recebido na comprada): -0,0% a.a.
- Correlação diária com o mercado igual-ponderado: 0,13

## Resultado

| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |
|---|---|---|---|---|---|---|---|
| bruto, mesmo fechamento (como no paper) | 6,0% | 11,0% | 0,59 | 2,91 | -36,6% | -7,3% | 72,0% |
| bruto, executa no fechamento seguinte | 11,7% | 10,6% | 1,10 | 5,46 | -34,1% | -7,1% | 76,0% |
| **líquido (base)** | -53,7% | 12,1% | -6,31 | -31,28 | -100,0% | -42,0% | 0,0% |
| líquido, custos e aluguel x2 | -81,0% | 16,0% | -10,28 | -50,94 | -100,0% | -69,5% | 0,0% |
| líquido, sem doar a ponta comprada | -54,2% | 12,1% | -6,40 | -31,72 | -100,0% | -42,1% | 0,0% |
| líquido, capital R$ 10 mi por ponta | -43,2% | 11,4% | -4,92 | -24,36 | -100,0% | -33,2% | 0,0% |
| líquido, capital R$ 200 mi por ponta | -65,7% | 12,7% | -8,32 | -41,23 | -100,0% | -46,2% | 0,0% |
| líquido, universo top 50 | -44,0% | 13,2% | -4,32 | -21,40 | -100,0% | -42,0% | 0,0% |
| líquido, universo top 200 | -83,3% | 12,4% | -14,30 | -70,83 | -100,0% | -42,0% | 0,0% |

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

| Tipo | Cenário | Retorno a.a. | Sharpe |
|---|---|---|---|
| período | 2001-2007 | -179,5% | -12,44 |
| período | 2008-2009 | -67,0% | -5,79 |
| período | 2010-2015 | -46,3% | -5,08 |
| período | 2016-2019 | -40,4% | -4,83 |
| período | 2020-2021 | -27,5% | -2,21 |
| período | 2022-2026 | -39,4% | -3,34 |
| regime | mercado em alta (mês) | -70,2% | -3,41 |
| regime | mercado em queda (mês) | -71,3% | -3,29 |
| regime | vol alta (acima da mediana) | -65,4% | -3,19 |
| regime | vol baixa | -75,9% | -3,54 |
| regime | juro alto (CDI acima da mediana) | -106,5% | -4,32 |
| regime | juro baixo | -34,8% | -4,41 |

Retorno acumulado em %:

![gráfico](grafico.png)

Log do retorno acumulado:

![gráfico em log](grafico_log.png)
