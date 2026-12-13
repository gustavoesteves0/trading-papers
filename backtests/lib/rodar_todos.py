"""Roda todas as estratégias com as variantes de custo, defasagem e universo, e grava os resultados em backtests/<slug>/."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import engine as E
import estrategias as S

RAIZ = Path(__file__).resolve().parents[1]

ESTRATEGIAS = {
    # slug: (função, n padrão, descrição, ficha relacionada)
    "reversao-diaria-liquidez": (S.reversao_diaria, 100, "Reversão diária / provisão de liquidez (Larisch 2021; Nagel 2012)", "2021-evaporating-liquidity-brasil"),
    "reversao-semanal": (S.reversao_semanal, 100, "Reversão de curto prazo semanal (quintis, 5 dias)", "2026-reversao-curto-prazo-ajustada-industria"),
    "reversao-mensal": (S.reversao_mensal, 100, "Reversão de curto prazo mensal (quintis, 21 dias, ajustada ao mercado)", "2026-reversao-curto-prazo-ajustada-industria"),
    "gap-abertura": (S.gap_abertura, 100, "Volatilidade do gap de abertura (RBE 2026 / BCB WP 644)", "2026-gap-abertura-brasil"),
    "min-retorno-extremo": (lambda P, n: S.min_max(P, n, "MIN"), 100, "MIN: compra o quartil com a pior queda diária no mês, vende o de menor queda (RBFin 2022)", "2022-retornos-extremos-brasil"),
    "max-retorno-extremo": (lambda P, n: S.min_max(P, n, "MAX"), 100, "MAX: vende quem teve a maior alta diária do mês (RBFin 2022)", "2022-retornos-extremos-brasil"),
    "loteria-lscore": (S.loteria, 200, "Ações-loteria LSCORE (Barros 2026)", "2026-lottery-stocks-brasil"),
    "bab": (S.bab, 200, "Betting against beta (Balbuena e Roquete 2026)", "2026-bab-america-latina"),
    "momentum-12-1": (S.momentum, 100, "Momentum 12-1 clássico (quintis)", "2026-momentum-vol-gerenciado"),
    "overnight-12m": (S.overnight_sort, 100, "Ordenação por retorno overnight de 12 meses (Lou, Polk e Skouras 2019)", "2019-tug-of-war-overnight"),
}

VARIANTES = [
    ("bruto, mesmo fechamento (como no paper)", dict(lag=0, mult_custo=0, mult_aluguel=0)),
    ("bruto, executa no fechamento seguinte", dict(lag=1, mult_custo=0, mult_aluguel=0)),
    ("**líquido (base)**", dict(lag=1)),
    ("líquido, custos e aluguel x2", dict(lag=1, mult_custo=2, mult_aluguel=2)),
    ("líquido, capital R$ 10 mi por ponta", dict(lag=1, capital=10e6)),
    ("líquido, capital R$ 200 mi por ponta", dict(lag=1, capital=200e6)),
]


def fmt(x, pct=True):
    if pd.isna(x):
        return "n/d"
    return f"{x*100:.1f}%".replace(".", ",") if pct else f"{x:.2f}".replace(".", ",")


def linha(nome, r, extra=""):
    m = E.metricas(r)
    return (f"| {nome} | {fmt(m['ret_aa'])} | {fmt(m['vol_aa'])} | {fmt(m['sharpe'], False)} | {fmt(m['t'], False)} "
            f"| {fmt(m['max_dd'])} | {fmt(m['pior_mes'])} | {fmt(m['anos_pos'])} |{extra}")


def vol_gerenciado(P, alvo_base, n):
    """Momentum com escala de volatilidade (alvo 12% a.a., teto 2x) e chave de bear market
    (zera quando o mercado igual-ponderado acumula retorno negativo em 24 meses). SSRN 7763939."""
    g = E.rodar(P, alvo_base, lag=1, mult_custo=0, mult_aluguel=0)["bruto"]
    vol = g.rolling(126, min_periods=60).std() * np.sqrt(252)
    mkt = P.mercado_ew(n)
    m24 = np.expm1(np.log1p(mkt.fillna(0)).rolling(504, min_periods=400).sum())
    esc = (0.12 / vol).clip(upper=2.0).where(m24 >= 0, 0.0).reindex(alvo_base.index).fillna(0)
    return alvo_base.mul(esc, axis=0)


def rodar_uma(P, slug, f, n, desc, ficha, mkt, alvo=None):
    pasta = RAIZ / slug
    pasta.mkdir(parents=True, exist_ok=True)
    alvo = f(P, n) if alvo is None else alvo
    res = {}
    for nome, kw in VARIANTES:
        res[nome] = E.rodar(P, alvo, **kw)
    base = res["**líquido (base)**"]
    sens = {}
    for nn in (50, 200):
        if nn != n and f is not None:
            a2 = f(P, nn) if slug != "momentum-vol-gerenciado" else vol_gerenciado(P, S.momentum(P, nn), nn)
            sens[f"líquido, universo top {nn}"] = E.rodar(P, a2, lag=1)["liquido"]
    anos = len(base) / 252
    giro = base["giro"].sum() / anos
    custo_aa = base["custo"].sum() / anos
    alug_aa = base["aluguel"].sum() / anos
    cen = E.cenarios(base["liquido"].loc["2002":], mkt, P.cdi)
    corr = base["liquido"].corr(mkt)

    cab = "| Variante | Retorno a.a. | Vol a.a. | Sharpe | t | Drawdown máx. | Pior mês | Anos positivos |\n|---|---|---|---|---|---|---|---|"
    tab = [cab]
    for nome, _ in VARIANTES:
        col = "bruto" if "bruto" in nome else "liquido"
        tab.append(linha(nome, res[nome][col].loc["2002":]))
    for nome, r in sens.items():
        tab.append(linha(nome, r.loc["2002":]))
    cen_tab = "| Tipo | Cenário | Retorno a.a. | Sharpe |\n|---|---|---|---|\n" + "\n".join(
        f"| {r.tipo} | {r.cenário} | {fmt(r.ret_aa)} | {fmt(r.sharpe, False)} |" for r in cen.itertuples())

    fig, ax = plt.subplots(figsize=(9, 4.5))
    for nome, col, ls in [("bruto, mesmo fechamento (como no paper)", "bruto", ":"),
                          ("bruto, executa no fechamento seguinte", "bruto", "--"),
                          ("**líquido (base)**", "liquido", "-"),
                          ("líquido, custos e aluguel x2", "liquido", "-.")]:
        x = res[nome][col].loc["2002":]
        ax.plot(np.log((1 + x).cumprod()), ls, label=nome.replace("**", ""))
    ax.axhline(0, color="grey", lw=0.5)
    ax.set_title(desc); ax.set_ylabel("log do retorno acumulado"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(pasta / "grafico.png", dpi=110); plt.close(fig)

    pd.DataFrame({"bruto_lag0": res[VARIANTES[0][0]]["bruto"], "bruto_lag1": res[VARIANTES[1][0]]["bruto"],
                  "liquido": base["liquido"], "custo": base["custo"], "aluguel": base["aluguel"], "giro": base["giro"]}
                 ).loc["2002":].to_csv(pasta / "serie_diaria.csv", float_format="%.6g")

    md = f"""# Backtest: {desc}

