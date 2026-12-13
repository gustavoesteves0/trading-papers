---
titulo: "Six Remixed Anomalies, One Frozen Test: Volatility-Managed Momentum with a Bear-Market Switch Survives; the Turn of the Month Does Not"
autores: "Sihlangu Mthembu"
ano: 2026
link: https://doi.org/10.2139/ssrn.7763939
id: "ssrn:7763939"
tipo: valor-relativo
mercado_original: "EUA (fator momentum e mercado), 2000-2026"
aplicavel_brasil: parcial
score: 62
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Torneio pré-registrado de 6 anomalias com 58 variantes; vencedor sobrevivente: fator momentum (long-short) escalado para volatilidade constante e desligado quando o retorno de 2 anos do mercado é negativo. Turn-of-the-month só em tendência de alta falhou no holdout.

## Como replicar no Brasil
Fator WML brasileiro (NEFIN ou construído a partir do COTAHIST) com escala de volatilidade e filtro de Ibovespa 24 meses; ponta curta via aluguel ou implementação long-only (vencedores vs BOVA11/WIN).

## Lucratividade
- Sharpe original (como reportado no paper): Momentum com escala de vol + chave de bear market: Sharpe 0,56 (2000-2026) vs 0,21 do momentum puro (p=0,05). TOM em tendência de alta: Sharpe 0,22 no holdout vs 0,42 do mercado.
- Retorno anualizado original: Drawdown máx. 24,9% vs 63,3% do momentum puro; nos 6 piores meses do momentum (-68,7% acumulado) a versão gerenciada fez -16,9%.
- Período e out-of-sample: Holdout pré-registrado (anos de teste rodados uma única vez); período total 2000-2026.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,28
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido 0,34. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: 0,28

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | EUA, fator portável para B3 |
| Replicabilidade | 5 | regras pré-registradas em repositório público |
| Lucratividade esperada | 1 | Sharpe final 0,28. |
| Robustez | 4 | pré-registro e holdout único; p=0,05 é limítrofe Backtest B3: Sharpe líquido 0,34. |
| Custos e capacidade | 2 | momentum mensal, giro moderado; aluguel no Brasil Custo + aluguel medidos na B3: 6,35% a.a. |

Score = 25×3/5 + 25×5/5 + 20×1/5 + 15×4/5 + 15×2/5 = **62**

## Riscos e pontos de atenção
Momentum no Brasil é historicamente mais fraco/instável; ver pendente Foye (SSRN 7466186) que acha momentum mais forte na América Latina. p=0,05 limítrofe. Evidência contra TOM reforça o ceticismo sobre a ficha de TOM com EWZ.

Fontes lidas:
- https://api.crossref.org/works/10.2139/ssrn.7763939 (resumo verbatim via Crossref (primária, só resumo; PDF do SSRN não acessado))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/momentum-vol-gerenciado`](../backtests/momentum-vol-gerenciado/resultado.md): Sharpe bruto 0,90 (mesmo fechamento) / 0,88 (executando no dia seguinte); **líquido 0,34** (2002+), 0,58 (2010+), 0,52 (2022+); com capital de R$ 10 mi: 0,47.
- [`backtests/momentum-12-1`](../backtests/momentum-12-1/resultado.md): Sharpe bruto 0,57 (mesmo fechamento) / 0,51 (executando no dia seguinte); **líquido -0,10** (2002+), 0,43 (2010+), 0,29 (2022+); com capital de R$ 10 mi: 0,04.
