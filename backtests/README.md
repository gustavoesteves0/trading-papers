# Backtests na B3

Como os testes foram feitos (dados, execução, custos, cenários e limitações): [`METODOLOGIA.md`](METODOLOGIA.md).

Amostra de 2002 a dez/2026, com o universo dos 100 papéis mais líquidos (exceto onde indicado). Long-short com R$ 50 mi por ponta em valores de hoje. "Bruto (paper-like)" executa no mesmo fechamento que gerou o sinal, como a maioria dos papers. "Executável" executa no fechamento seguinte. **Líquido** = executável menos tarifas B3 + corretagem (3,575 bps), spread, impacto e aluguel (a ponta vendida paga, a comprada é doada e recebe).

| Estratégia | Sharpe bruto (paper-like) | Sharpe bruto (executável) | **Sharpe líquido** | Líquido 2010+ | Líquido 2022+ | Líquido c/ R$ 10 mi | Giro a.a. | Custo + aluguel a.a. |
|---|---|---|---|---|---|---|---|---|
| [Momentum com escala de vol e chave de bear market (SSRN 7763939)](momentum-vol-gerenciado/resultado.md) | 0,90 | 0,88 | **0,44** | 0,66 | 0,57 | 0,56 | 7,19x | 5,2% |
| [Turn-of-the-month no BOVA11 (CDI fora da janela)](turn-of-the-month/resultado.md) | 0,39 | 0,39 | **0,26** | n/d | -0,11 | n/d | 24,47x | 1,4% |
| [Momentum 12-1 clássico (quintis)](momentum-12-1/resultado.md) | 0,57 | 0,51 | **-0,01** | 0,52 | 0,36 | 0,14 | 13,95x | 13,1% |
| [Volatilidade do gap de abertura (RBE 2026 / BCB WP 644)](gap-abertura/resultado.md) | -0,06 | -0,08 | **-0,18** | -0,31 | -0,74 | -0,15 | 2,47x | 1,8% |
| [Ordenação por retorno overnight de 12 meses (Lou, Polk e Skouras 2019)](overnight-12m/resultado.md) | 0,03 | 0,03 | **-0,46** | -0,14 | -0,77 | -0,32 | 10,19x | 9,3% |
| [Betting against beta (Balbuena e Roquete 2026)](bab/resultado.md) | -0,20 | -0,21 | **-0,74** | -0,38 | 0,10 | -0,58 | 7,20x | 12,4% |
| [Pares cointegrados (Caldeira e Moura 2013)](pares-cointegrados/resultado.md) | 0,22 | 0,03 | **-0,91** | -0,87 | -1,14 | -0,70 | 23,08x | 9,2% |
| [MAX: vende quem teve a maior alta diária do mês (RBFin 2022)](max-retorno-extremo/resultado.md) | 0,09 | 0,04 | **-0,91** | -0,36 | 0,16 | -0,66 | 30,05x | 25,3% |
| [MIN: compra o quartil com a pior queda diária no mês, vende o de menor queda (RBFin 2022)](min-retorno-extremo/resultado.md) | -0,30 | -0,30 | **-1,34** | -0,95 | -1,05 | -1,08 | 29,79x | 25,0% |
| [Reversão de curto prazo mensal (quintis, 21 dias, ajustada ao mercado)](reversao-mensal/resultado.md) | -0,24 | -0,23 | **-1,41** | -1,00 | -0,35 | -1,10 | 38,11x | 33,9% |
| [Ações-loteria LSCORE (Barros 2026)](loteria-lscore/resultado.md) | 0,34 | 0,32 | **-1,65** | -1,70 | -0,38 | -1,21 | 32,02x | 57,3% |
| [Reversão de curto prazo semanal (quintis, 5 dias)](reversao-semanal/resultado.md) | 0,80 | 0,58 | **-3,81** | -3,21 | -2,71 | -2,93 | 163,74x | 143,0% |
| [Reversão diária / provisão de liquidez (Larisch 2021; Nagel 2012)](reversao-diaria-liquidez/resultado.md) | 0,59 | 1,10 | **-6,31** | -3,97 | -3,34 | -4,92 | 144,99x | 95,6% |

Turn-of-the-month: long-only em BOVA11 desde 2009, com Sharpe sobre o excesso de CDI.

Para refazer: `python3 backtests/lib/cotahist.py <zips> <parquet>`, depois `backtests/lib/panel.py`, `backtests/lib/rodar_todos.py` e `backtests/lib/rodar_pares.py`. Os dados brutos ficam fora do repo.