Ficha relacionada: [`papers/{ficha}.md`](../../papers/{ficha}.md). Metodologia e custos: [`backtests/METODOLOGIA.md`](../METODOLOGIA.md).

- Universo padrão: top {n} ações por volume mediano de 63 dias (uma classe por empresa, preço ≥ R$ 1, negociada em ≥ 90% dos dias).
- Amostra: 2002 até {base.index.max().date()} (sinal começa a ser calculado em 2001).
- Giro anual (soma de |Δpeso| sobre o capital): {str(round(giro,1)).replace(".", ",")}x
- Custo de transação médio: {fmt(custo_aa)} a.a.; aluguel médio: {fmt(alug_aa)} a.a.
- Correlação diária com o mercado igual-ponderado: {fmt(corr, False)}

## Resultado

{chr(10).join(tab)}

Retornos long-short são em excesso (não incluem o CDI do colateral). Sharpe anualizado a partir de retornos diários.

## Cenários (versão líquida base)

{cen_tab}

![gráfico](grafico.png)
"""
    (pasta / "resultado.md").write_text(md)
    m = E.metricas(base["liquido"].loc["2002":])
    mb = E.metricas(res[VARIANTES[0][0]]["bruto"].loc["2002":])
    m1 = E.metricas(res[VARIANTES[1][0]]["bruto"].loc["2002":])
    m22 = E.metricas(base["liquido"].loc["2022":])
    m10 = E.metricas(res["líquido, capital R$ 10 mi por ponta"]["liquido"].loc["2002":])
    m10b = E.metricas(res["líquido, capital R$ 10 mi por ponta"]["liquido"].loc["2010":])
    mb10 = E.metricas(base["liquido"].loc["2010":])
    return dict(sr_liq_10mi=m10["sharpe"], sr_liq_10mi_2010=m10b["sharpe"], sr_liq_2010=mb10["sharpe"], slug=slug, desc=desc, sr_bruto_lag0=mb["sharpe"], sr_bruto_lag1=m1["sharpe"], sr_liq=m["sharpe"],
                ret_liq=m["ret_aa"], dd=m["max_dd"], giro=giro, custo=custo_aa, aluguel=alug_aa,
                sr_liq_2022=m22["sharpe"], ficha=ficha)


def tom(P):
    """Turn-of-the-month no BOVA11: comprado do fechamento do antepenúltimo... ver METODOLOGIA."""
    pasta = RAIZ / "turn-of-the-month"; pasta.mkdir(exist_ok=True)
    px = P.etf["BOVA11"].dropna()
    px = px.loc["2009":]
    r = px.pct_change()
    r = r.where(r.abs() < 0.3)  # BOVA11 teve desdobramento? descarta saltos espúrios
    cdi = P.cdi.reindex(r.index).fillna(0)
    d = pd.Series(r.index, index=r.index)
    per = d.dt.to_period("M")
    pos_fim = d.groupby(per).rank(ascending=False)   # 1 = último pregão
    pos_ini = d.groupby(per).rank()                  # 1 = primeiro pregão
    dentro = (pos_fim <= 1) | (pos_ini <= 3)         # dias cujo retorno é capturado
    w = dentro.astype(float)
    troca = w.diff().abs().fillna(0)
    custo = troca * (E.CUSTO_TAXAS + 0.0002)
    liq = w * r.fillna(0) + (1 - w) * cdi - custo
    bh = r.fillna(0)
    rows = []
    for nome, x, lo in [("Buy-and-hold BOVA11", bh, True), ("TOM bruto (CDI fora)", w * r.fillna(0) + (1 - w) * cdi, True),
                        ("**TOM líquido**", liq, True), ("CDI", cdi, True)]:
        m = E.metricas(x, cdi, long_only=True)
        rows.append(f"| {nome} | {fmt(m['ret_aa'])} | {fmt(m['vol_aa'])} | {fmt(m['sharpe'], False)} | {fmt(m['max_dd'])} |")
    per_rows = []
    for nome, a, b in E.PERIODOS:
        x = liq.loc[a:b]; c = cdi.loc[a:b]
        if len(x) > 60:
            ex = x - c
            per_rows.append(f"| {nome} | {fmt(ex.mean()*252)} | {fmt(ex.mean()/ex.std()*np.sqrt(252), False)} |")
    md = f"""# Backtest: Turn-of-the-month no BOVA11

