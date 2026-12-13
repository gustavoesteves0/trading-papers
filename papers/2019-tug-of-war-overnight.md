---
titulo: "A Tug of War: Overnight Versus Intraday Expected Returns"
autores: "Dong Lou, Christopher Polk, Spyros Skouras"
ano: 2019
link: https://personal.lse.ac.uk/polk/research/TugOfWar.pdf
id: "doi:10.1016/j.jfineco.2019.03.011"
tipo: valor-relativo
mercado_original: "Ações EUA 1993-2013 (sem microcaps); 22 futuros de índice; 9 mercados não-EUA no apêndice"
aplicavel_brasil: sim
score: 46
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Decompõe o retorno de anomalias em overnight (fechamento->abertura) e intradiário (abertura->fechamento). Momentum (preço, lucro, indústria) e reversão de curto prazo ganham overnight; valor, lucratividade, investimento, IVOL, beta etc. ganham intradiário. Estratégias: (i) decil 10-1 por retorno overnight passado mantém persistência overnight; (ii) segurar carteira de momentum só overnight; (iii) TSMOM em futuros de índice só overnight. Rebalanceamento mensal (cross-section), posições diárias.

## Como replicar no Brasil
Ações à vista: comprar no leilão de fechamento e vender no leilão de abertura (ou vice-versa) — custo dobra por dia; mais prático usar o sinal (retorno overnight passado) para sorts mensais normais. Futuros: WIN/IND overnight para TSMOM. Dados: abertura e fechamento diários (COTAHIST).

## Lucratividade
- Sharpe original (como reportado no paper): TSMOM em 22 futuros de índice: Sharpe 0,77 para a versão só-overnight vs 0,31 fechamento-fechamento (texto; frequência/anualização não confirmadas). Cross-section: não reportado (só alfas mensais).
- Retorno anualizado original: Tabela 1 (VW, decil 10-1, alfa 3 fatores mensal): ordenado por retorno overnight passado: overnight +3,47% (t=16,83), intradiário -3,02% (t=-9,74). Ordenado por retorno intradiário passado: intradiário +2,41% (t=7,70), overnight -1,77% (t=-7,89). Tabela 2: MOM overnight 0,98%/mês (t=3,84) vs intradiário -0,02%; IVOL overnight -1,46% vs intradiário +2,48%; STR overnight 0,93% vs intradiário -1,05%. Internacional (9 mercados, apêndice A2, via texto): prêmio overnight de momentum 2,31% (t=6,90).
- Período e out-of-sample: Sem OOS formal; evidência internacional (9 mercados) e em futuros funciona como validação externa.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -0,60. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -0,60

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | EUA, mas a decomposição é trivial de portar para B3 com aberturas do COTAHIST |
| Replicabilidade | 5 | só abertura/fechamento diários |
| Lucratividade esperada | 0 | Sharpe final -0,60 (negativo no backtest: nota 0). |
| Robustez | 1 | JFE, 20 anos, internacional e futuros, t-stats altíssimos Backtest B3: Sharpe líquido -0,60. |
| Custos e capacidade | 1 | versão pura overnight/intradiário exige 2 trades por dia; como sinal mensal os custos são baixos Custo + aluguel medidos na B3: 11,97% a.a. |

Score = 25×3/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×1/5 = **46**

## Riscos e pontos de atenção
Retornos 'só overnight' de carteiras long-short não são realizáveis sem pagar leilões de abertura/fechamento todo dia. Na B3, o pregão abre após a abertura de NY e o 'overnight' carrega o fechamento americano e notícias de Ásia/Europa. Clientela diferente (varejo vs institucional) no Brasil pode inverter padrões.

Fontes lidas:
- https://personal.lse.ac.uk/polk/research/TugOfWar.pdf (primária (PDF do autor, primeiros 100 mil caracteres; apêndice internacional só via texto) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/overnight-12m`](../backtests/overnight-12m/resultado.md): Sharpe bruto 0,03 (mesmo fechamento) / 0,03 (executando no dia seguinte); **líquido -0,60** (2002+), -0,30 (2010+), -0,89 (2022+); com capital de R$ 10 mi: -0,47.
