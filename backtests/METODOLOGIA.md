# Metodologia dos backtests

O objetivo é responder a uma pergunta: **a estratégia do paper sobrevive na B3 depois de todos os custos que um trader de verdade paga?** Por isso o padrão é conservador. Toda escolha que favorece a estratégia está listada aqui, junto com a variante que mostra o impacto dela.

Código: `backtests/lib/` (`cotahist.py` lê os dados, `panel.py` monta o painel, `engine.py` simula e cobra custos, `estrategias.py` tem as regras de sinal, `rodar_todos.py` roda tudo).

## Dados

| Item | Fonte | Observação |
|---|---|---|
| Preços diários (abertura, fechamento, volume, nº de negócios, melhor oferta de compra e venda no fechamento) | COTAHIST da B3, 2000-2026 | Inclui empresas deslistadas: **sem viés de sobrevivência no universo** |
| Dividendos, JCP, desdobramentos e grupamentos | Yahoo Finance (eventos por ticker) | Cobre 289 de 691 tickers relevantes. Em ticker-dias do universo top 100: 30% em 2002, 56% em 2015, 90% em 2025. Ver "Limitações" |
| CDI diário | Banco Central (SGS série 12) | Usado como taxa livre de risco nas estratégias long-only |

**Checagem do ajuste de proventos.** O retorno acumulado calculado aqui bate com o preço ajustado do Yahoo em PETR4, VALE3, ITUB4, BBAS3, WEGE3 e TAEE11, com diferença de até 0,05 em log em 20 anos. A exceção é MGLU3, com diferença de 0,09.

**Saneamento.** Retornos diários acima de +100% ou abaixo de -75% viram NaN, por serem quase sempre evento corporativo mal identificado. Nos tickers sem eventos no Yahoo, o corte é ±45%.

## Universo

- Em cada data, entram os N papéis mais líquidos por **volume mediano de 63 dias**, calculado só com dados até a data. O padrão é N = 100, com sensibilidade em 50 e 200.
- Filtros: negociado em ≥ 90% dos pregões dos últimos 63 dias e preço ≥ R$ 1.
- Fica **uma classe por empresa**, a mais líquida, para não comprar PETR3 e vender PETR4.
- O universo não usa a composição histórica do Ibovespa, que não está disponível sem os dados da B3. O top 100 por liquidez é uma aproximação.

## Execução (sem look-ahead)

- O sinal é calculado no fechamento do dia *t* só com dados até *t*.
- **A carteira é executada no fechamento de *t+1*** (variante "base"). A variante "mesmo fechamento", como fazem muitos papers, aparece só como referência bruta, porque não é executável: o preço de fechamento que gera o sinal é o mesmo da execução.
- Entre rebalanceamentos, os pesos andam com os preços (buy-and-hold). O giro inclui esse drift.
- Long-short: R$ 1 comprado e R$ 1 vendido por R$ 1 de capital, com pesos iguais dentro de cada ponta (salvo indicação). **O retorno é em excesso**: não somo o CDI do colateral, para não inflar o resultado com juro.
- Long-only: retorno total, com Sharpe sobre o excesso de CDI.

## Custos cobrados (todos, em todas as variantes líquidas)

