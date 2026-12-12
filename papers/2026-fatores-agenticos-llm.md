---
titulo: "Beyond Prompting: Autonomous Factor Investing via Agentic AI"
autores: "Allen Yikuan Huang, Zheqi Fan"
ano: 2026
link: https://arxiv.org/abs/2603.14288
id: "arXiv:2603.14288"
tipo: valor-relativo
mercado_original: US equities
aplicavel_brasil: parcial
score: 42
veredito: ignorar
data_analise: 2026-12-12
---

## Resumo da estratégia
Agente LLM gera 12 fatores de alfa a partir de preço, volume e estado de mercado, combinados por regressão linear (ou LightGBM). Long-short decil D10-D1 em ações dos EUA (preço >= US$ 5), rebalanceamento diário.

## Como replicar no Brasil
- Instrumentos na B3: Ações B3 com aluguel; rebalanceamento diário.
- Dados necessários e onde conseguir: Preço e volume diários (COTAHIST).
- O que **não** é replicável: Long-short diário por decil com giro de ~110%/dia não é viável na B3 (aluguel, spread, universo pequeno).

## Lucratividade
- Sharpe original (como reportado no paper): 2,75 bruto (composto linear long-short). D10-D1: 2,715 bruto / 2,211 líquido com 3 bps por lado.
- Retorno anualizado original: 54,81% a.a. bruto, vol 16,40%, drawdown máximo -13,41%.
- Período e out-of-sample: CRSP 2004-2024; OOS jan/2021 a dez/2024 com decisões travadas em dados até dez/2020.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 1,38
- Ajuste extra por custos Brasil (se houver) e motivo: -1,00. Ajuste subjetivo de -1,00: o paper já perde ~0,5 de Sharpe com 3 bps por lado; spread e aluguel na B3 são várias vezes maiores, e o giro é ~110% ao dia.
- Sharpe final usado no score: 0,38

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | Equities EUA. |
| Replicabilidade | 2 | Fatores gerados por LLM, só parcialmente descritos. |
| Lucratividade esperada | 2 | Sharpe final entre 0,3 e 0,5, muito dependente do ajuste de custo. |
| Robustez | 2 | OOS de 4 anos, mas alto risco de data mining e inconsistências internas (retorno líquido cumulativo difere entre seções). |
| Custos e capacidade | 1 | Giro diário enorme. |

Score = 25×3/5 + 25×2/5 + 20×2/5 + 15×2/5 + 15×1/5 = **42**

## Riscos e pontos de atenção
Sharpe alto típico de sinais diários de microestrutura que não sobrevivem a custos reais.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