Ficha relacionada: [`papers/2023-turn-of-the-month-etfs.md`](../../papers/2023-turn-of-the-month-etfs.md).

Regra: comprado em BOVA11 no último pregão do mês e nos 3 primeiros do mês seguinte (entra no fechamento do penúltimo pregão,
sai no fechamento do 3º); no resto do tempo, CDI. Datas conhecidas de antemão (sem look-ahead).
Custo: 5 bps de taxas + 2 bps de meio-spread por lado, 2 trocas por mês. BOVA11 a partir de 2009 (não há antes no COTAHIST).
Sharpe sobre o excesso de CDI.

| Estratégia | Retorno a.a. | Vol a.a. | Sharpe (excesso CDI) | Drawdown máx. |
|---|---|---|---|---|
{chr(10).join(rows)}

Por período (TOM líquido, excesso sobre CDI):

| Período | Excesso a.a. | Sharpe |
|---|---|---|
{chr(10).join(per_rows)}

Observação: o BOVA11 cotado no COTAHIST não inclui proventos (o ETF reinveste, então o impacto é pequeno).
"""
    (pasta / "resultado.md").write_text(md)
    m = E.metricas(liq, cdi, long_only=True)
    m22 = E.metricas(liq.loc["2022":], cdi, long_only=True)
    mb = E.metricas(w * r.fillna(0) + (1 - w) * cdi, cdi, long_only=True)
    return dict(slug="turn-of-the-month", desc="Turn-of-the-month no BOVA11 (CDI fora da janela)", sr_bruto_lag0=mb["sharpe"],
                sr_bruto_lag1=mb["sharpe"], sr_liq=m["sharpe"], ret_liq=m["ret_aa"], dd=m["max_dd"],
                giro=float(troca.sum() / (len(troca) / 252)), custo=float(custo.sum() / (len(custo) / 252)), aluguel=0.0,
                sr_liq_2022=m22["sharpe"], ficha="2023-turn-of-the-month-etfs")


if __name__ == "__main__":
    P = E.Painel()
    mkt = P.mercado_ew(100)
    so = sys.argv[1:] or None
    resumo = []
    for slug, (f, n, desc, ficha) in ESTRATEGIAS.items():
        if so and slug not in so:
            continue
        print("rodando", slug, flush=True)
        resumo.append(rodar_uma(P, slug, f, n, desc, ficha, mkt))
        if slug == "momentum-12-1":
            alvo = vol_gerenciado(P, S.momentum(P, n), n)
            resumo.append(rodar_uma(P, "momentum-vol-gerenciado", f, n,
                                    "Momentum com escala de vol e chave de bear market (SSRN 7763939)",
                                    "2026-momentum-vol-gerenciado", mkt, alvo=alvo))
    if not so or "turn-of-the-month" in so:
        resumo.append(tom(P))
    pd.DataFrame(resumo).to_csv(RAIZ / "resumo.csv", index=False, float_format="%.4f")
    print(pd.DataFrame(resumo)[["slug", "sr_bruto_lag0", "sr_bruto_lag1", "sr_liq", "ret_liq", "dd", "giro", "custo", "aluguel", "sr_liq_2022"]].round(3).to_string())
