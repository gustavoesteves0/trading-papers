---
titulo: "Does Investor Attention Precede Adverse Outcomes? Evidence from the Brazilian Stock Market"
autores: "Christian Aloys Wafo Nomsi"
ano: 2026
link: https://doi.org/10.2139/ssrn.7456759
id: "ssrn:7456759"
tipo: event-driven
mercado_original: "Ações Brasil (todo o mercado à vista B3, 232 ações)"
aplicavel_brasil: sim
score: 61
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Evento de atenção = volume financeiro anormal (3.211 eventos em 232 ações, jan/2020-set/2026). Retornos anormais por modelo de mercado após o evento. Uso prático: filtro/sinal de venda ou exclusão — a mediana do CAR é negativa em todas as janelas e o tercil de maior frequência de eventos tem mais recuperações judiciais. Não há regra de carteira no resumo.

## Como replicar no Brasil
Ações à vista (exclusão em carteira long-only ou short com aluguel, se disponível). Dados: volume financeiro diário (COTAHIST) e retornos; recuperações judiciais via CVM. Atenção: a média do CAR é POSITIVA (+73% em 1 ano, puxada por cauda direita), então vender o evento perde em média — uso mais sensato é como filtro de risco.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: CAR médio +73,01% em 1 ano (t=2,90); CAR mediano negativo em todas as janelas, chegando a -10,57%; só 45,8% dos eventos com CAR positivo (z=-4,78). Tercil superior de frequência de eventos 2020-2022: 5,0% entraram em recuperação judicial depois vs 0,0% no inferior; retorno mediano -5,0% vs +11,2%. Logit z=3,48.
- Período e out-of-sample: Separação temporal entre medição (2020-2022) e desfecho; sem OOS de estratégia.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não aplicável/não reportado (estudo de eventos).
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | B3 direto, fluxo/atenção de varejo |
| Replicabilidade | 4 | volume anormal é fácil de medir com COTAHIST; definição exata do evento só no PDF |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 2 | amostra curta (2020-2026), resultados de média e mediana em direções opostas |
| Custos e capacidade | 2 | short em ações com atenção alta costuma ter aluguel caro e risco de squeeze |

Score = 25×5/5 + 25×4/5 + 20×1/5 + 15×2/5 + 15×2/5 = **61**

## Riscos e pontos de atenção
Média positiva x mediana negativa: estratégia vendida tem cauda direita perigosa (squeezes). Período dominado pelo ciclo de varejo pós-2020. Só o resumo foi lido (PDF do SSRN segue inacessível); parâmetros (limiar de volume anormal, janelas) não verificados.

Fontes lidas:
- https://api.crossref.org/works/10.2139/ssrn.7456759 (resumo verbatim via Crossref (primária, só resumo))
- https://api.openalex.org/works/doi:10.2139/ssrn.7456759 (metadados via OpenAlex (sem resumo))

## Backtest
Status: não feito: exige série de atenção (Google Trends/buscas), não disponível aqui

