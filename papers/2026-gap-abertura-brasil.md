---
titulo: "A note on stocks opening price gaps for Brazil (versão WP: Is the Risk of the Opening Price Gap Priced?, BCB WP 644)"
autores: "Gustavo Silva Araujo, Cláudio Henrique da Silveira Barbedo, Hugo Araujo Costa, Aziz Baruque"
ano: 2026
link: https://periodicos.fgv.br/rbe/article/view/94803
id: "doi:10.5935/0034-7140.e022026"
tipo: valor-relativo
mercado_original: "Ações Brasil (constituintes do Ibovespa)"
aplicavel_brasil: sim
score: 62
veredito: "ignorar (reprovada no backtest)"
data_analise: 2026-12-12
---

## Resumo da estratégia
Sinal: desvio-padrão do gap de abertura (retorno fechamento->abertura do dia seguinte) nos 248 pregões anteriores. Universo: ações do Ibovespa no fim do ano anterior (só a classe mais líquida por empresa). Compra o tercil de maior volatilidade de gap e vende o tercil de menor, valores iguais em R$ (dollar-neutral). Rebalanceamento anual, retornos diários, carteira long-short 2001-2024.

## Como replicar no Brasil
Ações à vista + aluguel para a ponta vendida (ou hedge parcial com WIN/BOVA11, já que a correlação com o Ibovespa é 0,35). Dados: abertura/fechamento ajustados (COTAHIST + ajustes de proventos da B3/CVM) e composição histórica do Ibovespa (B3). Não replicável sem custo: aluguel de nomes de baixa volatilidade de gap geralmente barato, mas o paper não modela custos nem aluguel.

## Lucratividade
- Sharpe original (como reportado no paper): não reportado (paper só traz alfa diário e retornos anuais). Cálculo nosso, NÃO reportado: média/desvio dos 24 retornos anuais da Tabela = 15,08/22,64 ≈ 0,67 (bruto, sem custos, sem descontar CDI)
- Retorno anualizado original: Retorno médio anual 13,16% (L&S, bruto). Alfa diário CAPM 0,049% (t=6,27), FF3 0,049% (t=6,28), FF estendido c/ WML e IML 0,051% (t=6,13); alfa anualizado 13,11%-13,60% (texto). Beta de mercado 0,141. Retornos anuais negativos em 2002-2008 (média 2001-2008 = -5,6%, cálculo nosso) e positivos em todos os anos 2009-2024 (média 25,4%, cálculo nosso).
- Período e out-of-sample: Sem OOS formal; sinal é ex-ante (formado com dados do ano anterior). Amostra 2001-2024, 5.946 dias.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Substituído pelo backtest na B3 com todos os custos (ver abaixo): Sharpe líquido -0,36. O score usa o menor entre o Sharpe do paper com haircut e o líquido medido na B3.
- Sharpe final usado no score: -0,36

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | ações Brasil direto, Ibovespa |
| Replicabilidade | 5 | só precisa de abertura/fechamento diários e composição do índice; regra explícita |
| Lucratividade esperada | 0 | Sharpe final -0,36 (negativo no backtest: nota 0). |
| Robustez | 1 | alfa robusto a modelos, mas sem OOS e com quebra de regime (negativo 2002-2008, positivo 2009-2024) Backtest B3: Sharpe líquido -0,36. |
| Custos e capacidade | 3 | giro anual baixo, universo líquido; aluguel na ponta curta é o principal custo Custo + aluguel medidos na B3: 4,87% a.a. |

Score = 25×5/5 + 25×5/5 + 20×0/5 + 15×1/5 + 15×3/5 = **62**

## Riscos e pontos de atenção
Mudança de regime: o resultado vem todo de 2009-2024; antes disso a estratégia perdeu dinheiro. Long de alta volatilidade de gap = exposição a small/high-beta dentro do Ibovespa e a eventos (resultados, notícias overnight). Paper sem custos nem aluguel; inconsistência de tabelas (legenda de significância e início em 2000 vs 2001). Sem Sharpe reportado.

Fontes lidas:
- https://periodicos.fgv.br/rbe/article/download/94803/90806/227798 (primária (PDF RBE) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://www.bcb.gov.br/content/publicacoes/WorkingPaperSeries/WP644.pdf (primária (PDF BCB WP644) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://api.openalex.org/works/doi:10.5935/0034-7140.e022026 (resumo verbatim via OpenAlex)

## Backtest
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/gap-abertura`](../backtests/gap-abertura/resultado.md): Sharpe bruto -0,06 (mesmo fechamento) / -0,08 (executando no dia seguinte); **líquido -0,36** (2002+), -0,47 (2010+), -0,88 (2022+); com capital de R$ 10 mi: -0,33.
Status: replicado com dados públicos (COTAHIST + Yahoo + BCB)
- [`backtests/gap-abertura`](../backtests/gap-abertura/resultado.md): Sharpe bruto -0,06 (mesmo fechamento) / -0,08 (executando no dia seguinte); **líquido -0,36** (2002+), -0,47 (2010+), -0,88 (2022+); com capital de R$ 10 mi: -0,33.

**Não replicamos o resultado do paper.** O paper reporta cerca de +25% a.a. em 2009-2024 com todos os anos positivos. Aqui, mesmo bruto e executando no mesmo fechamento, o Sharpe ficou perto de zero, tanto com buy-and-hold anual quanto com rebalanceamento diário, com todos os tickers ou só com os que têm proventos do Yahoo. Hipóteses para a diferença:
1. O paper usa a composição histórica do Ibovespa; aqui o universo é o top 100 por liquidez.
2. A definição exata do gap (com ou sem ajuste de proventos) pode ser outra.
3. Antes de 2015 os proventos estão incompletos.

Vale ler o PDF antes de descartar de vez.
