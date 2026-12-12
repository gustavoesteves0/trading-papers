---
titulo: "From Breakouts and Momentum to Short-Term Reversal: Sequential Strategy Development and Out-of-Sample Validation in U.S. Mid-Cap Equities"
autores: "Cenk Ufuk Yildiran"
ano: 2026
link: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7636019
id: "SSRN 7636019"
tipo: direcional
mercado_original: US mid caps (S&P 400)
aplicavel_brasil: parcial
score: 46
veredito: ignorar
data_analise: 2026-12-12
---

## Resumo da estratégia
Estratégia long-only "Reversal5": reversão relativa de curto prazo condicionada a tendência positiva de prazo mais longo, com ativação de trailing de 7,5%. Universo: constituintes atuais do S&P MidCap 400 projetados para trás (com viés de sobrevivência, admitido pelo autor). Duas estratégias anteriores (breakout e momentum) falharam.

## Como replicar no Brasil
- Instrumentos na B3: Ações à vista B3 (long-only).
- Dados necessários e onde conseguir: Preços diários (COTAHIST).
- O que **não** é replicável: Nada específico; o problema é a evidência fraca.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: CAGR 11,29%, 368 trades, profit factor 1,25. Na janela comparável (30/07/2025 a 10/09/2026): +6,24% contra +15,65% do MDY.
- Período e out-of-sample: Amostra completa não informada. O próprio autor diz que o rerun é "confirmação", não OOS limpo.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Não aplicável (sem Sharpe).
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | Equities EUA portável. |
| Replicabilidade | 3 | Regras parcialmente descritas. |
| Lucratividade esperada | 1 | Sem Sharpe; perdeu do benchmark. |
| Robustez | 1 | Viés de sobrevivência, OOS contaminado. |
| Custos e capacidade | 3 | Long-only, giro moderado. |

Score = 25×3/5 + 25×3/5 + 20×1/5 + 15×1/5 + 15×3/5 = **46**

## Riscos e pontos de atenção
O autor diz que não é evidência de alfa. Entra só para registro.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
