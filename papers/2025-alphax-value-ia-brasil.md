---
titulo: "AlphaX: An AI-Based Value Investing Strategy for the Brazilian Stock Market"
autores: "Paulo André Lima de Castro (ITA)"
ano: 2025
link: https://arxiv.org/abs/2508.13429
id: "arXiv:2508.13429"
tipo: carrego
mercado_original: Brasil (B3), ações
aplicavel_brasil: sim
score: 63
veredito: talvez
data_analise: 2026-12-12
---

## Resumo da estratégia
Universo de 36 ações da B3 (com pelo menos 5 anos de histórico, no índice principal, excluindo financeiras e setores muito endividados). Quatro indicadores fundamentalistas (rentabilidade, solvência, valuation, crescimento) com notas de 1 a 5. Um ensemble de regressão (random forest + regressão à média) estima o retorno esperado. Mantém as ações acima da mediana e compra as até 4 melhores com peso igual; se nenhuma se qualifica, vai para Tesouro Selic. Saída por barreira tripla: take-profit, stop de 10% e vencimento no próximo balanço. Rebalanceamento trimestral, long-only.

## Como replicar no Brasil
- Instrumentos na B3: ações à vista e Tesouro Selic.
- Dados necessários e onde conseguir: demonstrações trimestrais (CVM/ITR-DFP, Economatica) com defasagem de 2 meses, como no paper; preços diários (COTAHIST).
- O que **não** é replicável: os detalhes do ensemble (hiperparâmetros, multiplicadores usados) não estão totalmente especificados; será preciso adivinhar parte.

## Lucratividade
- Sharpe original (como reportado no paper): 0,98 anualizado (Tabela III); Sortino 1,51. PSR(0) de 97,4%, mas PSR(0,1) de só 11,6%.
- Retorno anualizado original: CAGR de 16,9% (total de 97,9%) contra Ibovespa 3,6%, Selic 6,2% e NIbov 13,3% no mesmo período. Drawdown máximo de -20,8%.
- Período e out-of-sample: fev/2021 a mai/2025 (18 trimestres), backtest único, sem divisão treino/teste descrita.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,49
- Ajuste extra por custos Brasil (se houver) e motivo: -0,05 (ajuste subjetivo). O paper não modela custos nem slippage e executa no preço médio do dia; com giro trimestral em ações do Ibovespa, o custo é baixo, mas não zero.
- Sharpe final usado no score: 0,44

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | Ações B3 direto. |
| Replicabilidade | 3 | Dados públicos e regras gerais claras; detalhes do modelo de ML incompletos. |
| Lucratividade esperada | 2 | Sharpe final entre 0,3 e 0,5. |
| Robustez | 1 | Só 4,3 anos, carteira de até 4 ações, universo atual projetado para trás (viés de sobrevivência admitido pelo autor), sem OOS. |
| Custos e capacidade | 4 | Long-only, trimestral, nomes líquidos. |

Score = 25×5/5 + 25×3/5 + 20×2/5 + 15×1/5 + 15×4/5 = **63**

## Riscos e pontos de atenção
Amostra muito curta e carteira concentrada: o Sharpe de 0,98 pode ser sorte (PSR cai para 11,6% contra um Sharpe de referência de 0,1). Bom candidato a backtest longo (2010+) com o filtro fundamentalista simples, sem a parte de ML, para ver se o efeito é dos fundamentos ou do período. Entrou mesmo sendo de ago/2025 (fora da janela de 12 meses), por pedido do Gustavo de não descartar por idade na primeira busca.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
