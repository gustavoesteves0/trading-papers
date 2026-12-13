"""Gráfico de retorno acumulado em % (composto) a partir do serie_diaria.csv de cada backtest."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter

SERIES = [("bruto_lag0", "bruto, mesmo fechamento (como no paper)", ":"),
          ("bruto_lag1", "bruto, executa no fechamento seguinte", "--"),
          ("liquido", "líquido (base)", "-"),
          ("liquido_x2", "líquido, custos e aluguel x2", "-.")]


def plotar(df, titulo, destino):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for col, nome, ls in SERIES:
        if col in df:
            acum = ((1 + df[col].fillna(0)).cumprod() - 1) * 100
            ax.plot(acum, ls, label=f"{nome}: {acum.iloc[-1]:+.0f}%".replace(".", ","))
    ax.axhline(0, color="grey", lw=0.5)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.set_title(titulo)
    ax.set_ylabel("retorno acumulado (composto)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(destino, dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    for csv in sorted(raiz.glob("*/serie_diaria.csv")):
        titulo = (csv.parent / "resultado.md").read_text().splitlines()[0].replace("# Backtest: ", "")
        plotar(pd.read_csv(csv, index_col=0, parse_dates=True), titulo, csv.parent / "grafico.png")
        print("ok", csv.parent.name)
