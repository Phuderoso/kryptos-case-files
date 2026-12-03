#!/usr/bin/env python3
"""Confere a repro do ciclo 248 (caso 234) contra o que o caso publica.
uso: check_c248.py hits248.tsv plants248.json
Esperado (case-file/234-*.md): K4 0 acertos em M e em p<=23; K4 236 acertos em p=24; media dos 24 nulos em p=24 = 233.5;
plantas 20/20 recuperadas na (permutacao, camada) verdadeira (semente 209822)."""
import json, sys, collections

hits, plants = sys.argv[1], sys.argv[2]
H = collections.defaultdict(list)
for line in open(hits):
    f = line.rstrip("\n").split("\t")
    if f[0] == "HIT":
        H[f[1]].append(f[2:])  # perm alph form p ord
fail = []
k4 = H["K4"]
m = [h for h in k4 if h[1] == "M"]
low = [h for h in k4 if h[1] != "M" and int(h[3]) <= 23]
p24 = [h for h in k4 if h[1] != "M" and int(h[3]) == 24]
print("K4: M=%d, p<=23=%d, p24=%d" % (len(m), len(low), len(p24)))
if m or low:
    fail.append("K4 deveria ter 0 acertos em M e p<=23")
if len(p24) != 236:
    fail.append("K4 p24 deveria ser 236, veio %d" % len(p24))
nul = [sum(1 for h in H["NU%02d" % i] if h[1] != "M" and int(h[3]) == 24) for i in range(24)]
mean = sum(nul) / 24
print("nulos p24: media %.1f (publicado 233.5)" % mean)
if round(mean, 1) != 233.5:
    fail.append("media dos nulos em p24 deveria ser 233.5, veio %.3f" % mean)
ok = 0
for pl in json.load(open(plants)):
    a, f, p, o = pl["sub"]
    want = [str(pl["perm"]), a if f != "M" else "M", f if f != "M" else "M", str(p), o if f != "M" else "-"]
    found = any(h[:5] == want or (f == "M" and h[0] == str(pl["perm"]) and h[1] == "M") for h in H[pl["label"]])
    ok += found
    if not found:
        fail.append("planta %s nao recuperada em %s" % (pl["label"], want))
print("plantas recuperadas: %d/20 (exigido 20/20)" % ok)
if fail:
    print("FALHOU:\n  " + "\n  ".join(fail))
    sys.exit(1)
print("OK: ciclo 248 reproduzido (subconjunto registrado = completo)")