| Custo | Como | Valor base |
|---|---|---|
| Tarifas B3 + corretagem | Por lado, sobre o valor negociado | **3,575 bps**. Tarifa B3 de operação normal, investidor com ADTV mensal acima de R$ 3 mi, executando no leilão de fechamento: negociação 0,007% + CCP 0,01615% + TTA 0,0026% = 2,575 bps ([tabela da B3](https://www.b3.com.br/pt_br/produtos-e-servicos/tarifas/listados-a-vista-e-derivativos/renda-variavel/tarifas-de-acoes-e-fundos-de-investimento/a-vista/), consultada em dez/2026). Corretagem de 1 bp |
| Spread | Meio-spread no fechamento, `(oferta de venda − oferta de compra) / (2 × mid)`, do próprio COTAHIST, por papel e por dia | Mediana no top 100: 41 bps em 2005, 13 bps em 2012, 8 bps em 2019, 10 bps em 2025. Piso de 2 bps. O spread médio do dia não existe em dado público. O estimador de Abdi e Ranaldo (2017), feito com máxima, mínima e fechamento, dá cerca de 2x mais e quase não varia com a liquidez (22 bps tanto no top 20 quanto no 51-100 em 2025), o que indica viés de volatilidade. Por isso mantive o spread do fechamento |
| Impacto de mercado | Modelo da raiz quadrada: `0,5 × vol diária × √(valor negociado / volume médio diário)` | Capital base de **R$ 50 mi por ponta em valores de hoje**. Variantes com R$ 10 mi e R$ 200 mi. O capital é escalado pelo tamanho do mercado em cada data (em 2002 a bolsa negociava cerca de 2% do volume de hoje) |
| Aluguel | A ponta vendida paga taxa × nocional por dia; a ponta comprada é doada e recebe taxa × nocional. Sem custo de transação do aluguel e sem recall | **Provisório**, por faixa de liquidez: top 50: 1% a.a.; 51-100: 3%; 101-200: 6%; acima de 200: 12%. Variante "sem doar a ponta comprada" mostra o efeito da receita de doação. Falta o histórico de taxa por papel |
| Impostos | **Não cobrados** | Tratamento de mesa institucional |

Na prática, numa estratégia mensal de quintis no top 100 (momentum, 2015-2025), o custo sai em torno de **43 bps por lado**: 3,6 bps de tarifas e corretagem, 14 de spread e 26 de impacto, no tamanho de R$ 50 mi.

**Sensibilidade sempre reportada:** custos e aluguel ×2, capital de R$ 10 mi e de R$ 200 mi, universo top 50 e top 200.

## Cenários

Para cada estratégia, na versão líquida base:

- **Subperíodos:** 2001-07 (boom), 2008-09 (crise global), 2010-15 (bear market e recessão), 2016-19 (recuperação), 2020-21 (Covid e juro mínimo), 2022-26 (juro alto).
- **Regimes mensais:** mercado subindo vs caindo no mês; volatilidade realizada do mercado acima vs abaixo da mediana (medida no mês anterior); CDI acima vs abaixo da mediana (juro alto vs baixo).

## O que ainda pode estar a favor das estratégias (limitações conhecidas)

1. **Proventos incompletos antes de 2015.** Nos tickers sem eventos no Yahoo (em geral deslistados), o retorno é só de preço e perde o dividendo. Bonificações pequenas, como 10% em ações, passam como queda falsa. Isso afeta principalmente sinais de curto prazo (reversão, gap) e de dividendos. Mitigação: a variante "só tickers cobertos" e a leitura dos resultados de 2015 em diante. A solução definitiva é a base de proventos da B3; para isso é preciso liberar os subdomínios `*.b3.com.br`.
2. **Retorno de deslistagem.** Quando um papel para de negociar, a posição fica no último preço até o próximo rebalanceamento, sem a perda típica de deslistagem.
3. **Aluguel por faixa, não por papel.** O Boletim Diário da B3 traz taxa de doador e de tomador por papel, mas só dos últimos 21 dias. Os termos de uso do site da B3 proíbem coleta automatizada. Papéis "travados", com aluguel de 20-50% a.a., não são capturados, e a receita de doação assume que toda a ponta comprada é doada à taxa da faixa, o que superestima o carrego. Para um backtest confiável falta o histórico por papel (Bloomberg, B3 licenciado ou registros da mesa).
6. **Impacto não calibrado.** O coeficiente 0,5 vem da literatura e não foi medido na B3. Calibrar exige execuções reais (TCA da mesa: implementation shortfall contra o preço de chegada, por tamanho relativo ao volume) ou dados intradiários licenciados.
4. **Execução no fechamento.** Assume que dá para negociar no leilão de fechamento ao preço de fechamento, mais spread e impacto.
5. **Ibovespa não usado como benchmark.** O índice não está no COTAHIST. O "mercado" dos cenários é a média igual-ponderada do universo.
