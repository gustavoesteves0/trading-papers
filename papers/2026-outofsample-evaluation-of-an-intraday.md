---
titulo: "Out-of-Sample Evaluation of an Intraday Momentum Strategy for the S&P 500 ETF (SPY)"
autores: "Sheimy Paz"
ano: 2026
link: https://doi.org/10.2139/ssrn.7290621
id: "ssrn:7290621"
tipo: direcional
mercado_original: "SPY, dados de 1 minuto (IQFeed)"
aplicavel_brasil: parcial
score: 60
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Mesma estratégia de Zarattini, Aziz e Barbon (momentum intradiário no SPY), replicada in-sample e avaliada em ~2 anos fora da amostra (mai/2024-mar/2026).

## Como replicar no Brasil
WIN/IND, dados de 1 minuto.

## Lucratividade
- Sharpe original (como reportado no paper): In-sample (2015-2024): Sharpe 1,34. Fora da amostra (mai/2024-mar/2026): Sharpe 0,39; queda estatisticamente significativa.
- Retorno anualizado original: OOS: retorno total 9,4% vs 29,5% do buy-and-hold.
- Período e out-of-sample: mai/2024-mar/2026.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,20
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não especificado no resumo.
- Sharpe final usado no score: 0,20

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | EUA, portável |
| Replicabilidade | 4 | exige 1 minuto |
| Lucratividade esperada | 1 | Sharpe final 0,20. |
| Robustez | 2 | mostra decaimento OOS |
| Custos e capacidade | 5 | futuro líquido |

Score = 25×3/5 + 25×4/5 + 20×1/5 + 15×2/5 + 15×5/5 = **60**

## Riscos e pontos de atenção
Junto com SSRN 7323419: a estratégia original parece ter decaído depois de 2025. Serve como referência de haircut para estratégias intradiárias (Sharpe 1,34 -> 0,39 OOS, desconto de ~70%).

Fontes lidas:
- https://api.crossref.org/works/10.2139/ssrn.7290621 (resumo verbatim via Crossref (primária, só resumo; PDF do SSRN não acessado))

## Backtest
Status: não feito: estratégia intradiária (dados de 1 minuto)

