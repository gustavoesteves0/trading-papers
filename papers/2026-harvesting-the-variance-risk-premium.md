---
titulo: "Harvesting the Variance Risk Premium in Nuclear and Energy Equities: A Short-Put Portfolio Derisking Strategy"
autores: "Jilang Miao, Nonna Sorokina"
ano: 2026
link: https://arxiv.org/abs/2609.01183
id: "arXiv:2609.01183"
tipo: vol
mercado_original: "Opções de ações EUA (45 tickers nucleares/energia), 2000-2024"
aplicavel_brasil: parcial
score: 42
veredito: "ignorar"
data_analise: 2026-12-12
---

## Resumo da estratégia
No 1º pregão de cada mês, vende 1 put por ação (alvo delta 0,25 e 45 DTE; elegível DTE 35-55, |delta| 0,20-0,40, OI>10), cash-secured, pesos iguais. Sai no que vier primeiro: prêmio cai a 50% (take-profit), prêmio dobra (stop), |delta| chega a 0,50 (delta stop) ou DTE<=15. Filtro IV/RV (GARCH) piora o resultado.

## Como replicar no Brasil
Opções de ações líquidas da B3 (PETR4, VALE3, ITUB4, BBAS3, BOVA11 etc.); venda coberta de puts com caixa em CDI. Dados: COTAHIST traz opções (fechamento, bid/ask de fechamento, strike, vencimento), mas não delta/IV — calcular por Black-Scholes. Liquidez de puts de 45 dias fora do dinheiro na B3 é baixa para a maioria dos nomes (concentração em PETR4/VALE3/BOVA11 e vencimentos curtos).

## Lucratividade
- Sharpe original (como reportado no paper): EW put: Sharpe 0,98 (Tabela I, 2000-2024, 300 meses, marcado a mercado diário no mid, taxa livre de risco zero); inverse-vol put 0,99; threshold 1,1: 0,72; threshold 1,2: 0,49; benchmark ações EW 0,80. Variantes vizinhas: 0,80-0,98.
- Retorno anualizado original: EW put: 8,3% a.a., vol 8,5%, drawdown máx. 16,0% (ações EW: 15,5%, 19,5%, 46,1%). Pior ano 2008: -9,5% (ações -37,2%). 6.581 trades: 66% saem no take-profit, 16% no stop de prêmio, 16% no delta stop; taxa de acerto 68%.
- Período e out-of-sample: Não há: desenho escolhido na amostra inteira (autores admitem); universo de sobreviventes atuais (viés de sobrevivência e look-ahead).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,49
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Nenhum: preços no mid, antes de custos; caixa sem rendimento (Sharpe com rf=0, o que superestima pós-2022). Autores dizem que spreads reduziriam o retorno.
- Sharpe final usado no score: 0,49

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 2 | setor específico dos EUA; a ideia (short put sistemático com regras de saída) é portável |
| Replicabilidade | 3 | regras claras; na B3 faltam vencimentos de 45 dias líquidos em single stocks |
| Lucratividade esperada | 2 | Sharpe final 0,49. |
| Robustez | 2 | sem OOS, sobreviventes, parâmetros escolhidos na amostra |
| Custos e capacidade | 1 | mid-price e spreads de opção de single stock no Brasil são largos |

Score = 25×2/5 + 25×3/5 + 20×2/5 + 15×2/5 + 15×1/5 = **42**

## Riscos e pontos de atenção
Com CDI alto, o Sharpe em excesso ao caixa cai muito (o paper usa rf=0). Viés de sobrevivência no universo. Spread de opções na B3 pode consumir boa parte do prêmio. Cauda esquerda (gaps overnight não capturados pelos stops).

Fontes lidas:
- https://export.arxiv.org/pdf/2609.01183 (primária, PDF v2 baixado e lido com pdftotext (números vistos verbatim na Tabela I e no texto))

## Backtest
Status: não feito: opções de ações EUA; na B3 exigiria histórico de opções e vol implícita

