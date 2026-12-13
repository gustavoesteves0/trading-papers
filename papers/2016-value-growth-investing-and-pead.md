---
titulo: "Value & Growth Investing and PEAD in Brazil"
autores: "Fernando Caio Galdi, Vinícius Souto-Maior Lima"
ano: 2016
link: https://periodicos.fgv.br/rbfin/article/view/56744
id: "url:rbfin-56744-galdi-lima-pead-brasil"
tipo: event-driven
mercado_original: "Ações Brasil (Bovespa), dez/2001-nov/2011"
aplicavel_brasil: sim
score: 64
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
PEAD: SUE = lucro trimestral menos o de 4 trimestres antes, dividido pelo desvio dessas diferenças nos 8 períodos anteriores. Decis de SUE: 8-10 compra, 1-3 venda; datas de formação fixas (15/mai, 15/ago, 15/nov, 31/mar). Retorno ajustado ao Ibovespa, igual-ponderado, por 1 ou 2 trimestres. Versões combinadas com F_Score (valor) e G_Score (crescimento).

## Como replicar no Brasil
Ações à vista; ponta vendida via aluguel ou long-only nos decis de alta surpresa. Dados: lucros trimestrais (ITR/DFP na CVM — dados abertos), datas de divulgação reais (CVM) para entrar logo após o anúncio em vez de datas fixas.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: SUE alto - baixo, ajustado ao mercado: ações de valor 9,92% em 1 trimestre (t=4,05) e 9,12% em 2 trimestres (t=2,36); ações de crescimento 4,995% em 1 trimestre (t=3,87) e 9,01% em 2 (t=4,83). Regressão: coeficiente de SUE 0,997 (t=7,9) em 1 trimestre. Com F_Score (valor): 15,88% (t=2,25) em 1 trimestre.
- Período e out-of-sample: Não há; 2001-2011 in-sample.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não modelados; autores citam custos e restrição a venda a descoberto como limitação.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | B3 direto, evento de resultado |
| Replicabilidade | 4 | dados abertos da CVM; regras claras |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 2 | amostra antiga (até 2011), igual-ponderado, sem OOS; os spreads só aparecem dentro de subgrupos valor/crescimento |
| Custos e capacidade | 3 | rebalanceamento trimestral; small caps e aluguel pesam |

Score = 25×5/5 + 25×4/5 + 20×1/5 + 15×2/5 + 15×3/5 = **64**

## Riscos e pontos de atenção
Amostra termina em 2011; PEAD decaiu em vários mercados. Igual-ponderado infla o efeito de small caps. A parte F_Score/G_Score é fundamentalista (Gustavo cético) — o interessante é o SUE puro, que é event-driven. Números de Tabelas 2 aproximados ('cerca de').

Fontes lidas:
- https://periodicos.fgv.br/rbfin/article/download/56744/67895/146560 (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: não feito nesta rodada: exige lucros trimestrais da CVM (ITR/DFP); fica para a próxima

