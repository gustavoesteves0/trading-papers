"""Regras de sinal de cada estratégia testada. Cada função devolve pesos-alvo (datas de sinal x tickers).

Long-short: ponta comprada soma +1 e vendida soma -1 (R$ 1 comprado e R$ 1 vendido por R$ 1 de capital).
"""
import numpy as np
import pandas as pd


def _ls(sinal, univ, q_long, q_short, peso=None):
    """Compra os papéis com sinal >= quantil q_long e vende <= q_short, pesos iguais (ou 'peso')."""
    s = sinal.where(univ)
    hi = s.ge(s.quantile(q_long, axis=1), axis=0)
    lo = s.le(s.quantile(q_short, axis=1), axis=0)
    L = hi.astype(float) if peso is None else peso.where(hi, 0)
    S = lo.astype(float) if peso is None else peso.where(lo, 0)
    L = L.div(L.sum(axis=1), axis=0)
    S = S.div(S.sum(axis=1), axis=0)
    return (L.fillna(0) - S.fillna(0))


def fim_de_mes(P):
    d = pd.Series(P.datas, index=P.datas)
    return d.groupby(d.dt.to_period("M")).max().values


def fim_de_ano(P):
    d = pd.Series(P.datas, index=P.datas)
    return d.groupby(d.dt.year).max().values


def fim_de_semana(P):
    d = pd.Series(P.datas, index=P.datas)
    return d.groupby(d.dt.to_period("W")).max().values


def reversao_diaria(P, n=100, k=5):
    """Provisão de liquidez (Nagel 2012 / Larisch 2021): peso proporcional a -(retorno - mercado) em t-1..t-k."""
    u = P.universo(n)
    r = P.ret.where(u)
    ex = r.sub(r.mean(axis=1), axis=0)
    W = 0
    for j in range(k):
        x = -ex.shift(j).where(u)
        pos, neg = x.clip(lower=0), x.clip(upper=0)
        W = W + pos.div(pos.sum(axis=1), axis=0).fillna(0) + neg.div(-neg.sum(axis=1), axis=0).fillna(0)
    return (W / k).fillna(0)


def reversao_semanal(P, n=100):
    u = P.universo(n)
    r5 = np.expm1(np.log1p(P.ret.fillna(0)).rolling(5).sum())
    d = fim_de_semana(P)
    return _ls(-r5.loc[d], u.loc[d], 0.8, 0.2)


def reversao_mensal(P, n=100):
    u = P.universo(n)
    r21 = np.expm1(np.log1p(P.ret.fillna(0)).rolling(21).sum())
    d = fim_de_mes(P)
    return _ls(-r21.loc[d], u.loc[d], 0.8, 0.2)


def gap_abertura(P, n=100):
    """Opening price gap (RBE 2026 / BCB WP 644): compra tercil de maior desvio do retorno overnight (248 dias),
    vende o de menor. Rebalanceamento anual."""
    u = P.universo(n)
    sd = P.ret_on.rolling(248, min_periods=200).std()
    d = fim_de_ano(P)
    return _ls(sd.loc[d], u.loc[d], 2 / 3, 1 / 3)


def min_max(P, n=100, qual="MIN"):
    """MIN = -(menor retorno diário do mês): compra quartil de MIN alto, vende o de MIN baixo.
    MAX = maior retorno diário do mês: compra MAX baixo, vende MAX alto."""
    u = P.universo(n)
    d = fim_de_mes(P)
    m = P.ret.groupby(P.ret.index.to_period("M"))
    if qual == "MIN":
        s = -m.min()
    else:
        s = -m.max()
    s.index = d[: len(s)]
    return _ls(s, u.loc[d], 0.75, 0.25)


def loteria(P, n=200):
    """LSCORE (Kumar 2009, Barros 2026): preço < mediana, IVOL > mediana, assimetria > mediana.
    Compra LSCORE=0 e vende LSCORE=3."""
    u = P.universo(n)
    d = fim_de_mes(P)
    mkt = P.ret.where(u.shift(1).fillna(False).astype(bool)).mean(axis=1)
    per = P.ret.index.to_period("M")
    ex = P.ret.sub(mkt, axis=0)
    ivol = ex.groupby(per).std()
    sk = P.ret.groupby(per).skew()
    px = P.close.groupby(per).last()
    for x in (ivol, sk, px):
        x.index = d[: len(x)]
    U = u.loc[d]
    med = lambda x: x.where(U).median(axis=1)
    ls = (px.where(U).lt(med(px), axis=0).astype(int) + ivol.where(U).gt(med(ivol), axis=0).astype(int)
          + sk.where(U).gt(med(sk), axis=0).astype(int)).where(U)
    L = ls.eq(0).astype(float); S = ls.eq(3).astype(float)
    return L.div(L.sum(axis=1), axis=0).fillna(0) - S.div(S.sum(axis=1), axis=0).fillna(0)


def bab(P, n=200):
    """Betting against beta (como Balbuena e Roquete 2026): beta de 36 meses contra o mercado (igual-ponderado
    do universo), compra quartil de menor beta e vende o de maior, pesos iguais, sem alavancagem."""
    u = P.universo(n)
    d = fim_de_mes(P)
    mkt = P.ret.where(u.shift(1).fillna(False).astype(bool)).mean(axis=1)
    per = P.ret.index.to_period("M")
    rm = (1 + P.ret).groupby(per).prod(min_count=10) - 1
    mm = (1 + mkt).groupby(per).prod() - 1
    cov = rm.rolling(36, min_periods=24).cov(mm)
    beta = cov.div(mm.rolling(36, min_periods=24).var(), axis=0)
    beta.index = d[: len(beta)]
    return _ls(-beta, u.loc[d], 0.75, 0.25)


def momentum(P, n=100):
    """Momentum 12-1: retorno de t-252 a t-21, quintis, mensal."""
    u = P.universo(n)
    lr = np.log1p(P.ret.fillna(0))
    s = lr.rolling(231, min_periods=200).sum().shift(21)
    d = fim_de_mes(P)
    return _ls(s.loc[d], u.loc[d], 0.8, 0.2)


def overnight_sort(P, n=100):
    """Tug of War (Lou, Polk e Skouras 2019): ordena pelo retorno overnight acumulado dos últimos 12 meses;
    compra o quintil de maior, vende o de menor; mensal; carrega fechamento a fechamento."""
    u = P.universo(n)
    s = np.log1p(P.ret_on).rolling(252, min_periods=200).sum()
    d = fim_de_mes(P)
    return _ls(s.loc[d], u.loc[d], 0.8, 0.2)
