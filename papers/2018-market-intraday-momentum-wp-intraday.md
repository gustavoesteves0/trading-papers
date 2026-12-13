---
titulo: "Market Intraday Momentum (WP: Intraday Momentum: The First Half-Hour Return Predicts the Last Half-Hour Return)"
autores: "Lei Gao, Yufeng Han, Sophia Zhengzi Li, Guofu Zhou"
ano: 2018
link: https://www3.nd.edu/~zda/intramom.pdf
id: "doi:10.1016/j.jfineco.2018.05.009"
tipo: direcional
mercado_original: "SPY (S&P 500 ETF), 1993-2013; outros ETFs incl. EEM e VWO; futuros FTSE/EuroStoxx"
aplicavel_brasil: parcial
score: 74
veredito: "focar"
data_analise: 2026-12-12
---

## Resumo da estratégia
Sinal: retorno da 'primeira meia hora' = fechamento de ontem até 10h00 (inclui overnight). Regra: no início da última meia hora compra se o sinal é positivo, vende se negativo; zera no fechamento. Um trade por dia, direcional no índice.

## Como replicar no Brasil
WIN/IND (mini/cheio) ou BOVA11; sinal = retorno do fechamento anterior até ~10h30 (primeiros 30 min de pregão), operar nos últimos 30 min antes do leilão de fechamento. Dados intradiários de negócios necessários. Não replicável com dados diários.

## Lucratividade
- Sharpe original (como reportado no paper): Sharpe 1,08 anualizado para η(r1) (Tabela 4, SPY 1993-2013, antes de custos); η(r1,r12) 0,98; sempre-comprado na última meia hora -0,18; buy-and-hold 0,29.
- Retorno anualizado original: η(r1): 6,67% a.a., desvio 6,19%, taxa de acerto 54,37%. Após custos (bid/ask das 15h30, pós-2001): 4,46% a.a. (2,47 p.p. a menos), desvio 6,10%. Pós-2005: 6,52% após custos vs 7,96% antes. R2 OOS 1,2% (r1), 1,8% (r1+r12).
- Período e out-of-sample: R2 fora da amostra reportado; estratégia sobre amostra inteira 1993-2013.
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: 0,54
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Sim: custo pelo spread cotado às 15h30 após jul/2001; retorno cai de 6,67% para 4,46% a.a.
- Sharpe final usado no score: 0,54

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 3 | EUA, mas portável direto para WIN/IND; testou EEM/VWO (emergentes) |
| Replicabilidade | 4 | regra trivial, mas exige dados intradiários |
| Lucratividade esperada | 3 | Sharpe final 0,54. |
| Robustez | 4 | vários ETFs e futuros europeus, R2 OOS positivo; replicações posteriores mostram decaimento |
| Custos e capacidade | 5 | um trade por dia em instrumento hiperlíquido (WIN) |

Score = 25×3/5 + 25×4/5 + 20×3/5 + 15×4/5 + 15×5/5 = **74**

## Riscos e pontos de atenção
Decaimento pós-publicação provável (ver Paz SSRN 7290621 e Delgado SSRN 7323419 sobre estratégias intradiárias no SPY). No Brasil o fechamento tem leilão e grande parte do fluxo de fundos/índices se concentra nele. Abertura da B3 após o pregão americano muda a definição de 'overnight'.

Fontes lidas:
- https://c.mql5.com/forextsd/forum/173/intraday_momentum_-_the_first_half-hour_return_predicts_the_last_half-hour_return.pdf (primária (versão de trabalho dez/2015, cópia hospedada por terceiros) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://academicweb.nd.edu/~zda/intramom.pdf (não lido (pedido de permissão expirou))

## Backtest
Status: não feito: exige dados intradiários (primeira meia hora) de WIN/IND

