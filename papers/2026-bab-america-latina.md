---
titulo: "Does the betting against beta strategy work in Latin American equity markets? Evidence from Brazil, Chile, Mexico, and Peru"
autores: "Paula Ferreira Balbuena, Raphael Moses Roquete (UFRJ)"
ano: 2026
link: https://preprints.scielo.org/index.php/scielo/preprint/view/19149
id: "DOI 10.1590/1808-057x20262676"
tipo: valor-relativo
mercado_original: Equities Brasil, Chile, México e Peru
aplicavel_brasil: sim
score: 51
veredito: "ignorar (reprovada no backtest)"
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
- Sharpe original (como reportado no paper): BAB Brasil **0,042 mensal** (Tabela 2; média 0,003/mês, t = 0,610, p = 0,542). Anualizando por √12, como indica a nota da tabela: ≈ 0,15. BAC: -0,009 mensal; BAV: -0,088 mensal.
- Retorno anualizado original: não reportado (média mensal BAB de 0,3%, desvio 7,0%). Alfas FF3 no Brasil estatisticamente insignificantes segundo o texto.
- Período e out-of-sample: dados de jan/2005 a dez/2024, teste de jan/2008 a dez/2024 (N = 204 meses), média de 477,5 ações/mês, quartis com cerca de 119 ações. Robustez com a construção original de Frazzini-Pedersen, quintis e o boom de commodities (2008-2011). Sem OOS.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,07 (sobre 0,15 anualizado)
- Ajuste extra por custos Brasil (se houver) e motivo: o paper diz que custos e turnover não foram considerados. Não apliquei ajuste numérico porque o Sharpe já é praticamente zero; com custos, fica negativo.
- Sharpe final usado no score: -0,93 (backtest B3 líquido, menor que o do paper com haircut)

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Brasil direto (e LatAm). |
| Replicabilidade | 4 | Construção padrão, dados públicos. |
| Lucratividade esperada | 0 | Sharpe final -0,93 (backtest B3 líquido; negativo: nota 0). |
| Robustez | 1 | O resultado robusto é a *ausência* de prêmio. Não se sustentou no backtest da B3. |
| Custos e capacidade | 1 | Mensal; short em nomes de beta alto é viável. Custo + aluguel medidos na B3: 16,56% a.a. |

Score = 25×5/5 + 25×4/5 + 20×0/5 + 15×1/5 + 15×1/5 = **51**

## Riscos e pontos de atenção
PDF lido em 2026-12-12 (estatísticas da Tabela 2 conferidas). Os alfas por fator vieram de resumo do PDF e não foram conferidos linha a linha. Útil como evidência contra carteiras de baixo beta / long-short BAB na B3.

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/bab`](../backtests/bab/resultado.md): Sharpe bruto -0,20 (mesmo fechamento) / -0,21 (dia seguinte); **líquido -0,93** (2002+), -0,57 (2010+), -0,01 (2022+); capital R$ 10 mi: -0,77.
