---
titulo: "Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability"
autores: "Asef Yılkı (Marmara University)"
ano: 2026
link: https://arxiv.org/abs/2606.29290
id: "arXiv:2606.29290"
tipo: valor-relativo
mercado_original: US equities (255 firmas do S&P 500)
aplicavel_brasil: não
score: 39
veredito: ignorar
data_analise: 2026-12-12
---

## Resumo da estratégia
Embeddings FinBERT da seção MD&A dos 10-K, 5º componente principal propagado por grafo de cadeia de suprimentos. Long-short por quintil, equal-weighted, rebalanceamento mensal.

## Como replicar no Brasil
- Instrumentos na B3: Ações B3.
- Dados necessários e onde conseguir: Exigiria texto de relatórios (Formulário de Referência/CVM) e grafo de fornecedores-clientes, que não existe pronto para o Brasil.
- O que **não** é replicável: O grafo de cadeia de suprimentos e o universo amplo.

## Lucratividade
- Sharpe original (como reportado no paper): 0,86 bruto; 0,67 líquido com 20 bps round-trip
- Retorno anualizado original: 10,9% a.a.; alfa FF5 de 7,27% a.a. (t = 2,30); drawdown máximo -16,9%.
- Período e out-of-sample: 2011 ou 2013 a 2025 (o paper é inconsistente); OOS com partições em 2018 e 2020.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,43
- Ajuste extra por custos Brasil (se houver) e motivo: -0,19. Diferença bruto-líquido do próprio paper (0,86 - 0,67).
- Sharpe final usado no score: 0,24

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | Equities EUA. |
| Replicabilidade | 1 | Dados de cadeia de suprimentos inexistentes para B3. |
| Lucratividade esperada | 1 | Sharpe final abaixo de 0,3. |
| Robustez | 2 | Inconsistências internas (direção da carteira, período). |
| Custos e capacidade | 3 | Mensal, large caps. |

Score = 25×3/5 + 25×1/5 + 20×1/5 + 15×2/5 + 15×3/5 = **39**

## Riscos e pontos de atenção
Amostra pequena (255 firmas), direção do sinal inconsistente no texto.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
