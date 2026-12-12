# Rubrica de ranking

Cada paper recebe notas de 0 a 5 em cada critério. Score final = soma ponderada (0–100).

| Critério | Peso | O que avaliar |
|---|---|---|
| Foco Brasil / equities | 25 | 5 = equities Brasil direto; 4 = equities emergentes ou facilmente portável para B3; 3 = equities US/global portável; 2 = outras classes no Brasil (juros, câmbio); 1 = outras classes fora do Brasil; 0 = sem aplicação prática |
| Replicabilidade | 25 | Existe instrumento líquido na B3? Os dados existem para o Brasil (B3, CVM, Economatica, Bloomberg, BCB)? Regras explícitas o bastante para codar sem adivinhar? |
| Lucratividade esperada | 20 | Sharpe reportado **com haircut de 50%** (decaimento pós-publicação e data mining). Notas: >1,0 após haircut = 5; 0,7–1,0 = 4; 0,5–0,7 = 3; 0,3–0,5 = 2; <0,3 = 1 |
| Robustez | 15 | Out-of-sample, vários mercados/períodos, poucos parâmetros, resultado sobrevive a custos |
| Custos e capacidade | 15 | Turnover, spread e aluguel no Brasil, capacidade em small caps, short disponível |

## Haircut
- Padrão: 50% sobre o Sharpe reportado. Fica num lugar só para ser recalibrado depois.
- Toda ficha registra o Sharpe original, o haircut aplicado e qualquer ajuste extra (ex.: custos Brasil) separadamente, para dar para medir quanto do desconto veio de cada parte.

## Classificação por tipo
- **Direcional**: aposta em retorno absoluto (momentum de índice, timing)
- **Carrego**: ganha prêmio esperado ao longo do tempo (dividend yield, value, low vol, prêmio de risco)
- **Vol**: estratégias em volatilidade (opções, variance risk premium, dispersão)
- **Valor relativo**: long-short, pares, fatores neutros a mercado
- **Event-driven**: anúncios, rebalanceamento de índice, IPO, earnings

## Veredito
- **Focar**: score ≥ 70
- **Talvez**: 50–69
- **Ignorar**: < 50
