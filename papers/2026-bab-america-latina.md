---
titulo: "Does the betting against beta strategy work in Latin American equity markets? Evidence from Brazil, Chile, Mexico, and Peru"
autores: "Paula Ferreira Balbuena, Raphael Moses Roquete (UFRJ)"
ano: 2026
link: https://preprints.scielo.org/index.php/scielo/preprint/view/19149
id: "DOI 10.1590/1808-057x20262676"
tipo: valor-relativo
mercado_original: Equities Brasil, Chile, México e Peru
aplicavel_brasil: sim
score: 61
veredito: talvez
data_analise: 2026-12-12
---

> **Resultado nulo.** O score alto vem do foco em Brasil e da facilidade de replicar, não de lucratividade. O paper serve para **descartar** BAB/BAC na B3, não para operar.

## Resumo da estratégia
Testa Betting Against Beta (Frazzini e Pedersen, 2014) e seus componentes: Betting Against Correlation (BAC) e Betting Against Volatility (BAV). Sinais: beta, correlação com o mercado e volatilidade, todos em janela móvel. Carteiras long-short por quartil, equal-weighted, mensais, em Brasil, Chile, México e Peru. Alfas Fama-French 3 fatores estimados só para o Brasil, com erros Newey-West.

## Como replicar no Brasil
- Instrumentos na B3: ações à vista; perna vendida via aluguel (ações de beta alto costumam ser líquidas).
- Dados necessários e onde conseguir: preços mensais/diários (COTAHIST) e fatores NEFIN.
- O que **não** é replicável: nada relevante; a questão é que o prêmio não aparece.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado (no resumo lido; o PDF não pôde ser aberto)
- Retorno anualizado original: não reportado. Texto do resumo: "We do not reject the null hypothesis of a zero BAB or BAC premium in any of the four markets." BAV é negativo nos quatro mercados.
- Período e out-of-sample: dados de 2005 a 2024, teste efetivo de 2008 a 2024. Robustez com a construção original de Frazzini-Pedersen, quintis e o subperíodo do boom de commodities. Sem OOS.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: não aplicável; com prêmio bruto indistinguível de zero, o líquido de custos é negativo.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Brasil direto (e LatAm). |
| Replicabilidade | 4 | Construção padrão, dados públicos. |
| Lucratividade esperada | 1 | Prêmio estatisticamente zero; Sharpe não reportado. |
| Robustez | 1 | O resultado robusto é a *ausência* de prêmio. |
| Custos e capacidade | 3 | Mensal; short em nomes de beta alto é viável. |

Score = 25×5/5 + 25×4/5 + 20×1/5 + 15×1/5 + 15×3/5 = **61**

## Riscos e pontos de atenção
Só o resumo foi lido; tabelas no PDF (acesso bloqueado nesta rodada). Útil como evidência contra carteiras de baixo beta / long-short BAB na B3.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
