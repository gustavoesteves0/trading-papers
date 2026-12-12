---
titulo: "Factor Investing in Emerging Markets: From Multi-Factor Industry Portfolios to a Market-Neutral Alpha Strategy"
autores: "Zhoutao Zhang, Coco Dong, Rouhan He, Yanni Zheng (Columbia Business School)"
ano: 2026
link: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6584161
id: "SSRN 6584161"
tipo: valor-relativo
mercado_original: Equities emergentes (MSCI EM)
aplicavel_brasil: parcial
score: 57
veredito: talvez
data_analise: 2026-12-12
---

## Resumo da estratégia
Seis sinais com peso igual (tamanho, valor, qualidade, momentum, volatilidade, dividend yield) em carteiras de indústria de ações MSCI EM, com otimização média-variância penalizada por giro (TO_MVO). Versão long-only e versão com hedge em EEM (market-neutral). Giro mensal total de 19,2%.

## Como replicar no Brasil
- Instrumentos na B3: Na B3: versão doméstica com ações do IBrX-100 e hedge com minicontrato de Ibovespa (WIN) ou BOVA11.
- Dados necessários e onde conseguir: Fundamentos e preços (Economatica/Bloomberg, CVM). Para replicar o original, dados MSCI EM.
- O que **não** é replicável: A carteira multipaís e o hedge em EEM não são negociáveis a partir da B3; só a adaptação doméstica.

## Lucratividade
- Sharpe original (como reportado no paper): 0,828 bruto (estratégia com hedge em EEM); 0,673 líquido. Long-only: 0,607 bruto contra 0,356 do EEM. Frequência do Sharpe não informada no resumo. Alfa de Jensen de 4,16% a.a.
- Retorno anualizado original: não reportado
- Período e out-of-sample: OOS de jan/2019 a set/2024; janelas de desenho e construção anteriores (datas não reportadas).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,41
- Ajuste extra por custos Brasil (se houver) e motivo: -0,15. Diferença bruto-líquido reportada pelo próprio paper (0,828 - 0,673). Aplicada integralmente porque custo não decai com o haircut. Sem ajuste extra para Brasil porque o giro (19,2%/mês) é moderado.
- Sharpe final usado no score: 0,26

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 4 | Equities emergentes; portável para a B3. |
| Replicabilidade | 3 | Fatores padrão, mas o otimizador TO_MVO tem detalhes não lidos. |
| Lucratividade esperada | 1 | Sharpe final abaixo de 0,3. |
| Robustez | 3 | OOS de quase 6 anos, poucos sinais; só o resumo foi lido. |
| Custos e capacidade | 3 | Giro moderado (19,2%/mês). |

Score = 25×4/5 + 25×3/5 + 20×1/5 + 15×3/5 + 15×3/5 = **57**

## Riscos e pontos de atenção
Só o resumo foi lido; Brasil não confirmado na lista de países. Hedge com índice amplo deixa exposição a setores.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
