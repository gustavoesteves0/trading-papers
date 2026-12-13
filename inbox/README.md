# inbox

Solte aqui PDFs que o pipeline não conseguiu baixar (ex.: papers do SSRN que recusam leitura automatizada).

Nome sugerido: `ssrn-<id>.pdf` ou `arxiv-<id>.pdf`. A próxima rodada lê os PDFs desta pasta, cria ou atualiza as fichas e move cada arquivo para `inbox/processados/`.

Lista do que baixar, com links e nome de arquivo: [`PARA-BAIXAR.md`](PARA-BAIXAR.md). Os itens pendentes também aparecem com `"status": "pendente"` em `state/seen.json`.
