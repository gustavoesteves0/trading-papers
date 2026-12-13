# trading-papers

Pipeline semanal que busca papers acadêmicos, transforma cada um em uma ideia de trade sistemático e ranqueia, com foco em **equities Brasil**.

- `RUBRIC.md`: como o score é calculado
- `PIPELINE.md`: o que a rodada semanal faz
- `papers/`: uma ficha por paper
- `weekly/`: resumo de cada rodada
- `backtests/`: replicações com dados públicos
- `inbox/`: PDFs baixados manualmente para o pipeline processar

## Ranking

| # | Paper | Tipo | Mercado | Sharpe original | Sharpe c/ desconto | Score | Veredito | Backtest |
|---|---|---|---|---|---|---|---|---|
| 1 | [Return Decomposition of Hybrid Strategies in the Brazilian Market: Evidence of Genuine Alpha and Factor Exposure](papers/2026-hibrida-fundamentalista-sma-brasil.md) | direcional | Brasil (B3), ações | 0,44 | 0,22 | 64 | talvez | não feito |
| 2 | [AlphaX: An AI-Based Value Investing Strategy for the Brazilian Stock Market](papers/2025-alphax-value-ia-brasil.md) | carrego | Brasil (B3), ações | 0,98 | 0,44 | 63 | talvez | não feito |
| 3 | [A Unified Framework for Anomalies Based on Daily Returns](papers/2026-drif-anomalias-retornos-diarios.md) | valor-relativo | US equities | 1,23 | 0,41 | 61 | talvez | não feito |
| 4 | [Does the betting against beta strategy work in Latin American equity markets? (resultado nulo)](papers/2026-bab-america-latina.md) | valor-relativo | Equities Brasil, Chile, México e Peru | 0,042 mensal (≈0,15 a.a.) | 0,07 | 61 | talvez | não feito |
| 5 | [Factor Investing in Emerging Markets: From Multi-Factor Industry Portfolios to a Market-Neutral Alpha Strategy](papers/2026-fatores-emergentes-market-neutral.md) | valor-relativo | Equities emergentes (MSCI EM) | 0,83 | 0,26 | 57 | talvez | não feito |
| 6 | [Lottery-type stocks in Brazil: Evidence from a survivorship-bias-corrected universe](papers/2026-lottery-stocks-brasil.md) | valor-relativo | Brasil (B3), ações | n.r. | não reportado | 56 | talvez | não feito |
| 7 | [Short-Term Reversal Persists Globally - If Properly Measured](papers/2026-reversao-curto-prazo-ajustada-industria.md) | valor-relativo | Ações de 64 países | 0,74 | 0,17 | 54 | talvez | não feito |
| 8 | [From Breakouts and Momentum to Short-Term Reversal: Sequential Strategy Development and Out-of-Sample Validation in U.S. Mid-Cap Equities](papers/2026-reversal5-midcap-eua.md) | direcional | US mid caps (S&P 400) | n.r. | não reportado | 46 | ignorar | não feito |
| 9 | [Beyond Prompting: Autonomous Factor Investing via Agentic AI](papers/2026-fatores-agenticos-llm.md) | valor-relativo | US equities | 2,75 | 0,38 | 42 | ignorar | não feito |
| 10 | [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/2026-sinais-textuais-cadeia-suprimentos.md) | valor-relativo | US equities (255 firmas do S&P 500) | 0,86 | 0,24 | 39 | ignorar | não feito |
| 11 | [The Cross-Section of Stock Returns and AI Exposure](papers/2026-exposicao-ia-cross-section.md) | valor-relativo | US equities | n.r. | não reportado | 38 | ignorar | não feito |

*Última rodada: 2026-12-12. "n.r." = não reportado no paper.*

O Sharpe original é o reportado no paper. O Sharpe com desconto aplica o haircut definido em `RUBRIC.md` e eventuais custos Brasil; é ele que entra no score.
