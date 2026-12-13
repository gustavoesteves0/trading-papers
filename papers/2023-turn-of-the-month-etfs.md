---
titulo: "Return-enhancing strategies with international ETFs: Exploiting the turn-of-the-month effect"
autores: "Haiwei Chen, Sang Heon Shin, Xu Sun"
ano: 2015
link: https://openjournals.libs.uga.edu/fsr/article/view/3338
id: "doi:10.61190/fsr.v31i3.3338"
tipo: direcional
mercado_original: "9 ETFs de países (iShares), incl. EWZ (Brasil)"
aplicavel_brasil: sim
score: 67
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Turn-of-the-month (TOM): fica comprado no ETF/índice do último pregão do mês até o 3º pregão do mês seguinte (4 dias) e em T-bills no resto do mês. Long-only, timing de calendário, rebalanceamento mensal. Brasil via EWZ (2000-2012) e índice.

## Como replicar no Brasil
BOVA11 ou WIN/IND comprado nos 4 dias TOM, CDI no resto. Dados: COTAHIST (BOVA11 desde 2008, Ibovespa à vista/futuro antes). Totalmente replicável.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado numericamente (Sharpe e Sortino só em figuras; texto diz que a troca ETF/T-bill tem o maior Sharpe).
- Retorno anualizado original: Brasil (Tabela 3, % ao dia): EWZ TOM 0,363** vs não-TOM 0,023, diferença 0,340**; índice TOM 0,372** vs 0,007. Tabela 8 (mensal): buy-and-hold índice média 1,590%/desvio 10,67%; buy-and-hold EWZ 1,764%/10,24%; troca EWZ/T-bill 1,532%/4,50% (mesmo retorno com menos da metade do risco). Secundária (QuantSeeker, atualização): Brasil com diferença de 23 bps/dia na janela [-3:3]; efeito nos EUA desaparece na última década.
- Período e out-of-sample: Não há OOS formal; subperíodos (Tabela 6). Amostra Brasil jul/2000-ago/2012.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido 0,23. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: 0,23

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 4 | Brasil incluído, mas via ETF em dólar listado nos EUA |
| Replicabilidade | 5 | regra trivial, BOVA11/WIN |
| Lucratividade esperada | 1 | Sharpe final 0,23. |
| Robustez | 2 | nesta rodada há evidência de decaimento: Baishan & Olson (SSRN 6314509) mostram TOM fraco após 2015 em 21 emergentes; Mthembu (SSRN 7763939) viu TOM falhar no holdout Backtest B3: Sharpe líquido 0,23. |
| Custos e capacidade | 4 | 2 operações por mês em instrumento muito líquido Custo + aluguel medidos na B3: 1,71% a.a. |

Score = 25×4/5 + 25×5/5 + 20×1/5 + 15×2/5 + 15×4/5 = **67**

## Riscos e pontos de atenção
Decaimento pós-2015 documentado em emergentes (SSRN 6314509) e falha em holdout pré-registrado nos EUA (SSRN 7763939). EWZ inclui efeito câmbio e horário NY. Sharpe só em figura. Ver também o lado do fluxo: TOM ligado a fluxo de salários/fundos de previdência; no Brasil checar com dados atuais.

Fontes lidas:
- https://openjournals.libs.uga.edu/fsr/article/download/3338/2971 (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://www.quantseeker.com/p/turn-of-the-month-strategies-do-they (SECUNDÁRIA (blog QuantSeeker, teste atualizado próprio com custo de 5 bps))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/turn-of-the-month`](../backtests/turn-of-the-month/resultado.md): Sharpe bruto 0,39 (mesmo fechamento) / 0,39 (executando no dia seguinte); **líquido 0,23** (2002+), não reportado (2010+), -0,15 (2022+); com capital de R$ 10 mi: não reportado.
