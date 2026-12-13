"""Motor de backtest diário para ações da B3, com custos explícitos.

Convenções
- Sinal calculado no fechamento do dia t só com dados até t. A carteira-alvo é executada no fechamento de t+lag
  (lag=1 por padrão: não dá para negociar no mesmo preço que gerou o sinal).
- Entre rebalanceamentos os pesos flutuam com os preços (o giro e o custo incluem esse drift).
- Long-short: R$ C comprado e R$ C vendido por R$ C de capital; o retorno é sobre C e não inclui o CDI do colateral
  (é um retorno em excesso). Long-only: retorno total; o Sharpe usa o excesso sobre o CDI.

Custos (por lado, sobre o valor negociado)
- taxas: tarifas B3 (negociação no leilão + CCP + TTA = 2,575 bps) + corretagem 1 bp = 3,575 bps
- meio-spread: (oferta de venda - oferta de compra) / (2 * mid) no fechamento do dia, do COTAHIST;
  sem cotação válida usa a mediana do papel; piso de 2 bps
- impacto: Y * vol_diária * sqrt(valor negociado / volume médio diário), modelo da raiz quadrada, Y = 0.5,
  com capital C (padrão R$ 50 mi por ponta em valores de hoje). O capital é escalado pelo tamanho do mercado em
  cada data (soma do volume médio dos 100 papéis mais líquidos relativa ao último ano), para não punir 2002 com
  um fundo do tamanho de 2026.
- aluguel: a ponta vendida paga taxa x nocional; a ponta comprada é doada e recebe taxa x nocional (doar=True).
  Sem custo de transação do aluguel e sem recall. Taxa por faixa de liquidez (ranking de volume médio de 63 dias):
  top 50 = 1%, 51-100 = 3%, 101-200 = 6%, acima de 200 = 12% a.a. (provisório: falta histórico por papel)
Impostos não são considerados.
"""
import numpy as np
import pandas as pd

# Tarifas B3 para ações à vista, operação normal (não day trade), investidor com ADTV mensal > R$ 3 mi,
# executando no leilão de fechamento (tabela da B3, consultada em dez/2026): negociação 0,007% (leilão)
# + CCP 0,01615% + TTA 0,0026% = 0,02575%. Corretagem: 1 bp. Total por lado: 3,575 bps.
TARIFA_B3 = 0.00007 + 0.0001615 + 0.000026
CORRETAGEM = 0.0001
CUSTO_TAXAS = TARIFA_B3 + CORRETAGEM
PISO_SPREAD = 0.0002
Y_IMPACTO = 0.5
FAIXAS_ALUGUEL = [(50, 0.01), (100, 0.03), (200, 0.06), (10**9, 0.12)]


class Painel:
    def __init__(self, path="/home/claude/data/panel.pkl", inicio="2001-01-01", so_cobertos=False):
        P = pd.read_pickle(path)
        self.__dict__.update(P)
        sl = slice(inicio, None)
        cols = self.cobertura.index[self.cobertura] if so_cobertos else self.close.columns
        for k in ["close", "open", "mid", "vol", "neg", "hs", "ret", "ret_oc", "ret_on"]:
            setattr(self, k, getattr(self, k).loc[sl, cols])
        self.datas = self.close.index
        # saneamento: retornos diários acima de +100% ou abaixo de -75% são tratados como erro de ajuste
        # (desdobramento/grupamento mal identificado) e viram NaN
        ruim = (self.ret > 1.0) | (self.ret < -0.75)
        self.ret = self.ret.mask(ruim)
        self.ret_on = self.ret_on.mask(ruim | (self.ret_on > 1.0) | (self.ret_on < -0.75))
        self.ret_oc = self.ret_oc.mask((self.ret_oc > 1.0) | (self.ret_oc < -0.75))
        v = self.vol.fillna(0)
        self.adv = v.rolling(63, min_periods=40).median()
        self.dias_neg = self.close.notna().rolling(63, min_periods=1).mean()
        self.sigma = self.ret.rolling(63, min_periods=40).std()
        self.rank_adv = self.adv.rank(axis=1, ascending=False)
        hs_med = self.hs.rolling(252, min_periods=20).median()
        self.hs_f = self.hs.fillna(hs_med).fillna(0.002).clip(lower=PISO_SPREAD)
        self.raiz = self.close.columns.str[:4]
        self.cdi = self.cdi.reindex(self.datas).fillna(0)
        # tamanho do mercado: soma do volume médio dos 100 papéis mais líquidos; usado para escalar o capital
        # ao longo do tempo (R$ 50 mi hoje equivalem a bem menos em 2002, quando a bolsa negociava muito menos)
        top = self.adv.where(self.rank_adv <= 100).sum(axis=1)
        self.escala_mercado = (top / top.iloc[-252:].mean()).clip(lower=1e-3)

    def universo(self, n=100, preco_min=1.0, uma_classe=True):
        """Máscara (datas x tickers) dos n papéis mais líquidos em cada dia, só com dados até o dia."""
        ok = (self.dias_neg >= 0.9) & (self.close.ffill() >= preco_min) & self.adv.notna()
        adv = self.adv.where(ok)
        if uma_classe:
            # mantém só a classe mais líquida de cada empresa (raiz do ticker)
            a = adv.T.groupby(self.raiz).transform("max").T
            adv = adv.where(adv.eq(a))
        r = adv.rank(axis=1, ascending=False)
        return r <= n

    def mercado_ew(self, n=100):
        u = self.universo(n).shift(1).fillna(False).astype(bool)
        return self.ret.where(u).mean(axis=1)


