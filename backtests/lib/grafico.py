"""Gráficos de retorno acumulado (em % e em log) a partir do serie_diaria.csv de cada backtest."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter

SERIES = [("bruto_lag0", "bruto, mesmo fechamento (como no paper)", ":"),
          ("bruto_lag1", "bruto, executa no fechamento seguinte", "--"),
          ("liquido", "líquido (base)", "-"),
          ("liquido_x2", "líquido, custos e aluguel x2", "-.")]


def plotar(df, titulo, destino):
    """Gera dois gráficos: destino (retorno acumulado em %) e destino com sufixo _log (log do retorno acumulado)."""
    destino = Path(destino)
    for escala in ("pct", "log"):
        fig, ax = plt.subplots(figsize=(9, 4.5))
        for col, nome, ls in SERIES:
            if col not in df:
                continue
            fator = (1 + df[col].fillna(0)).cumprod()
            total = f"{(fator.iloc[-1] - 1) * 100:+.0f}%".replace(".", ",")
            y = (fator - 1) * 100 if escala == "pct" else np.log(fator)
            ax.plot(y, ls, label=f"{nome}: {total}")
        ax.axhline(0, color="grey", lw=0.5)
        if escala == "pct":
            ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
            ax.set_ylabel("retorno acumulado (composto)")
        else:
            ax.set_ylabel("log do retorno acumulado")
        ax.set_title(titulo)
        ax.legend(fontsize=8)
        fig.tight_layout()
        out = destino if escala == "pct" else destino.with_name(destino.stem + "_log" + destino.suffix)
        fig.savefig(out, dpi=110)
        plt.close(fig)


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    for csv in sorted(raiz.glob("*/serie_diaria.csv")):
        titulo = (csv.parent / "resultado.md").read_text().splitlines()[0].replace("# Backtest: ", "")
        plotar(pd.read_csv(csv, index_col=0, parse_dates=True), titulo, csv.parent / "grafico.png")
        print("ok", csv.parent.name)
