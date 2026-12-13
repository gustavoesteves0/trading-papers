# Instruções da rodada semanal

Este arquivo é lido pela tarefa agendada a cada execução.

1. **Buscar papers novos** dos últimos 7 dias (na primeira rodada, últimos 12 meses):
   - arXiv q-fin (PM, TR, ST, CP, RM)
   - SSRN (Financial Economics Network, Capital Markets)
   - Buscas: "Brazil stock returns", "emerging markets anomalies", "B3 equities", "Brazilian stock market factor", mais anomalias gerais de equities
   - **Processar `inbox/`**: ler os PDFs deixados lá manualmente, criar/atualizar as fichas e mover para `inbox/processados/`.
   - **Retentar os pendentes** de `state/seen.json` (`"status": "pendente"`).
   - **Quando o SSRN recusar a página**, tentar nesta ordem antes de marcar como pendente: (a) metadados e resumo via Crossref (`api.crossref.org/works/10.2139/ssrn.<id>`) e OpenAlex (`api.openalex.org/works/doi:10.2139/ssrn.<id>`); (b) buscar o título exato na web para achar versão em NBER, CEPR, RePEc/IDEAS, site do autor, anais de congresso ou blog que resuma o paper (marcar como fonte secundária); (c) para arXiv com limite de taxa, o espelho `papers.cool/arxiv/<id>`. Só abrir URLs que vieram de busca ou de uma dessas APIs.
2. **Deduplicar** contra `state/seen.json`.
3. **Triagem**: manter só papers com estratégia testável (regra de sinal + resultado de retorno). Descartar teoria pura.
4. **Ficha**: para cada paper mantido, criar `papers/<ano>-<slug>.md` a partir de `templates/paper.md`, com notas segundo `RUBRIC.md`.
5. **Prioridade**: equities Brasil primeiro. Outras classes entram, mas com o peso da rubrica.
6. **Backtest** (opcional, só quando houver dados públicos): proxy com dados públicos em `backtests/<slug>/`, comparando com o resultado do paper.
7. **Atualizar o ranking** no `README.md`, ordenado por score.
8. **Resumo da semana**: adicionar em `weekly/<AAAA-MM-DD>.md` os papers novos e os 3 que valem leitura.
9. **Commit** com mensagem `rodada AAAA-MM-DD: N papers novos`.

Regra: nunca inventar números. Se o paper não reporta Sharpe, escrever "não reportado".
