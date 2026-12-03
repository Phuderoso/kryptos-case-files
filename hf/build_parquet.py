#!/usr/bin/env python3
"""Converte VERDICTS.csv (schema v1) em Parquet para um dataset do Hugging Face. NAO envia nada.
Uso (na raiz do repo):  python3 hf/build_parquet.py [--out hf/out]
Requer: pip install pyarrow     Saida: <out>/verdicts.parquet + <out>/README.md (copia do cartao hf/README.md)
Tipos: contagens inteiras anuláveis; alpha/power/informative_frac/p_rank double anuláveis; o resto string.
Campo vazio no CSV vira nulo no Parquet (nunca 0)."""
import argparse, csv, os, shutil, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from verdicts_build import COLUMNS  # noqa: E402

import pyarrow as pa
import pyarrow.parquet as pq

INT_COLS = ["plants_hit", "plants_total", "nulls_hit", "nulls_total"]
FLOAT_COLS = ["p_rank", "alpha", "power", "informative_frac"]

ap = argparse.ArgumentParser()
ap.add_argument("--csv", default="VERDICTS.csv")
ap.add_argument("--out", default=os.path.join("hf", "out"))
a = ap.parse_args()

with open(a.csv, encoding="utf-8", newline="") as fh:
    rd = csv.DictReader(fh)
    if rd.fieldnames != COLUMNS:
        sys.exit("cabecalho do CSV diferente do schema v1")
    rows = list(rd)


def col(name):
    vals = [r[name] if r[name] != "" else None for r in rows]
    if name in INT_COLS:
        return pa.array([int(v) if v is not None else None for v in vals], type=pa.int32())
    if name in FLOAT_COLS:
        return pa.array([float(v) if v is not None else None for v in vals], type=pa.float64())
    return pa.array(vals, type=pa.string())


table = pa.table({c: col(c) for c in COLUMNS})
os.makedirs(a.out, exist_ok=True)
pq.write_table(table, os.path.join(a.out, "verdicts.parquet"), compression="zstd")
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md"), os.path.join(a.out, "README.md"))
back = pq.read_table(os.path.join(a.out, "verdicts.parquet"))
assert back.num_rows == len(rows) and back.column_names == COLUMNS
print("ok: %d linhas, %d colunas -> %s" % (back.num_rows, back.num_columns, os.path.join(a.out, "verdicts.parquet")))
