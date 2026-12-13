# trading-papers

Pipeline semanal que busca papers acadêmicos, transforma cada um em uma ideia de trade sistemático e ranqueia, com foco em **equities Brasil**.

- `RUBRIC.md`: como o score é calculado
- `PIPELINE.md`: o que a rodada semanal faz
- `papers/`: uma ficha por paper
- `weekly/`: resumo de cada rodada
- `backtests/`: replicações com dados públicos
- `inbox/`: PDFs baixados manualmente para o pipeline processar

## Ranking

| # | Paper | Tipo | Mercado | Sharpe original | Sharpe c/ desconto | Score | Veredito | Backtest B3 |
|---|---|---|---|---|---|---|---|---|
| 1 | [Market Intraday Momentum (WP: Intraday Momentum: The First Half-Hour Return Predicts the Last Half-Hour Return)](papers/2018-market-intraday-momentum-wp-intraday.md) | direcional | SPY (S&P 500 ETF), 1993-2013; outros ETFs incl. EEM e VWO; futuros FTSE/EuroStoxx | 1,08 | 0,54 | 74 | focar | não feito |
| 2 | [Intraday time series momentum: Global evidence and links to market characteristics](papers/2021-intraday-time-series-momentum-global.md) | direcional | Índices de 16 mercados desenvolvidos (MSCI), dados intradiários até 2017 | 1,12 | 0,56 | 74 | focar | não feito |
| 3 | ['Beat the Market' Revisited: An Independent Replication and Statistical Audit of an Intraday Momentum Strategy](papers/2026-beat-the-market-revisited-an.md) | direcional | SPY, dados de 1 minuto 2000-2026 | 1,317 | 0,66 | 71 | focar | não feito |
| 4 | [Return-enhancing strategies with international ETFs: Exploiting the turn-of-the-month effect](papers/2023-turn-of-the-month-etfs.md) | direcional | 9 ETFs de países (iShares), incl. EWZ (Brasil) | n.r. | 0,26 | 67 | talvez | [líquido 0,26](backtests/turn-of-the-month/resultado.md) |
| 5 | [Value & Growth Investing and PEAD in Brazil](papers/2016-value-growth-investing-and-pead.md) | event-driven | Ações Brasil (Bovespa), dez/2001-nov/2011 | n.r. | n.r. | 64 | talvez | não feito |
| 6 | [Return Decomposition of Hybrid Strategies in the Brazilian Market: Evidence of Genuine Alpha and Factor Exposure](papers/2026-hibrida-fundamentalista-sma-brasil.md) | direcional | Brasil (B3), ações | 0,443 | 0,22 | 64 | talvez | não feito |
| 7 | [AlphaX: An AI-Based Value Investing Strategy for the Brazilian Stock Market](papers/2025-alphax-value-ia-brasil.md) | carrego | Brasil (B3), ações | 0,98 | 0,44 | 63 | talvez | não feito |
| 8 | [Index-tracking rigidity and arbitrage opportunities in MSCI index reconstitutions](papers/2025-indextracking-rigidity-and-arbitrage-opportunities.md) | event-driven | Reconstituições MSCI em 56 mercados, 2006-2023 (inclui emergentes; Brasil não destacado) | n.r. | n.r. | 62 | talvez | não feito |
| 9 | [Six Remixed Anomalies, One Frozen Test: Volatility-Managed Momentum with a Bear-Market Switch Survives; the Turn of the Month Does Not](papers/2026-momentum-vol-gerenciado.md) | valor-relativo | EUA (fator momentum e mercado), 2000-2026 | 0,56 | 0,28 | 62 | talvez | [líquido 0,44](backtests/momentum-vol-gerenciado/resultado.md) |
| 10 | [Does Investor Attention Precede Adverse Outcomes? Evidence from the Brazilian Stock Market](papers/2026-does-investor-attention-precede-adverse.md) | event-driven | Ações Brasil (todo o mercado à vista B3, 232 ações) | n.r. | n.r. | 61 | talvez | não feito |
| 11 | [A Unified Framework for Anomalies Based on Daily Returns](papers/2026-drif-anomalias-retornos-diarios.md) | valor-relativo | US equities | 1,23 | 0,41 | 61 | talvez | não feito |
| 12 | [Out-of-Sample Evaluation of an Intraday Momentum Strategy for the S&P 500 ETF (SPY)](papers/2026-outofsample-evaluation-of-an-intraday.md) | direcional | SPY, dados de 1 minuto (IQFeed) | 1,34 | 0,20 | 60 | talvez | não feito |
| 13 | [The Variance Risk Premium in NIFTY Index Options: Smaller than It Looks, Priced in the Wings, and Paid for Tail Risk](papers/2026-the-variance-risk-premium-in.md) | vol | Opções do índice NIFTY 50 (Índia), 2008-2026; semanais 2020-2026 | n.r. | n.r. | 59 | talvez | não feito |
| 14 | [Factor Investing in Emerging Markets: From Multi-Factor Industry Portfolios to a Market-Neutral Alpha Strategy](papers/2026-fatores-emergentes-market-neutral.md) | valor-relativo | Equities emergentes (MSCI EM) | 0,828 | 0,26 | 57 | talvez | não feito |
| 15 | [Behavior of stock prices due to the lock-up period expiration in IPOs and follow-ons](papers/2021-behavior-of-stock-prices-due.md) | event-driven | Ações Brasil (313 ofertas: 157 IPOs e 156 follow-ons, 2004-2019) | n.r. | n.r. | 56 | talvez | não feito |
| 16 | [Identificando sinais esparsos para o Ibovespa](papers/2026-identificando-sinais-esparsos-para-o.md) | direcional | Índice Ibovespa intradiário (sinal a partir das ~60 ações componentes) | n.r. | n.r. | 50 | talvez | não feito |
| 17 | [Sectoral Intramonth Momentum Cycle: Exploiting Turn-of-the-Month Patterns in Sector ETF Strategies](papers/2026-sectoral-intramonth-momentum-cycle-exploiting.md) | valor-relativo | 9 Select Sector SPDR ETFs (EUA), dez/1998-jun/2026 | 5,99 | 0,28 | 49 | ignorar | não feito |
| 18 | [From Breakouts and Momentum to Short-Term Reversal: Sequential Strategy Development and Out-of-Sample Validation in U.S. Mid-Cap Equities](papers/2026-reversal5-midcap-eua.md) | direcional | US mid caps (S&P 400) | n.r. | n.r. | 46 | ignorar | não feito |
| 19 | [Beyond Prompting: Autonomous Factor Investing via Agentic AI](papers/2026-fatores-agenticos-llm.md) | valor-relativo | US equities | 2,75 | 0,38 | 42 | ignorar | não feito |
| 20 | [Harvesting the Variance Risk Premium in Nuclear and Energy Equities: A Short-Put Portfolio Derisking Strategy](papers/2026-harvesting-the-variance-risk-premium.md) | vol | Opções de ações EUA (45 tickers nucleares/energia), 2000-2024 | 0,98 | 0,49 | 42 | ignorar | não feito |
| 21 | [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/2026-sinais-textuais-cadeia-suprimentos.md) | valor-relativo | US equities (255 firmas do S&P 500) | 0,86 | 0,24 | 39 | ignorar | não feito |
| 22 | [The Cross-Section of Stock Returns and AI Exposure](papers/2026-exposicao-ia-cross-section.md) | valor-relativo | US equities | n.r. | n.r. | 38 | ignorar | não feito |

