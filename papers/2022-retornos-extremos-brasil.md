---
titulo: "Can extreme returns predict the cross-section of expected returns in the Brazilian market?"
autores: "Naielly Lopes Marques, Marcelo Cabus Klotzle, Antonio Carlos Figueiredo Pinto, Paulo Vitor Jordão da Gama Silva"
ano: 2022
link: https://periodicos.fgv.br/rbfin/article/download/84384/80880/188607
id: "doi:10.12660/rbfin.v20n1.2022.84384"
tipo: valor-relativo
mercado_original: "Ações Brasil (553 empresas B3, 2001-2018)"
aplicavel_brasil: sim
score: 56
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
MAX = maior retorno diário do mês; MIN = negativo do menor retorno diário do mês. Ordena em 4 carteiras, VW e EW, rebalanceamento mensal, retorno no mês seguinte. Resultado útil: carteira long alto-MIN / short baixo-MIN tem alfa de 4 fatores positivo; MAX não é significativo.

## Como replicar no Brasil
Ações à vista; ponta curta via aluguel ou só filtro em carteira long. Dados: retornos diários (COTAHIST), fatores NEFIN.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: MIN (Tabela 5): alfa 4 fatores P4-P1 VW 0,0066/mês (t reportado -2,7152, sinal inconsistente) e EW 0,0052/mês (t -3,2509); retorno bruto P4-P1 VW 0,0017 e EW 0,0062 não significativos. MAX (Tabela 3): P4-P1 VW -0,0546 (t -0,95), alfa -0,0021 (t -0,98) — não significativo.
- Período e out-of-sample: Não há; tudo in-sample 2001-2018.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -1,46. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -1,46

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | B3 direto |
| Replicabilidade | 5 | só retornos diários |
| Lucratividade esperada | 0 | Sharpe final -1,46 (negativo no backtest: nota 0). |
| Robustez | 1 | só MIN com alfa significativo; t-stats com sinais trocados e conflito texto x tabela Backtest B3: Sharpe líquido -1,46. |
| Custos e capacidade | 1 | giro mensal moderado Custo + aluguel medidos na B3: 27,86% a.a. |

Score = 25×5/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×1/5 = **56**

## Riscos e pontos de atenção
Resultado fraco e com erros de sinal nas tabelas. Sobreposição com a ficha já existente de ações-loteria no Brasil (LSCORE). Serve mais como confirmação de que MAX não paga no Brasil.

Fontes lidas:
- https://periodicos.fgv.br/rbfin/article/download/84384/80880/188607 (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/min-retorno-extremo`](../backtests/min-retorno-extremo/resultado.md): Sharpe bruto -0,30 (mesmo fechamento) / -0,30 (executando no dia seguinte); **líquido -1,46** (2002+), -1,08 (2010+), -1,16 (2022+); com capital de R$ 10 mi: -1,21.
- [`backtests/max-retorno-extremo`](../backtests/max-retorno-extremo/resultado.md): Sharpe bruto 0,09 (mesmo fechamento) / 0,04 (executando no dia seguinte); **líquido -1,02** (2002+), -0,47 (2010+), 0,09 (2022+); com capital de R$ 10 mi: -0,77.
