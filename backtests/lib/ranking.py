"""Reconstrói a tabela de ranking do README a partir das fichas em papers/."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def campo(t, nome):
    m = re.search(rf"^{nome}: (.*)$", t, re.M)
    return m.group(1).strip().strip('"') if m else ""


def numero(linha):
    if not linha or "não reportado" in linha[:40] or "não aplicável" in linha[:40]:
        return "n.r."
    m = re.search(r"-?\d+[,.]\d+", linha)
    return m.group(0).replace(".", ",") if m else "n.r."


linhas = []
for f in sorted((RAIZ / "papers").glob("*.md")):
    t = f.read_text()
    so = re.search(r"^- Sharpe original \(como reportado no paper\): (.*)$", t, re.M)
    sf = re.search(r"^- Sharpe final usado no score: (.*)$", t, re.M)
    bt = re.search(r"## Backtest\s*\nStatus: (.*)$", t, re.M)
    liq = re.search(r"\*\*líquido (-?\d+,\d+)\*\*", t)
    pasta = re.search(r"\(\.\./backtests/([^/]+)/resultado\.md\)", t)
    if liq and pasta:
        btc = f"[líquido {liq.group(1)}](backtests/{pasta.group(1)}/resultado.md)"
    else:
        btc = "não feito"
    ver = campo(t, "veredito")
    linhas.append(dict(score=int(campo(t, "score") or 0), titulo=campo(t, "titulo"), slug=f.stem, tipo=campo(t, "tipo"),
                       mercado=campo(t, "mercado_original"), so=numero(so.group(1) if so else ""),
                       sf=numero(sf.group(1) if sf else ""), ver=ver, bt=btc, reprovada="reprovada" in ver))

def tabela(ls):
    out = ["| # | Paper | Tipo | Mercado | Sharpe original | Sharpe c/ desconto | Score | Veredito | Backtest B3 |",
           "|---|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(ls, 1):
        out.append(f"| {i} | [{x['titulo']}](papers/{x['slug']}.md) | {x['tipo']} | {x['mercado']} | {x['so']} | {x['sf']} "
                   f"| {x['score']} | {x['ver']} | {x['bt']} |")
    return "\n".join(out)

vivas = sorted([x for x in linhas if not x["reprovada"]], key=lambda x: -x["score"])
mortas = sorted([x for x in linhas if x["reprovada"]], key=lambda x: -x["score"])
bloco = (tabela(vivas) + "\n\n### Reprovadas no backtest da B3\n\nEstratégias cujo Sharpe líquido na B3 (com custos e aluguel, ver "
         "[`backtests/METODOLOGIA.md`](backtests/METODOLOGIA.md)) ficou negativo. O veredito vira \"ignorar\" independentemente do score.\n\n"
         + tabela(mortas))
r = (RAIZ / "README.md").read_text()
ini = r.index("| # | Paper")
fim = r.index("\n\n*Última rodada")
r = r[:ini] + bloco + r[fim:]
(RAIZ / "README.md").write_text(r)
print(len(vivas), "vivas,", len(mortas), "reprovadas")
