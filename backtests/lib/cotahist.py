"""Leitura dos arquivos COTAHIST da B3 (layout oficial de 245 posições).

Mantém só o mercado à vista (TPMERC 010) nos códigos BDI 02 (lote padrão) e
14 (ETFs/certificados). Gera um parquet por ano com preços em R$.
"""
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd

# (nome, início 1-indexado, fim inclusivo, divisor)
CAMPOS = [
    ("data", 3, 10, None), ("bdi", 11, 12, None), ("ticker", 13, 24, None),
    ("tpmerc", 25, 27, None), ("nome", 28, 39, None), ("especi", 40, 49, None),
    ("abe", 57, 69, 100), ("max", 70, 82, 100), ("min", 83, 95, 100),
    ("med", 96, 108, 100), ("ult", 109, 121, 100), ("ofc", 122, 134, 100),
    ("ofv", 135, 147, 100), ("neg", 148, 152, 1), ("qtd", 153, 170, 1),
    ("vol", 171, 188, 100), ("fatcot", 211, 217, 1), ("isin", 231, 242, None),
]


def parse_zip(path: Path) -> pd.DataFrame:
    with zipfile.ZipFile(path) as z:
        raw = z.read(z.namelist()[0]).decode("latin-1")
    linhas = [l for l in raw.splitlines()
              if l.startswith("01") and l[24:27] == "010" and l[10:12] in ("02", "14")]
    cols = {}
    for nome, a, b, div in CAMPOS:
        s = [l[a - 1:b] for l in linhas]
        if div is None:
            cols[nome] = pd.Series(s).str.strip()
        else:
            cols[nome] = pd.to_numeric(pd.Series(s), errors="coerce") / div
    df = pd.DataFrame(cols)
    df["data"] = pd.to_datetime(df["data"], format="%Y%m%d")
    # preços cotados por lote (fatcot > 1) viram preço por ação
    for c in ["abe", "max", "min", "med", "ult", "ofc", "ofv"]:
        df[c] = df[c] / df["fatcot"].where(df["fatcot"] > 0, 1)
    return df.drop(columns=["tpmerc"])


if __name__ == "__main__":
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    for z in sorted(src.glob("COTAHIST_A*.ZIP")):
        out = dst / (z.stem + ".parquet")
        if out.exists():
            continue
        try:
            df = parse_zip(z)
        except zipfile.BadZipFile:
            print("zip inválido:", z.name)
            continue
        df.to_parquet(out, index=False)
        print(z.name, len(df), df["data"].min().date(), df["data"].max().date())
