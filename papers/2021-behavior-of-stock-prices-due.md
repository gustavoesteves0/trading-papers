---
titulo: "Behavior of stock prices due to the lock-up period expiration in IPOs and follow-ons"
autores: "Loveley Talans, Andréa Maria Accioly Fonseca Minardi"
ano: 2021
link: https://scielo.br/j/rcf/a/J6WtwXPjHLXFQz5rygV4hvv
id: "doi:10.1590/1808-057x202112150"
tipo: event-driven
mercado_original: "Ações Brasil (313 ofertas: 157 IPOs e 156 follow-ons, 2004-2019)"
aplicavel_brasil: sim
score: 56
veredito: "talvez"
data_analise: 2026-12-12
---

## Resumo da estratégia
Evento: fim do lock-up (180 e 360 dias) de IPOs e follow-ons na B3. Janelas de 1 e 5 dias antes e 1, 5, 10 e 22 dias depois. Sinal implícito: vender (ou evitar) IPOs com private equity e follow-ons sem PE antes do vencimento do lock-up, por até 22 pregões. Benchmarks: Ibovespa e carteira de referência ajustada a risco.

## Como replicar no Brasil
Ações à vista; short via aluguel (frequentemente caro/indisponível perto do lock-up) ou hedge com WIN. Dados: datas de lock-up nos prospectos (CVM), presença de PE no prospecto, preços diários (COTAHIST).

## Lucratividade
- Sharpe original (como reportado no paper): não reportado
- Retorno anualizado original: IPOs com PE: CAR negativo 'da ordem de -2% a -3%' (10 dias após o lock-up de 180 dias e 22 dias após o de 360 dias, vs Ibovespa); vs carteira ajustada a risco, '-2,5%' em 22 dias após 360 dias. IPOs totais vs Ibovespa: -2,11% em 22 dias após o 2º vencimento. Follow-ons: CAR de -1,41% a -2,61% (resultados; resumo diz -1,6% a -2,9% para follow-ons sem PE). IPOs sem PE: +2,01% em 10 dias (1º vencimento).
- Período e out-of-sample: Não há (estudo de eventos 2004-2019).
- Haircut aplicado: 50% (padrão; ver `RUBRIC.md`)
- Sharpe após haircut: não aplicável (Sharpe não reportado)
- Ajuste extra por custos Brasil (se houver) e motivo: Sem backtest próprio ainda; custos do paper: Não modelados; cita que ações afetadas podem não estar disponíveis para aluguel ou ter taxa alta.
- Sharpe final usado no score: não reportado

## Notas por critério
| Critério | Nota (0-5) | Comentário |
|---|---|---|
| Foco Brasil / equities | 5 | B3 direto, evento de oferta |
| Replicabilidade | 3 | datas de lock-up exigem leitura de prospectos (CVM); preços triviais |
| Lucratividade esperada | 1 | Sharpe final não reportado. |
| Robustez | 2 | efeito só em subgrupos (PE), números inconsistentes entre resumo e texto, sem t-stats lidos |
| Custos e capacidade | 2 | aluguel caro/indisponível exatamente nesses nomes; poucos eventos por ano |

Score = 25×5/5 + 25×3/5 + 20×1/5 + 15×2/5 + 15×2/5 = **56**

## Riscos e pontos de atenção
Tabelas não foram lidas (só o texto), então significâncias não verificadas. Efeito pequeno (2-3%) em janelas de 10-22 dias contra custo de aluguel. Janela de IPOs na B3 é cíclica (2007, 2020-2021), poucos eventos por ano.

Fontes lidas:
- https://scielo.br/j/rcf/a/J6WtwXPjHLXFQz5rygV4hvv (primária (texto HTML SciELO, sem as tabelas) - lido via WebFetch (extração feita por modelo sobre o texto primário; números conferidos na resposta, mas não vistos linha a linha no PDF))
- https://api.openalex.org/works/doi:10.1590/1808-057x202112150 (resumo verbatim via OpenAlex)

## Backtest
Status: não feito: exige datas de IPO/lock-up (B3/CVM), ainda não montadas

