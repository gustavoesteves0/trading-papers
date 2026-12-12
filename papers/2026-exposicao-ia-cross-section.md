---
titulo: "The Cross-Section of Stock Returns and AI Exposure"
autores: "Nicola Borri, Yukun Liu, Aleh Tsyvinski"
ano: 2026
link: https://arxiv.org/abs/2606.30583
id: "arXiv:2606.30583"
tipo: valor-relativo
mercado_original: US equities
aplicavel_brasil: não
score: 38
veredito: ignorar
data_analise: 2026-12-12
---

## Resumo da estratégia
Fator de IA = 1º componente principal do crescimento semanal de tokens, gastos e usuários no OpenRouter. Beta de IA por ação em janela de 13 semanas; long quintil de maior beta, short o de menor, rebalanceamento semanal.

## Como replicar no Brasil
- Instrumentos na B3: Ações B3.
- Dados necessários e onde conseguir: OpenRouter (público) + preços.
- O que **não** é replicável: Poucas ações da B3 com exposição relevante a IA; o efeito é um tema de 2024-2026 nos EUA.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: Spread H-L de 0,604%/semana (t = 2,85); alfa FF5 0,545%/semana (t = 2,53).
- Período e out-of-sample: mar/2024 a mar/2026 (cerca de 2 anos). Sem OOS.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Não aplicável (sem Sharpe).
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | Equities EUA. |
| Replicabilidade | 2 | Dados públicos, mas tema pouco presente na B3. |
| Lucratividade esperada | 1 | Sem Sharpe. |
| Robustez | 1 | Dois anos de amostra. |
| Custos e capacidade | 2 | Rebalanceamento semanal. |

Score = 25×3/5 + 25×2/5 + 20×1/5 + 15×1/5 + 15×2/5 = **38**

## Riscos e pontos de atenção
Amostra curtíssima, efeito temático.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
