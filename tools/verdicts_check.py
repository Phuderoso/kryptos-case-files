#!/usr/bin/env python3
"""Valida VERDICTS.csv (schema v1): colunas, vocabulario de rotulos, ids de caso, formatos.
Uso: python3 tools/verdicts_check.py [VERDICTS.csv] [--git]   (--git: confere que os commits existem)
Sai com codigo 1 se achar qualquer problema."""
import csv, glob, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verdicts_build import COLUMNS, VOCAB  # noqa: E402

path = next((a for a in sys.argv[1:] if not a.startswith("--")), "VERDICTS.csv")
use_git = "--git" in sys.argv
errs = []


def err(i, msg):
    errs.append("linha %d: %s" % (i, msg))


# ids de caso existentes (prefixo numerico do arquivo; numeros duplicados viram 100a, 100b, ...)
by_num = {}
for f in sorted(glob.glob("case-file/*.md")):
    by_num.setdefault(int(re.match(r"(\d+)", os.path.basename(f)).group(1)), []).append(f)
CASES = set()
for n, fs in by_num.items():
    if len(fs) == 1:
        CASES.add(str(n))
    else:
        CASES.update(str(n) + "abcdefg"[i] for i in range(len(fs)))

with open(path, encoding="utf-8", newline="") as fh:
    rd = csv.reader(fh)
    header = next(rd)
    if header != COLUMNS:
        errs.append("cabecalho diferente do schema v1.\n  esperado: %s\n  obtido:   %s" % (",".join(COLUMNS), ",".join(header)))
        print("\n".join(errs))
        sys.exit(1)
    seen = set()
    n = 0
    covered = set()
    for i, row in enumerate(rd, start=2):
        n += 1
        if len(row) != len(COLUMNS):
            err(i, "numero de campos %d != %d" % (len(row), len(COLUMNS)))
            continue
        r = dict(zip(COLUMNS, row))
        key = tuple(row)
        if key in seen:
            err(i, "linha duplicada")
        seen.add(key)
        if r["repo"] != "kryptos-case-files":
            err(i, "repo inesperado: %r" % r["repo"])
        if r["case_id"] not in CASES:
            err(i, "case_id %r nao tem arquivo em case-file/" % r["case_id"])
        covered.add(r["case_id"])
        if r["label"] and r["label"] not in VOCAB:
            err(i, "rotulo fora do vocabulario: %r" % r["label"])
        if r["cycle"] and not re.fullmatch(r"\d+(-\d+)?", r["cycle"]):
            err(i, "cycle invalido: %r" % r["cycle"])
        if r["date_utc"] and not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date_utc"]):
            err(i, "date_utc deve ser AAAA-MM-DD: %r" % r["date_utc"])
        if r["seeds"] and not re.fullmatch(r"\d+(-\d+)?(,\d+(-\d+)?)*", r["seeds"]):
            err(i, "seeds deve ser faixa 'a-b' ou lista separada por virgula: %r" % r["seeds"])
        for a, b in (("plants_hit", "plants_total"), ("nulls_hit", "nulls_total")):
            if bool(r[a]) != bool(r[b]):
                err(i, "%s e %s devem vir juntos" % (a, b))
            elif r[a]:
                if not (r[a].isdigit() and r[b].isdigit() and int(r[a]) <= int(r[b])):
                    err(i, "%s/%s invalidos: %r/%r" % (a, b, r[a], r[b]))
        if r["p_rank"]:
            try:
                if not 0 <= float(r["p_rank"]) <= 1:
                    err(i, "p_rank fora de [0,1]")
            except ValueError:
                err(i, "p_rank nao numerico: %r" % r["p_rank"])
        for c in ("power", "informative_frac", "alpha"):
            if r[c]:
                try:
                    float(r[c])
                except ValueError:
                    err(i, "%s nao numerico: %r" % (c, r[c]))
        if r["multiplicity"] and not re.fullmatch(r"(Holm|BH|Westfall-Young|none)(\(.+\))?", r["multiplicity"]):
            err(i, "multiplicity deve ser Holm|BH|Westfall-Young|none com familia opcional entre parenteses")
        if r["correction_of"]:
            m = re.fullmatch(r"([a-z0-9-]+):([0-9]+[a-g]?):(.*)", r["correction_of"])
            if not m:
                err(i, "correction_of deve ser repo:case_id:cell: %r" % r["correction_of"])
            elif m.group(1) == "kryptos-case-files" and m.group(2) not in CASES:
                err(i, "correction_of aponta para caso inexistente: %r" % r["correction_of"])
        if use_git:
            for c in ("prereg_commit", "result_commit"):
                if r[c] and subprocess.run(["git", "cat-file", "-e", r[c] + "^{commit}"], capture_output=True).returncode:
                    err(i, "%s %s nao existe no git" % (c, r[c]))
        if any(re.search(r"/hom[e]/bo[x]|/workspac[e]", v) for v in row):
            err(i, "caminho local no CSV")
    missing = CASES - covered
    if missing:
        errs.append("casos sem nenhuma linha: %s" % ", ".join(sorted(missing, key=lambda x: (int(re.match(r"\d+", x).group()), x))))
if errs:
    print("\n".join(errs[:60]))
    print("FALHOU: %d problema(s) em %d linhas" % (len(errs), n))
    sys.exit(1)
print("OK: %d linhas, %d casos, schema v1" % (n, len(covered)))