def taxa_aluguel(rank):
    out = np.full(rank.shape, FAIXAS_ALUGUEL[-1][1])
    for lim, tx in reversed(FAIXAS_ALUGUEL):
        out = np.where(rank <= lim, tx, out)
    return out


def rodar(P, alvo, lag=1, capital=50e6, mult_custo=1.0, mult_aluguel=1.0, long_only=False, doar=True):
    """alvo: DataFrame de pesos-alvo (linhas só nas datas de sinal). Retorna DataFrame diário com
    bruto, custo, aluguel, liquido, giro."""
    alvo = alvo.reindex(columns=P.close.columns).fillna(0.0)
    exec_idx = {}
    for d, row in alvo.iterrows():
        i = P.datas.searchsorted(d) + lag
        if i < len(P.datas):
            exec_idx[i] = row.values
    R = P.ret.fillna(0.0).values
    HS = P.hs_f.values
    SIG = P.sigma.fillna(0.03).values
    ADV = P.adv.fillna(0).values
    RK = P.rank_adv.fillna(10**6).values
    CAP = (capital * P.escala_mercado).values
    n, m = R.shape
    w = np.zeros(m)
    out = np.zeros((n, 5))
    for i in range(n):
        r = R[i]
        bruto = float(w @ r)
        if w.any():
            w = w * (1 + r) / (1 + bruto) if not long_only else w * (1 + r) / (1 + bruto)
        short = np.minimum(w, 0)
        tx = taxa_aluguel(RK[i])
        # aluguel: a ponta vendida paga a taxa sobre o nocional; a ponta comprada, se doada, recebe a mesma taxa.
        # Sem custo de transação do aluguel e sem recall (premissa definida pelo Gustavo).
        alug = float(-(short * tx).sum()) / 252 * mult_aluguel
        if doar:
            alug -= float((np.maximum(w, 0) * tx).sum()) / 252 * mult_aluguel
        custo = giro = 0.0
        if i in exec_idx:
            tgt = exec_idx[i]
            dw = np.abs(tgt - w)
            giro = float(dw.sum())
            with np.errstate(divide="ignore", invalid="ignore"):
                part = np.where(ADV[i] > 0, dw * CAP[i] / np.where(ADV[i] > 0, ADV[i], 1.0), 1.0)
            imp = Y_IMPACTO * SIG[i] * np.sqrt(np.clip(part, 0, 10))
            custo = float((dw * (CUSTO_TAXAS + HS[i] + imp)).sum()) * mult_custo
            w = tgt.copy()
        out[i] = [bruto, custo, alug, bruto - custo - alug, giro]
    df = pd.DataFrame(out, index=P.datas, columns=["bruto", "custo", "aluguel", "liquido", "giro"])
    return df


def metricas(r, cdi=None, long_only=False):
    r = r.dropna()
    ex = r - cdi.reindex(r.index).fillna(0) if (long_only and cdi is not None) else r
    anos = len(r) / 252
    eq = (1 + r).cumprod()
    dd = (eq / eq.cummax() - 1).min()
    mens = (1 + r).resample("ME").prod() - 1
    anual = (1 + r).resample("YE").prod() - 1
    sr = ex.mean() / ex.std() * np.sqrt(252) if ex.std() > 0 else np.nan
    return dict(ret_aa=(eq.iloc[-1] ** (1 / anos) - 1) if anos > 0 else np.nan, vol_aa=r.std() * np.sqrt(252),
                sharpe=sr, t=ex.mean() / ex.std() * np.sqrt(len(ex)) if ex.std() > 0 else np.nan,
                max_dd=dd, pior_mes=mens.min(), anos_pos=(anual > 0).mean(), n_anos=anos)


PERIODOS = [("2001-2007", "2001", "2007"), ("2008-2009", "2008", "2009"), ("2010-2015", "2010", "2015"),
            ("2016-2019", "2016", "2019"), ("2020-2021", "2020", "2021"), ("2022-2026", "2022", "2026")]


def cenarios(r, mkt, cdi):
    """Sharpe e retorno médio anualizado por subperíodo e por regime (mensal)."""
    rows = []
    for nome, a, b in PERIODOS:
        x = r.loc[a:b].dropna()
        if len(x) > 60:
            rows.append(("período", nome, x.mean() * 252, x.mean() / x.std() * np.sqrt(252)))
    m_m = (1 + mkt).resample("ME").prod() - 1
    vol_m = mkt.rolling(63).std().resample("ME").last()
    cdi_m = cdi.resample("ME").mean()
    r_m = (1 + r).resample("ME").prod() - 1
    df = pd.DataFrame(dict(r=r_m, mkt=m_m, vol=vol_m.shift(1), cdi=cdi_m.shift(1))).dropna()
    def add(tipo, nome, mask):
        x = df.r[mask]
        if len(x) > 6:
            rows.append((tipo, nome, x.mean() * 12, x.mean() / x.std() * np.sqrt(12) if x.std() > 0 else np.nan))
    add("regime", "mercado em alta (mês)", df.mkt > 0)
    add("regime", "mercado em queda (mês)", df.mkt <= 0)
    add("regime", "vol alta (acima da mediana)", df.vol > df.vol.median())
    add("regime", "vol baixa", df.vol <= df.vol.median())
    add("regime", "juro alto (CDI acima da mediana)", df.cdi > df.cdi.median())
    add("regime", "juro baixo", df.cdi <= df.cdi.median())
    return pd.DataFrame(rows, columns=["tipo", "cenário", "ret_aa", "sharpe"])
