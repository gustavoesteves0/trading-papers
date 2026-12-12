---
titulo: "Return Decomposition of Hybrid Strategies in the Brazilian Market: Evidence of Genuine Alpha and Factor Exposure"
autores: "Francisco Robson do Nascimento de Freitas, Felipe Macedo Zumba, Lucio Marassi, Jian Vingthor Souza Luna de Azevedo (UFRN)"
ano: 2026
link: https://arxiv.org/abs/2611.06919
id: "arXiv:2611.06919"
tipo: direcional
mercado_original: Brasil (B3), ações
aplicavel_brasil: sim
score: 64
veredito: talvez
data_analise: 2026-12-12
---

## Resumo da estratégia
Filtro fundamentalista aplicado uma única vez no início (P/L <= 15, ROE > 15%, margem líquida > 15%, liquidez corrente >= 1, P/VPA entre 0,5 e 1,5) seleciona 13 ações da B3, sem rebalanceamento. Em cada ação, timing por cruzamento de médias SMA(9)/SMA(46): compra no cruzamento para cima, sai no cruzamento para baixo, sem stop. Long-only implícito. Amostra jan/2000 a dez/2025 (300 meses).

## Como replicar no Brasil
- Instrumentos na B3: As próprias ações à vista da B3; sem necessidade de aluguel (long-only).
- Dados necessários e onde conseguir: Preços diários (COTAHIST da B3, gratuito) e fundamentos (CVM/DFP, Economatica). Fatores SMB/HML do NEFIN.
- O que **não** é replicável: Não está claro em que data os fundamentos do filtro foram medidos. Se for com dados atuais, há viés de look-ahead e de sobrevivência: a carteira de 13 nomes não seria conhecida em 2000.

## Lucratividade
- Sharpe original (como reportado no paper): 0,443 (carteira híbrida agregada; o paper chama de "descritivo" no texto e de "anualizado" na nota da Tabela 05). Ibovespa: 0,039 no texto e 0,136 na Tabela 04 (inconsistência do próprio paper). Teste Jobson-Korkie Z = 1,427, p = 0,154 (diferença não significativa).
- Retorno anualizado original: não reportado (lucro líquido médio de R$ 10,23 mi por ativo sobre R$ 1 mi em 25 anos, contra R$ 8,01 mi do Ibovespa). Alfa CAPM 1,18%/mês (t = 2,41); FF3 1,11%/mês (t = 2,78); Carhart 0,98%/mês (t = 2,61).
- Período e out-of-sample: jan/2000 a dez/2025. Sem out-of-sample; robustez com outros pares de SMA (5-20, 12-26, 20-50) e subperíodos, todos dentro da amostra.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,22
- Ajuste extra por custos Brasil (se houver) e motivo: Nenhum. Long-only, poucas operações por ativo, ações relativamente líquidas; o custo de corretagem é pequeno frente ao desconto já aplicado. Observação: o texto diz que custos não foram incluídos e a nota da Tabela 02 diz que foram.
- Sharpe final usado no score: 0,22

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Ações B3 direto. |
| Replicabilidade | 4 | Regras explícitas e dados públicos; fácil de codar. |
| Lucratividade esperada | 1 | Sharpe após haircut abaixo de 0,3. |
| Robustez | 1 | Sem OOS, possível look-ahead na seleção dos 13 nomes, Sharpe não difere do Ibovespa estatisticamente. |
| Custos e capacidade | 4 | Long-only, baixo giro, sem aluguel. |

Score = 25×5/5 + 25×4/5 + 20×1/5 + 15×1/5 + 15×4/5 = **64**

## Riscos e pontos de atenção
Look-ahead/sobrevivência na escolha dos 13 nomes é o ponto central: o alfa de ~1%/mês pode vir daí. Drawdown médio por ativo de 25,49% (pior: CEBR3, 73,98%). Vale replicar com o filtro aplicado em tempo real (rebalanceamento anual com fundamentos defasados).

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
