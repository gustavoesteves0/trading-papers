---
titulo: "A Unified Framework for Anomalies Based on Daily Returns"
autores: "Nusret Cakici, Christian Fieberg, Gabor Neszveda, Robert J. Bianchi, Adam Zaremba"
ano: 2026
link: https://doi.org/10.2139/ssrn.6005614
id: "SSRN 6005614"
tipo: valor-relativo
mercado_original: US equities
aplicavel_brasil: parcial
score: 61
veredito: talvez
data_analise: 2026-12-12
---

## Resumo da estratégia
Elastic net prevê o retorno do mês seguinte a partir da distribuição dos últimos 21 retornos diários (vetor cronológico + vetor ordenado), reestimado anualmente com dados desde o início. Fator DRIF: long no decil de maior retorno esperado, short no de menor, value-weighted, rebalanceamento mensal. Ações dos EUA de 1937 a 2024, excluindo preço < US$ 5 e o 1% menor por valor de mercado da NYSE.

## Como replicar no Brasil
- Instrumentos na B3: Ações à vista da B3; perna vendida via aluguel ou, de forma parcial, hedge com BOVA11/minicontrato de índice.
- Dados necessários e onde conseguir: Só preços diários: COTAHIST da B3 (público). Fácil de montar.
- O que **não** é replicável: Long-short por decil no universo líquido da B3 (~100-150 nomes) fica concentrado; short limitado ao que tem aluguel barato.

## Lucratividade
- Sharpe original (como reportado no paper): 1,23 (DRIF elastic net, value-weighted, bruto). FONTE SECUNDÁRIA: resumo da CXO Advisory. O resumo do SSRN (postado em 07/01/2026, revisado em 04/05/2026) foi lido e confirma o sinal e os autores, mas não traz números; o PDF ainda não foi lido.
- Retorno anualizado original: 1,57%/mês bruto em média (mesma fonte secundária); cerca de 1%/mês em 2000-2024 segundo a descrição da página.
- Período e out-of-sample: 1937 a 2024. Reestimação anual com janela expansiva (pseudo-OOS). Teste fora dos EUA: não reportado no material lido.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,61
- Ajuste extra por custos Brasil (se houver) e motivo: -0,20. Ajuste subjetivo de -0,20: sinal de horizonte de um mês com giro alto, resultado bruto de custos, e na B3 o aluguel da perna vendida e o spread de mid/small caps pesam mais que nos EUA.
- Sharpe final usado no score: 0,41

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | Equities EUA, facilmente portável (só preços diários). |
| Replicabilidade | 4 | Dados triviais na B3; elastic net é codável sem adivinhar. |
| Lucratividade esperada | 2 | Sharpe final entre 0,3 e 0,5. |
| Robustez | 4 | 88 anos de amostra, reestimação expansiva; falta confirmar resultados internacionais. |
| Custos e capacidade | 2 | Giro mensal alto, short via aluguel. |

Score = 25×3/5 + 25×4/5 + 20×2/5 + 15×4/5 + 15×2/5 = **61**

## Riscos e pontos de atenção
Números vêm de resumo secundário: confirmar no PDF antes de usar. Sinal de curto prazo costuma ser o mais afetado por custos.

## Backtest
Status: não feito (a rede deste ambiente bloqueia o download de dados da B3; nenhum resultado foi simulado)
