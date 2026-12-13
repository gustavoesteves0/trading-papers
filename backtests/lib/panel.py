"""Monta o painel diário de ações da B3 a partir do COTAHIST + eventos do Yahoo.

Saída: /home/claude/data/panel.pkl com DataFrames largos (datas x tickers):
  close, open, mid, vol (R$ negociados), neg (nº de negócios), hs (meio-spread relativo no fechamento),
  ret (retorno total ajustado fechamento-fechamento), ret_oc (abertura->fechamento), ret_on (overnight),
  e a série cdi (fator diário) e etf (BOVA11 etc.).

Regras de ajuste:
- Tickers com eventos no Yahoo: retorno total = (P_t + D_t) * s_t / P_{t-1} - 1, com D_t (dividendos + JCP)
  convertido para a base de ações da época e s_t o fator de desdobramento/grupamento do dia.
- Tickers sem dados no Yahoo (em geral deslistados): retorno de preço; variações acima de 45% em módulo
  viram NaN (tratadas como evento corporativo não identificado). Isso é registrado em cobertura.
"""
import glob
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

D = Path("/home/claude/data")


def carregar_cotahist():
    fs = sorted(glob.glob(str(D / "parquet/*.parquet")))
    df = pd.concat([pd.read_parquet(f) for f in fs])
    eq = df[df.bdi.eq("02") & df.ticker.str.match(r"^[A-Z]{4}(3|4|5|6|7|8|11)$")
            & df.especi.str.match(r"^(ON|PN|UNT)")]
    etf = df[df.ticker.isin(["BOVA11", "PIBB11", "SMAL11"])]
    # dias com mais de um registro para o mesmo ticker: fica o de maior volume
    eq = eq.sort_values("vol").drop_duplicates(["data", "ticker"], keep="last")
    return eq, etf


def eventos_yahoo(t):
    f = D / "yahoo" / f"{t}.json"
    if not f.exists():
        return None
    j = json.load(open(f))
    splits = sorted(((pd.Timestamp(int(k), unit="s").tz_localize("UTC").tz_convert("America/Sao_Paulo").tz_localize(None).normalize(),
                      v["numerator"] / v["denominator"]) for k, v in j["splits"].items()))
    divs = sorted(((pd.Timestamp(int(k), unit="s").tz_localize("UTC").tz_convert("America/Sao_Paulo").tz_localize(None).normalize(),
                    v["amount"]) for k, v in j["dividends"].items()))
    return splits, divs


def main():
    eq, etf = carregar_cotahist()
    wide = lambda col: eq.pivot(index="data", columns="ticker", values=col).sort_index()
    close, opn, vol, neg = wide("ult"), wide("abe"), wide("vol"), wide("neg")
    high, low = wide("max"), wide("min")
    ofc, ofv = wide("ofc"), wide("ofv")
    ok = (ofc > 0) & (ofv > 0) & (ofv >= ofc)
    mid = ((ofc + ofv) / 2).where(ok)
    hs = ((ofv - ofc) / (ofc + ofv)).where(ok)
    hs = hs.where(hs < 0.05)

    datas = close.index
    prev = close.ffill().shift(1)
    raw = close / prev - 1
    ret = pd.DataFrame(np.nan, index=datas, columns=close.columns)
    cobertura = {}
    for t in close.columns:
        ev = eventos_yahoo(t)
        p, pp = close[t], prev[t]
        if ev is None:
            r = raw[t].where(raw[t].abs() <= 0.45)
            cobertura[t] = False
        else:
            splits, divs = ev
            s = pd.Series(1.0, index=datas)
            for d, f in splits:
                i = datas.searchsorted(d)
                if i < len(datas):
                    s.iloc[i] *= f
            dv = pd.Series(0.0, index=datas)
            for d, a in divs:
                # Yahoo reporta o valor na base de ações atual: desfaz os desdobramentos posteriores
                fator = np.prod([f for ds, f in splits if ds > d]) if splits else 1.0
                i = datas.searchsorted(d)
                if i < len(datas):
                    dv.iloc[i] += a * fator
            r = (p + dv) * s / pp - 1
            cobertura[t] = True
        ret[t] = r.where(p.notna())
    ret_oc = (close / opn - 1).where((opn > 0) & (close > 0))
    ret_on = (1 + ret) / (1 + ret_oc) - 1

    cdi = []
    for f in sorted(glob.glob(str(D / "bcb/cdi_*.json"))):
        try:
            cdi += json.load(open(f))
        except Exception:
            pass
    cdi = pd.Series({pd.to_datetime(x["data"], dayfirst=True): float(x["valor"]) / 100 for x in cdi}).sort_index()

    etfw = etf.pivot_table(index="data", columns="ticker", values="ult")
    pd.to_pickle(dict(high=high, low=low, close=close, open=opn, mid=mid, vol=vol, neg=neg, hs=hs, ret=ret,
                      ret_oc=ret_oc, ret_on=ret_on, cdi=cdi, etf=etfw, cobertura=pd.Series(cobertura)),
                 D / "panel.pkl")
    print("painel:", close.shape, "cobertura Yahoo:", pd.Series(cobertura).mean().round(3),
          "CDI:", len(cdi), cdi.index.min() if len(cdi) else None, cdi.index.max() if len(cdi) else None)


if __name__ == "__main__":
    main()
