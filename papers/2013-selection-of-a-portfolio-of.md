---
titulo: "Selection of a Portfolio of Pairs Based on Cointegration: A Statistical Arbitrage Strategy"
autores: "João Frois Caldeira, Guilherme Valle Moura"
ano: 2013
link: https://periodicos.fgv.br/rbfin/article/view/4785
id: "url:rbfin-4785-caldeira-moura-2013"
tipo: valor-relativo
mercado_original: "Ações Brasil (50 maiores pesos do Ibovespa)"
aplicavel_brasil: sim
score: 56
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Pares cointegrados (Engle-Granger e Johansen) entre as 50 maiores ações do Ibovespa; formação de 1 ano, negociação por 4 meses, rolando. Escolhe os 20 pares com maior Sharpe in-sample. Entra quando o z-score do spread passa de ±2 desvios; sai na reversão (limiares de saída descritos de forma inconsistente: 0,75/-0,50), stop de 7% por operação, prazo máximo 50 dias. Pesos iguais por par, long-short.

## Como replicar no Brasil
Ações à vista + aluguel (BTB da B3) para a ponta vendida; universo líquido. Dados: COTAHIST (fechamentos ajustados), composição do Ibovespa por quadrimestre. Taxas de aluguel históricas por ação não estão no COTAHIST (B3 publica dados de empréstimo de ativos separadamente).

## Lucratividade
- Sharpe original (como reportado no paper): Sharpe anualizado 1,34 fora da amostra, líquido de custos (Tabela 2, jan/2006-out/2012); outra seção reporta Sharpe médio 1,241 (Tabela 3) — inconsistência interna.
- Retorno anualizado original: Retorno médio anual 16,39% (texto: 16,38% de excesso), volatilidade 12,42% (texto: 12,49%), lucro acumulado 189,29%, drawdown máximo 24,49%, correlação de Spearman com o mercado 0,076. Custo de breakeven 0,20% por operação (seção 4.4, retorno 15,87%).
- Período e out-of-sample: OOS jan/2006-out/2012 (janelas rolantes de formação 1 ano/negociação 4 meses).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,67
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -1,00. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -1,00

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | ações Brasil, Ibovespa |
| Replicabilidade | 5 | regras explícitas, dados públicos |
| Lucratividade esperada | 0 | Sharpe final -1,00 (negativo no backtest: nota 0). |
| Robustez | 1 | um único período 2006-2012, seleção dos 20 pares por Sharpe in-sample, sem atualização pós-2012; literatura global mostra decaimento de pairs trading Backtest B3: Sharpe líquido -1,00. |
| Custos e capacidade | 1 | custos modelados, mas breakeven de 0,20%/operação é apertado; aluguel em ações do Ibovespa disponível Custo + aluguel medidos na B3: 10,09% a.a. |

Score = 25×5/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×1/5 = **56**

## Riscos e pontos de atenção
Paper antigo (2013): pares por cointegração tendem a decair (ver descarte do caso PEP-KO arXiv 2609.35359 nesta rodada). Inconsistências internas em Sharpe, volatilidade e custos. Stop de 7% e limiares de saída precisam ser re-especificados. Mudanças de estrutura (fusões, privatizações, troca de classes ON/PN) quebram pares.

Fontes lidas:
- https://periodicos.fgv.br/rbfin/article/download/4785/7889/19805 (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/pares-cointegrados`](../backtests/pares-cointegrados/resultado.md): Sharpe bruto 0,22 (mesmo fechamento) / 0,03 (executando no dia seguinte); **líquido -1,00** (2002+), -0,97 (2010+), -1,24 (2022+); com capital de R$ 10 mi: -0,79.

**Replicação por período (backtest B3, Sharpe anualizado):**

| Período | Bruto, mesmo fechamento | Bruto, dia seguinte | Líquido |
|---|---|---|---|
| 2006-2012 (período do paper) | 1,02 | 0,85 | -0,37 |
| 2013-2019 | 0,34 | -0,02 | -0,91 |
| 2020-2026 | -0,42 | -0,56 | -1,27 |

No período do próprio paper o resultado bruto se aproxima do reportado (1,02 contra 1,34). Depois da publicação, o efeito some, e com os custos medidos na B3 a estratégia já era negativa no período original.
