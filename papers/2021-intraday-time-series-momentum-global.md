---
titulo: "Intraday time series momentum: Global evidence and links to market characteristics"
autores: "Zeming Li, Athanasios Sakkas, Andrew Urquhart"
ano: 2021
link: https://nottingham-repository.worktribe.com/OutputFile/5273196
id: "doi:10.1016/j.finmar.2021.100619"
tipo: direcional
mercado_original: "Índices de 16 mercados desenvolvidos (MSCI), dados intradiários até 2017"
aplicavel_brasil: parcial
score: 74
veredito: "focar"
data_analise: 2026-12-12
---

## Resumo da estratégia
Momentum intradiário de série temporal: retorno da primeira meia hora (incl. overnight) prevê o da última meia hora; compra/vende o índice na última meia hora conforme o sinal. Testado em 16 países; mais forte com baixa liquidez, alta volatilidade e chegada discreta de informação.

## Como replicar no Brasil
WIN/IND ou BOVA11, igual a Gao et al. (2018). Precisa de dados intradiários.

## Lucratividade
- Sharpe original (como reportado no paper): Sharpe da estratégia ITSM (Tabela 6) por país: EUA 1,12; Reino Unido 1,24; França 1,22; Holanda 1,05; Austrália 0,91; Alemanha 0,86; Noruega 0,85; Espanha 0,81; Japão 0,75; Suécia 0,69; Portugal 0,52; NZ 0,42; Áustria 0,40; Suíça 0,39; Irlanda 0,19; Canadá 0,02. Custos não confirmados (parte do texto não lida).
- Retorno anualizado original: Regressão agrupada: inclinação 2,68 (t=7,53), R2 ajustado 0,78% (Tabela 3).
- Período e out-of-sample: Paper reporta R2 fora da amostra por mercado (Tabela 5, não extraído com confiança).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,56
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não confirmado (trecho lido não discute; restante do texto não lido).
- Sharpe final usado no score: 0,56

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | desenvolvidos, mas portável para WIN |
| Replicabilidade | 4 | regra simples, exige intradiário |
| Lucratividade esperada | 3 | Sharpe final 0,56. |
| Robustez | 4 | 16 países, OOS, ligação com características de mercado (mais forte em mercados menos líquidos/voláteis, o que favorece B3) |
| Custos e capacidade | 5 | 1 trade/dia em futuro líquido |

Score = 25×3/5 + 25×4/5 + 20×3/5 + 15×4/5 + 15×5/5 = **74**

## Riscos e pontos de atenção
Sem emergentes na amostra. Resultado concentrado em períodos de alta volatilidade. Decaimento após 2017 não testado.

Fontes lidas:
- https://nottingham-repository.worktribe.com/OutputFile/5273196 (primária (manuscrito aceito, 100 de 145 mil caracteres; tabelas de custos não lidas) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: não feito: exige dados intradiários de índice

