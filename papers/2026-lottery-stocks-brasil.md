---
titulo: "Lottery-type stocks in Brazil: Evidence from a survivorship-bias-corrected universe"
autores: "Thiago de Sousa Barros (UFOP)"
ano: 2026
link: https://periodicos.fgv.br/rbfin/article/view/98265
id: "DOI 10.12660/rbfin.v24n1.2026.98265"
tipo: valor-relativo
mercado_original: Brasil (B3), ações
aplicavel_brasil: parcial
score: 56
veredito: talvez
data_analise: 2026-12-12
---

## Resumo da estratégia
Sinal LSCORE (Kumar, 2009): 1 ponto para preço abaixo da mediana mensal, 1 para IVOL acima da mediana e 1 para assimetria acima da mediana. Long LSCORE = 0, short LSCORE = 3, equal-weighted, rebalanceamento mensal com defasagem de um mês. Universo de 751 emissores da B3 incluindo deslistados (corrige viés de sobrevivência). Retornos de jan/2002 a dez/2024.

## Como replicar no Brasil
- Instrumentos na B3: Ações à vista da B3; perna vendida exige aluguel.
- Dados necessários e onde conseguir: COTAHIST da B3 (público, inclui deslistados) para preço, IVOL e assimetria. Fatores do NEFIN.
- O que **não** é replicável: A perna vendida em ações-loteria (baratas, voláteis, ilíquidas) é difícil de alugar na B3. Uso prático: filtro de exclusão (evitar LSCORE = 3) em carteiras long-only.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: Retorno médio bruto L3-L0 de -1,18%/mês (Tabela 3). Alfa Carhart L3-L0 de -1,259%/mês (t = -5,75); com fator de iliquidez, -1,249%/mês (t = -5,70). Alfa da perna LSCORE = 3: -1,012%/mês (t = -2,82).
- Período e out-of-sample: jan/2002 a dez/2024 (276 meses). Sem OOS; subperíodos com t entre -2,13 e -3,21. Na subamostra de firmas contínuas o desconto cai cerca de 30%.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Não aplicável (sem Sharpe). Custos e aluguel na perna vendida devem consumir boa parte do alfa; o paper parece ter tabela de alfa líquido, mas não confirmei no texto lido.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Ações B3 direto. |
| Replicabilidade | 3 | Dados públicos e regra simples, mas short de ações-loteria pouco viável. |
| Lucratividade esperada | 1 | Sharpe não reportado: nota mínima por regra. |
| Robustez | 3 | Universo sem viés de sobrevivência, subperíodos consistentes; sem OOS. |
| Custos e capacidade | 1 | Small caps ilíquidas, aluguel caro ou indisponível. |

Score = 25×5/5 + 25×3/5 + 20×1/5 + 15×3/5 + 15×1/5 = **56**

## Riscos e pontos de atenção
O alfa vem da perna vendida em ações pequenas e ilíquidas. Mais útil como filtro de exclusão do que como long-short. Turnover e custos não confirmados no trecho lido.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
