import sys, pandas as pd
sys.path.insert(0,'.')
import engine as E, pares, rodar_todos as R
P = E.Painel()
import os
if os.path.exists('/home/claude/data/alvo_pares.pkl'):
    alvo = pd.read_pickle('/home/claude/data/alvo_pares.pkl')
else:
    alvo = pares.alvos_pares(P)
    alvo.to_pickle('/home/claude/data/alvo_pares.pkl')
mkt = P.mercado_ew(100)
r = R.rodar_uma(P, "pares-cointegrados", None, 50, "Pares cointegrados (Caldeira e Moura 2013)", "2013-selection-of-a-portfolio-of", mkt, alvo=alvo)
d = pd.read_csv(R.RAIZ / "resumo.csv"); d = d[d.slug != "pares-cointegrados"]
pd.concat([d, pd.DataFrame([r])]).to_csv(R.RAIZ / "resumo.csv", index=False, float_format="%.4f")
print(r)
