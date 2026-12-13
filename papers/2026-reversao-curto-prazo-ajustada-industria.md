---
titulo: "Short-Term Reversal Persists Globally - If Properly Measured"
autores: "Jan Stosik, Adam Zaremba"
ano: 2026
link: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6630998
id: "SSRN 6630998"
tipo: valor-relativo
mercado_original: Ações de 64 países
aplicavel_brasil: parcial
score: 41
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Reversão de curto prazo medida com retorno ajustado pela indústria (retorno da ação no mês menos o da sua indústria). A medida convencional quase não rende; a ajustada rende 0,53%/mês. Dados de 64 países (Brasil não confirmado no resumo). Publicado também em revista Elsevier (Economics Letters, pelo ID S0165176526003095).

## Como replicar no Brasil
- Instrumentos na B3: Ações à vista B3; short via aluguel.
- Dados necessários e onde conseguir: Preços e classificação setorial (COTAHIST + setor B3/Economatica).
- O que **não** é replicável: Indústrias com poucos papéis na B3 deixam o ajuste ruidoso.

## Lucratividade
- Sharpe original (como reportado no paper): 0,74 (estratégia ajustada por indústria; frequência não informada no resumo)
- Retorno anualizado original: 0,53%/mês
- Período e out-of-sample: não reportado no resumo; teste em 64 países.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,37
- Ajuste extra por custos Brasil (se houver) e motivo: -0,20. Ajuste subjetivo de -0,20: reversão mensal tem giro muito alto e o paper (no resumo) não fala de custos; na B3 spread e aluguel pesam.
- Sharpe final usado no score: -1,52 (backtest B3 líquido, menor que o do paper com haircut)

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 4 | Global, provavelmente inclui emergentes; portável. |
| Replicabilidade | 3 | Sinal simples; universo setorial raso na B3. |
| Lucratividade esperada | 0 | Sharpe final -1,52 (backtest B3 líquido da versão mensal; negativo: nota 0). |
| Robustez | 1 | 64 países. Não se sustentou no backtest da B3. |
| Custos e capacidade | 1 | Giro altíssimo, short necessário. Custo + aluguel medidos na B3: 36,90% a.a. |

Score = 25×4/5 + 25×3/5 + 20×0/5 + 15×1/5 + 15×1/5 = **41**

## Riscos e pontos de atenção
Só o resumo foi lido. Reversão de curto prazo é historicamente a anomalia mais comida por custos.

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/reversao-mensal`](../backtests/reversao-mensal/resultado.md): Sharpe bruto -0,24 (mesmo fechamento) / -0,23 (dia seguinte); **líquido -1,52** (2002+), -1,11 (2010+), -0,45 (2022+); capital R$ 10 mi: -1,22.
- [`backtests/reversao-semanal`](../backtests/reversao-semanal/resultado.md): Sharpe bruto 0,80 (mesmo fechamento) / 0,58 (dia seguinte); **líquido -3,94** (2002+), -3,39 (2010+), -2,88 (2022+); capital R$ 10 mi: -3,08.
