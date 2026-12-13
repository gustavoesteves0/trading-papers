---
titulo: "Index-tracking rigidity and arbitrage opportunities in MSCI index reconstitutions"
autores: "Xin Chang, Jiang Luo, Jiaxin Peng, Shuoge Qian, Choon Wee Tan"
ano: 2025
link: https://ideas.repec.org/a/eee/pacfin/v93y2025ics0927538x25002379.html
id: "doi:10.1016/j.pacfin.2025.102900"
tipo: event-driven
mercado_original: "Reconstituições MSCI em 56 mercados, 2006-2023 (inclui emergentes; Brasil não destacado)"
aplicavel_brasil: sim
score: 62
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Na data de anúncio (AD) da revisão MSCI: compra ações incluídas e vende excluídas no fechamento; zera no fechamento do dia anterior à data efetiva (ED-1). Variante de um dia: posição só em ED-1. Racional: rastreadores de índice relutam em se antecipar (minimizam tracking error) e concentram o fluxo no fechamento de ED-1.

## Como replicar no Brasil
Ações brasileiras incluídas/excluídas do MSCI Brazil/EM (revisões trimestrais/semestrais); ponta curta com aluguel. Mesmo desenho vale para Ibovespa (prévias quadrimestrais públicas da B3). Dados: anúncios MSCI (press releases), preços COTAHIST.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado (na fonte secundária lida)
- Retorno anualizado original: Retorno anormal de ~5,4% (long incluídas/short excluídas do fechamento de AD ao fechamento de ED-1, após taxas de aluguel); Ásia-Pacífico 6,1%, América do Norte 2,8%. Estratégia de um dia em ED-1: maior retorno na Ásia-Pacífico, 1,2%. Volume em ED-1 >10x o normal; último minuto: +0,15% inclusões, -0,37% exclusões. (Todos via blog, fonte secundária.)
- Período e out-of-sample: Não informado na fonte secundária.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Retorno de 5,4% declarado após taxas de aluguel; custos de corretagem/impacto não informados na fonte secundária.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 4 | inclui emergentes; ações brasileiras entram no MSCI EM |
| Replicabilidade | 4 | anúncios MSCI públicos; prévias do Ibovespa também; regras simples |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 3 | 56 mercados e 18 anos, mas só números agregados por região e via blog |
| Custos e capacidade | 3 | poucos eventos/ano, nomes incluídos às vezes pequenos; aluguel nos excluídos pode ser caro |

Score = 25×4/5 + 25×4/5 + 20×1/5 + 15×3/5 + 15×3/5 = **62**

## Riscos e pontos de atenção
Números de fonte secundária: confirmar no artigo (Elsevier, sem acesso aberto). Estratégia conhecida e lotada (bancos já fazem 'index arb'); efeito no Brasil não reportado separadamente. Exclusões do MSCI muitas vezes já sofrem com aluguel caro.

Fontes lidas:
- https://www.ntu.edu.sg/business/research/nbs-knowledge-lab/nbs-research-blog/index-tracking-rigidity-and-arbitrage-opportunities-in-msci-index-reconstitutions (SECUNDÁRIA (blog da escola dos autores, NTU) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://ideas.repec.org/a/eee/pacfin/v93y2025ics0927538x25002379.html (metadados e resumo (parafraseado) via IDEAS/RePEc)

## Backtest
Status: não feito: exige histórico de reconstituições MSCI/Ibovespa

