---
titulo: "Daily Momentum and New Investors in an Emerging Stock Market (versão AEA 2025: ... in Emerging Stock Markets)"
autores: "Zhenyu Gao, Wenxi Jiang, Wei A. Xiong, Wei Xiong"
ano: 2023
link: https://www.nber.org/papers/w31839
id: "doi:10.3386/w31839"
tipo: valor-relativo
mercado_original: "China (principal) + painel internacional DataStream incl. BRASIL"
aplicavel_brasil: sim
score: 56
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Ordena ações em quintis pelo retorno do dia d e mede o retorno do long-short (vencedores - perdedores) no dia d+1; valor-ponderado e igual-ponderado, retornos winsorizados 2,5%. Na China há momentum diário; no BRASIL o mesmo teste mostra REVERSÃO diária forte (Tabela X). Para B3 o sinal útil é o inverso: comprar perdedores do dia e vender vencedores, segurando 1 dia.

## Como replicar no Brasil
Ações à vista (ponta vendida via aluguel) ou só ponta comprada hedgeada com WIN. Dados: COTAHIST (fechamentos e bid/ask no fechamento para descontar bid-ask bounce).

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: Brasil (Tabela X, Painel A, jan/1980-mar/2023, DataStream): long-short vencedores-perdedores no dia seguinte = -0,0016/dia valor-ponderado (t=-5,86) e -0,0058/dia igual-ponderado (t=-23,47), i.e., reversão. China: +0,0037/dia (t=9,47) VW na amostra completa.
- Período e out-of-sample: Não há OOS; painel internacional 1980-2023.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -6,57. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -6,57

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | inclui resultado específico do Brasil |
| Replicabilidade | 5 | só retornos diários |
| Lucratividade esperada | 0 | Sharpe final -6,57 (negativo no backtest: nota 0). |
| Robustez | 1 | resultado do Brasil é uma linha de tabela; não separa bounce de reversão verdadeira Backtest B3: Sharpe líquido -6,57. |
| Custos e capacidade | 1 | 1 dia de holding com giro diário; reversão EW (-0,58%/dia) provavelmente concentrada em ilíquidas e bid-ask bounce Custo + aluguel medidos na B3: 98,75% a.a. |

Score = 25×5/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×1/5 = **56**

## Riscos e pontos de atenção
A reversão igual-ponderada de 0,58%/dia quase certamente inclui bid-ask bounce e ações ilíquidas do DataStream — não é lucro realizável. Usar mid-quotes (bid/ask do COTAHIST) e universo líquido antes de acreditar. Complementa a ficha da dissertação de Larisch (Sharpe 0,93 bruto).

Fontes lidas:
- https://www.aeaweb.org/conference/2025/program/paper/dDyQH6K4 (primária (texto do paper na página da AEA, primeiros 100 mil caracteres) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://api.openalex.org/works/doi:10.3386/w31839 (resumo verbatim via OpenAlex)

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/reversao-diaria-liquidez`](../backtests/reversao-diaria-liquidez/resultado.md): Sharpe bruto 0,59 (mesmo fechamento) / 1,10 (executando no dia seguinte); **líquido -6,57** (2002+), -4,27 (2010+), -3,61 (2022+); com capital de R$ 10 mi: -5,19.
