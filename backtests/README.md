# Backtests na B3

Como os testes foram feitos (dados, execução, custos, cenários e limitações): [`METODOLOGIA.md`](METODOLOGIA.md).

Amostra de 2002 a dez/2026, com o universo dos 100 papéis mais líquidos (exceto onde indicado). Long-short com R$ 50 mi por ponta em valores de hoje. "Bruto (paper-like)" executa no mesmo fechamento que gerou o sinal, como a maioria dos papers. "Executável" executa no fechamento seguinte. **Líquido** = executável menos taxas, spread, impacto e aluguel.

| Estratégia | Sharpe bruto (paper-like) | Sharpe bruto (executável) | **Sharpe líquido** | Líquido 2010+ | Líquido 2022+ | Líquido c/ R$ 10 mi | Giro a.a. | Custo + aluguel a.a. |
|---|---|---|---|---|---|---|---|---|
| [Momentum com escala de vol e chave de bear market (SSRN 7763939)](momentum-vol-gerenciado/resultado.md) | 0,90 | 0,88 | **0,34** | 0,58 | 0,52 | 0,47 | 7,19x | 6,3% |
| [Turn-of-the-month no BOVA11 (CDI fora da janela)](turn-of-the-month/resultado.md) | 0,39 | 0,39 | **0,23** | n/d | -0,15 | n/d | 24,47x | 1,7% |
| [Momentum 12-1 clássico (quintis)](momentum-12-1/resultado.md) | 0,57 | 0,51 | **-0,10** | 0,43 | 0,29 | 0,04 | 13,95x | 15,4% |
| [Volatilidade do gap de abertura (RBE 2026 / BCB WP 644)](gap-abertura/resultado.md) | -0,06 | -0,08 | **-0,36** | -0,47 | -0,88 | -0,33 | 2,47x | 4,9% |
| [Ordenação por retorno overnight de 12 meses (Lou, Polk e Skouras 2019)](overnight-12m/resultado.md) | 0,03 | 0,03 | **-0,60** | -0,30 | -0,89 | -0,47 | 10,19x | 12,0% |
| [Betting against beta (Balbuena e Roquete 2026)](bab/resultado.md) | -0,20 | -0,21 | **-0,93** | -0,57 | -0,01 | -0,77 | 7,20x | 16,6% |
| [Pares cointegrados (Caldeira e Moura 2013)](pares-cointegrados/resultado.md) | 0,22 | 0,03 | **-1,00** | -0,97 | -1,24 | -0,79 | 23,08x | 10,1% |
| [MAX: vende quem teve a maior alta diária do mês (RBFin 2022)](max-retorno-extremo/resultado.md) | 0,09 | 0,04 | **-1,02** | -0,47 | 0,09 | -0,77 | 30,05x | 28,1% |
| [MIN: compra o quartil com a pior queda diária no mês, vende o de menor queda (RBFin 2022)](min-retorno-extremo/resultado.md) | -0,30 | -0,30 | **-1,46** | -1,08 | -1,16 | -1,21 | 29,79x | 27,9% |
| [Reversão de curto prazo mensal (quintis, 21 dias, ajustada ao mercado)](reversao-mensal/resultado.md) | -0,24 | -0,23 | **-1,52** | -1,11 | -0,45 | -1,22 | 38,11x | 36,9% |
| [Ações-loteria LSCORE (Barros 2026)](loteria-lscore/resultado.md) | 0,34 | 0,32 | **-1,77** | -1,86 | -0,53 | -1,33 | 32,02x | 60,6% |
| [Reversão de curto prazo semanal (quintis, 5 dias)](reversao-semanal/resultado.md) | 0,80 | 0,58 | **-3,94** | -3,39 | -2,88 | -3,08 | 163,74x | 147,7% |
| [Reversão diária / provisão de liquidez (Larisch 2021; Nagel 2012)](reversao-diaria-liquidez/resultado.md) | 0,59 | 1,10 | **-6,57** | -4,27 | -3,61 | -5,19 | 144,99x | 98,8% |

Turn-of-the-month: long-only em BOVA11 desde 2009, com Sharpe sobre o excesso de CDI.

Para refazer: `python3 backtests/lib/cotahist.py <zips> <parquet>`, depois `backtests/lib/panel.py`, `backtests/lib/rodar_todos.py` e `backtests/lib/rodar_pares.py`. Os dados brutos ficam fora do repo.
