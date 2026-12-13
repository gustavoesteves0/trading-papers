---
titulo: "Evaporating Liquidity in Brazil (dissertação de mestrado, PUC-Rio)"
autores: "Luis Eduardo Silbert de Larisch (orient. Marcelo C. Medeiros, Pablo Salgado)"
ano: 2021
link: https://www.econ.puc-rio.br/uploads/adm/trabalhos/files/Dissertacao_Luis_Larisch.pdf
id: "url:puc-rio-dissertacao-larisch-2021"
tipo: valor-relativo
mercado_original: "Ações Brasil (~320 ações ON/PN/UNIT da B3)"
aplicavel_brasil: sim
score: 56
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Reversão de curto prazo como proxy de provisão de liquidez (Nagel 2012). Pesos proporcionais ao negativo do retorno ajustado ao mercado em cada um dos dias t-1 a t-5; cinco sub-estratégias (uma por defasagem) são médias. Long-short dollar-neutral (R$1 comprado/R$1 vendido), rebalanceamento diário, com hedge de beta. Universo ~320 ações, exclui preço < R$1, filtros de volume mensais. 2000-2019.

## Como replicar no Brasil
Ações à vista com aluguel na ponta vendida; alternativa: só a ponta comprada (perdedores) hedgeada com WIN. Dados: COTAHIST (fechamento, volume, melhor oferta de compra/venda no fechamento permite versão 'mid-quote'). Não replicável sem custo relevante: giro diário altíssimo; corretagem/emolumentos/spread e aluguel não modelados.

## Lucratividade
- Sharpe original (como reportado no paper): Sharpe anualizado 0,93 (hedgeado, preços de negócio; bruto 1,09); com mid-quotes 0,98 (bruto 1,12). Retornos diários. Robustez (Tabela C.2): 0,22 a 3,76.
- Retorno anualizado original: Média diária 0,08% (hedgeado, preços de negócio), desvio 0,61%/dia, assimetria -0,23, curtose 12,7, pior dia -6,93%, pior trimestre -11,78%, beta 0,00. Mid-quote: média 0,09%/dia, pior trimestre -17,04%.
- Período e out-of-sample: Sem OOS de retorno da estratégia (só OOS qualitativo da previsão via EMBI+). Amostra 2000-2019.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,47
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -6,57. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -6,57

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | ações Brasil, reversão diária/semanal com racional de provisão de liquidez |
| Replicabilidade | 5 | só preços diários; regra explícita |
| Lucratividade esperada | 0 | Sharpe final -6,57 (negativo no backtest: nota 0). |
| Robustez | 1 | 20 anos, vários portfólios de robustez (0,22-3,76 dispersos), mas dissertação sem custos/OOS Backtest B3: Sharpe líquido -6,57. |
| Custos e capacidade | 1 | giro diário, small caps, aluguel; custos podem consumir quase todo o 0,08%/dia Custo + aluguel medidos na B3: 98,75% a.a. |

Score = 25×5/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×1/5 = **56**

## Riscos e pontos de atenção
Custos: com 0,08%/dia bruto e giro diário, 5-10 bps por lado já zera a estratégia em ações menos líquidas. Curtose 12,7 e pior trimestre -12%/-17%: reversão sofre em crises de liquidez (prêmio é justamente por prover liquidez quando ela evapora). Dissertação, não revisada por pares; filtros de volume descritos de forma inconsistente.

Fontes lidas:
- https://www.econ.puc-rio.br/uploads/adm/trabalhos/files/Dissertacao_Luis_Larisch.pdf (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/reversao-diaria-liquidez`](../backtests/reversao-diaria-liquidez/resultado.md): Sharpe bruto 0,59 (mesmo fechamento) / 1,10 (executando no dia seguinte); **líquido -6,57** (2002+), -4,27 (2010+), -3,61 (2022+); com capital de R$ 10 mi: -5,19.
