"""Pares cointegrados (Caldeira e Moura 2013), adaptado ao motor comum.

- A cada 4 meses (84 pregões): formação nos 252 pregões anteriores, universo top 50 por liquidez.
- Teste de Engle-Granger (log-preços ajustados) em todos os pares; entre os com p < 0,05, escolhe os 20 com maior
  Sharpe da regra simulada dentro da própria formação.
- Negociação nos 84 pregões seguintes: z-score do resíduo com média/desvio da formação; abre com |z| > 2,
  fecha com |z| < 0,5, stop de 7% de perda no par, prazo máximo de 50 pregões.
- Cada par aberto recebe 1/20 do capital em cada ponta (dollar-neutral). Sinal no fechamento, execução no dia seguinte.
"""
import itertools
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import coint

sys.path.insert(0, str(Path(__file__).parent))
warnings.filterwarnings("ignore")

N_UNIV, N_PARES, FORM, NEG = 50, 20, 252, 84
Z_IN, Z_OUT, STOP, MAXD = 2.0, 0.5, 0.07, 50


def simular_regra(z, ra, rb):
    """Retornos diários da regra num par (para escolher pares na formação). Long A/short B quando z < -2."""
    pos, dias, out = 0, 0, []
    for t in range(1, len(z)):
        out.append(pos * (ra[t] - rb[t]))
        if pos == 0 and abs(z[t]) > Z_IN:
            pos, dias = (-np.sign(z[t])), 0
        elif pos != 0:
            dias += 1
            if abs(z[t]) < Z_OUT or dias >= MAXD:
                pos = 0
    out = np.array(out)
    return out.mean() / out.std() * np.sqrt(252) if out.std() > 0 else -9


def alvos_pares(P):
    u = P.universo(N_UNIV)
    lp = np.log((1 + P.ret.fillna(0)).cumprod())
    R = P.ret.fillna(0)
    datas = P.datas
    W = []
    for ini in range(FORM, len(datas) - 1, NEG):
        d0 = datas[ini]
        nomes = u.loc[d0][u.loc[d0]].index
        janela = lp.iloc[ini - FORM:ini][nomes]
        janela = janela.loc[:, P.ret.iloc[ini - FORM:ini][nomes].notna().mean() > 0.95]
        cands = []
        for a, b in itertools.combinations(janela.columns, 2):
            x, y = janela[a].values, janela[b].values
            try:
                p = coint(x, y)[1]
            except Exception:
                continue
            if p < 0.05:
                beta = np.polyfit(y, x, 1)[0]
                res = x - beta * y
                mu, sd = res.mean(), res.std()
                z = (res - mu) / sd
                sr = simular_regra(z, R.iloc[ini - FORM:ini][a].values, R.iloc[ini - FORM:ini][b].values)
                cands.append((sr, a, b, beta, mu, sd))
        cands.sort(reverse=True)
        pares = cands[:N_PARES]
        fim = min(ini + NEG, len(datas))
        estado = {k: dict(pos=0, dias=0, pnl=0.0) for k in range(len(pares))}
        for t in range(ini, fim):
            w = pd.Series(0.0, index=P.close.columns)
            for k, (_, a, b, beta, mu, sd) in enumerate(pares):
                e = estado[k]
                z = ((lp.iloc[t][a] - beta * lp.iloc[t][b]) - mu) / sd
                if e["pos"] != 0:
                    e["pnl"] = (1 + e["pnl"]) * (1 + e["pos"] * (R.iloc[t][a] - R.iloc[t][b]) / 2) - 1
                    e["dias"] += 1
                    if abs(z) < Z_OUT or e["dias"] >= MAXD or e["pnl"] < -STOP or t == fim - 1:
                        e.update(pos=0, dias=0, pnl=0.0)
                elif abs(z) > Z_IN and t < fim - 1 and np.isfinite(z):
                    e.update(pos=-np.sign(z), dias=0, pnl=0.0)
                if e["pos"] != 0:
                    w[a] += e["pos"] / N_PARES
                    w[b] -= e["pos"] / N_PARES
            W.append(w.rename(datas[t]))
        print(d0.date(), "pares cointegrados:", len(cands), flush=True)
    return pd.DataFrame(W)
