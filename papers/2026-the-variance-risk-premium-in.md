---
titulo: "The Variance Risk Premium in NIFTY Index Options: Smaller than It Looks, Priced in the Wings, and Paid for Tail Risk"
autores: "Angarkhe"
ano: 2026
link: https://doi.org/10.2139/ssrn.7733420
id: "ssrn:7733420"
tipo: vol
mercado_original: "Opções do índice NIFTY 50 (Índia), 2008-2026; semanais 2020-2026"
aplicavel_brasil: sim
score: 59
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Mede o VRP do NIFTY (India VIX vs vol realizada 30 dias; IV ATM semanal vs vol até o vencimento, incluindo overnight) e testa venda sistemática de volatilidade semanal (straddle, strangle etc.) líquida de custos, com correção para testes múltiplos.

## Como replicar no Brasil
Opções semanais de Ibovespa (IBOV) e de BOVA11 na B3: vender strangle semanal; medir VRP com IV ATM vs vol realizada incluindo o gap de abertura. Dados de opções no COTAHIST.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado (resumo)
- Retorno anualizado original: India VIX excede a vol realizada dos 30 dias seguintes em 3,26 pontos de vol em média (82% dos dias). Semanais: IV ATM supera vol realizada até o vencimento em 2,22 pontos — menos da metade do gap quando se ignora o overnight (overnight = 42% da variância). Venda semanal teve retorno médio positivo líquido de custos, mas só o short strangle passou da correção de testes múltiplos; 5 semanas apagaram 64% do ganho acumulado do short straddle.
- Período e out-of-sample: Não informado no resumo.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Sim, resultados líquidos de custos (detalhes não lidos).
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 4 | opções de índice de emergente, instrumento análogo na B3 |
| Replicabilidade | 4 | regras de venda semanal simples; opções semanais do Ibovespa existem |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 3 | correção de testes múltiplos, 18 anos de VRP, mas só strangle sobrevive |
| Custos e capacidade | 2 | opções semanais da B3 são menos líquidas que as do NIFTY |

Score = 25×4/5 + 25×4/5 + 20×1/5 + 15×3/5 + 15×2/5 = **59**

## Riscos e pontos de atenção
Prêmio é compensação por cauda: 5 semanas apagaram 64% do ganho do straddle. Lição útil para a B3: medir VRP incluindo o gap overnight, senão o prêmio parece o dobro do real. Só o resumo lido.

Fontes lidas:
- https://api.crossref.org/works/10.2139/ssrn.7733420 (resumo verbatim via Crossref (primária, só resumo; PDF do SSRN não acessado))

## Backtest
Status: não feito: opções de índice; na B3 exigiria histórico de opções de Ibovespa