### Reprovadas no backtest da B3

Estratégias cujo Sharpe líquido na B3 (com custos e aluguel, ver [`backtests/METODOLOGIA.md`](backtests/METODOLOGIA.md)) ficou negativo. O veredito vira "ignorar" independentemente do score.

| # | Paper | Tipo | Mercado | Sharpe original | Sharpe c/ desconto | Score | Veredito | Backtest B3 |
|---|---|---|---|---|---|---|---|---|
| 1 | [A note on stocks opening price gaps for Brazil (versão WP: Is the Risk of the Opening Price Gap Priced?, BCB WP 644)](papers/2026-gap-abertura-brasil.md) | valor-relativo | Ações Brasil (constituintes do Ibovespa) | n.r. | -0,18 | 65 | ignorar (reprovada no backtest) | [líquido -0,18](backtests/gap-abertura/resultado.md) |
| 2 | [Selection of a Portfolio of Pairs Based on Cointegration: A Statistical Arbitrage Strategy](papers/2013-selection-of-a-portfolio-of.md) | valor-relativo | Ações Brasil (50 maiores pesos do Ibovespa) | 1,34 | -0,91 | 59 | ignorar (reprovada no backtest) | [líquido -0,91](backtests/pares-cointegrados/resultado.md) |
| 3 | [Evaporating Liquidity in Brazil (dissertação de mestrado, PUC-Rio)](papers/2021-evaporating-liquidity-brasil.md) | valor-relativo | Ações Brasil (~320 ações ON/PN/UNIT da B3) | 0,93 | -6,31 | 56 | ignorar (reprovada no backtest) | [líquido -6,31](backtests/reversao-diaria-liquidez/resultado.md) |
| 4 | [Can extreme returns predict the cross-section of expected returns in the Brazilian market?](papers/2022-retornos-extremos-brasil.md) | valor-relativo | Ações Brasil (553 empresas B3, 2001-2018) | n.r. | -1,34 | 56 | ignorar (reprovada no backtest) | [líquido -1,34](backtests/min-retorno-extremo/resultado.md) |
| 5 | [Daily Momentum and New Investors in an Emerging Stock Market (versão AEA 2025: ... in Emerging Stock Markets)](papers/2023-daily-momentum-novos-investidores.md) | valor-relativo | China (principal) + painel internacional DataStream incl. BRASIL | n.r. | -6,31 | 56 | ignorar (reprovada no backtest) | [líquido -6,31](backtests/reversao-diaria-liquidez/resultado.md) |
| 6 | [Does the betting against beta strategy work in Latin American equity markets? Evidence from Brazil, Chile, Mexico, and Peru](papers/2026-bab-america-latina.md) | valor-relativo | Equities Brasil, Chile, México e Peru | 0,042 | -0,74 | 51 | ignorar (reprovada no backtest) | [líquido -0,74](backtests/bab/resultado.md) |
| 7 | [A Tug of War: Overnight Versus Intraday Expected Returns](papers/2019-tug-of-war-overnight.md) | valor-relativo | Ações EUA 1993-2013 (sem microcaps); 22 futuros de índice; 9 mercados não-EUA no apêndice | 0,77 | -0,46 | 49 | ignorar (reprovada no backtest) | [líquido -0,46](backtests/overnight-12m/resultado.md) |
| 8 | [Lottery-type stocks in Brazil: Evidence from a survivorship-bias-corrected universe](papers/2026-lottery-stocks-brasil.md) | valor-relativo | Brasil (B3), ações | n.r. | -1,65 | 46 | ignorar (reprovada no backtest) | [líquido -1,65](backtests/loteria-lscore/resultado.md) |
| 9 | [Short-Term Reversal Persists Globally - If Properly Measured](papers/2026-reversao-curto-prazo-ajustada-industria.md) | valor-relativo | Ações de 64 países | 0,74 | -1,41 | 41 | ignorar (reprovada no backtest) | [líquido -1,41](backtests/reversao-mensal/resultado.md) |

*Última rodada: 2026-12-12. "n.r." = não reportado no paper.*

O Sharpe original é o reportado no paper. O Sharpe com desconto aplica o haircut definido em `RUBRIC.md` e eventuais custos Brasil; é ele que entra no score.
