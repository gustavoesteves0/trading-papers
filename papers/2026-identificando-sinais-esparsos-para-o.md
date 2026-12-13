---
titulo: "Identificando sinais esparsos para o Ibovespa"
autores: "Evandro Amorim, Ricardo Buscariolli, Marcelo Fernandes"
ano: 2026
link: https://periodicos.fgv.br/rbfin/article/download/94372/90575
id: "doi:10.12660/rbfin.v24n1.2026.94372"
tipo: direcional
mercado_original: "Índice Ibovespa intradiário (sinal a partir das ~60 ações componentes)"
aplicavel_brasil: sim
score: 50
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Previsão do retorno do Ibovespa no próximo intervalo (1, 5 ou 10 minutos) por LASSO sobre 3 defasagens dos retornos das ~60 ações do índice, janela rolante de 30 observações. Regra: compra o índice se a previsão é positiva, vende se negativa; versão condicionada só opera quando o R2 ajustado in-sample > 5%. Intradiário, maio/2017-dez/2018.

## Como replicar no Brasil
WIN (mini-índice) ou BOVA11 para executar; dados intradiários de negócios (B3 market data/UMDF, ou vendors). Não replicável com dados diários.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado (só retornos acumulados na Figura 3).
- Retorno anualizado original: Simples sem custos: 29,73% (1 min), 6,64% (5 min), 34,67% (10 min). Simples com custos: -98,73%, -53,43%, -17,61%. Condicionada (R2>5%) sem custos: 10,44%, 9,89%, 27,57%; com custos: -4,95%, -8,91%, +14,99% (10 min). Acumulado no período mai/2017-dez/2018.
- Período e out-of-sample: Previsões fora da amostra (janela rolante), mas o limiar de R2 e o desenho não foram validados em período separado; amostra curta (~20 meses).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Sim: custo mínimo de 0,011% para day trade de ETF na B3. Com custos, só a versão condicionada de 10 minutos fica positiva.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Ibovespa direto, lead-lag ações->índice |
| Replicabilidade | 3 | regras claras, mas precisa de dados intradiários e infraestrutura de baixa latência |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 1 | amostra de ~20 meses, resultado líquido positivo só em 1 de 6 variantes |
| Custos e capacidade | 1 | giro altíssimo; custo de 1,1 bp já destrói a maior parte das variantes |

Score = 25×5/5 + 25×3/5 + 20×1/5 + 15×1/5 + 15×1/5 = **50**

## Riscos e pontos de atenção
Prova de que sinais esparsos de lead-lag existem mas mal pagam os custos. Resultado líquido positivo em uma única variante parece fruto de seleção. Amostra pequena e antiga (2017-2018).

Fontes lidas:
- https://periodicos.fgv.br/rbfin/article/download/94372/90575 (primária (PDF) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))

## Backtest
Status: não feito: exige dados intradiários do Ibovespa, que o COTAHIST não tem

