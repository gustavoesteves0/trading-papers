# inbox

Solte aqui PDFs que o pipeline não conseguiu baixar (ex.: papers do SSRN que recusam leitura automatizada).

Nome sugerido: `ssrn-<id>.pdf` ou `arxiv-<id>.pdf`. A próxima rodada lê os PDFs desta pasta, cria ou atualiza as fichas e move cada arquivo para `inbox/processados/`.

Pendentes atuais: veja os itens com `"status": "pendente"` em `state/seen.json`.
