"""Baixa dividendos (inclui JCP) e desdobramentos do Yahoo Finance para tickers da B3.

Uso: python3 yahoo_eventos.py candidatos.csv saida_dir
Salva um JSON por ticker; ticker sem dados no Yahoo (ex.: deslistado) fica registrado em faltantes.txt.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

lista = [l.strip() for l in open(sys.argv[1]) if l.strip() and l.strip() != "0"]
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
falt = open(out / "faltantes.txt", "a")
for t in lista:
    f = out / f"{t}.json"
    if f.exists():
        continue
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{t}.SA?period1=946684800"
           f"&period2=1800000000&interval=1d&events=div,split")
    for tent in range(4):
        r = subprocess.run(["curl", "-s", "-m", "30", "-A", "Mozilla/5.0", url], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
        except json.JSONDecodeError:
            time.sleep(5 * (tent + 1)); continue
        break
    else:
        falt.write(t + "\terro\n"); continue
    res = (d.get("chart") or {}).get("result")
    if not res:
        falt.write(t + "\tsem_dados\n"); continue
    res = res[0]
    ev = res.get("events", {})
    adj = res.get("indicators", {}).get("adjclose", [{}])[0].get("adjclose")
    json.dump({"ticker": t, "dividends": ev.get("dividends", {}), "splits": ev.get("splits", {}),
               "timestamp": res.get("timestamp"), "close": res["indicators"]["quote"][0].get("close"),
               "adjclose": adj}, open(f, "w"))
    time.sleep(0.4)
