"""Writes plants254.tsv: gate P (20 planted sigma + small key, seed 209850) and gate E (10 one-error plants, seed 209853).
Columns: name, idn, map, k, wp, nerr, CT97. Usage: plants254.py ALPHA THEMED OUT"""
import sys, random
from common254 import *
AL, TH = load(sys.argv[1], NA), load(sys.argv[2], NT)
out = open(sys.argv[3], 'w')
rng = random.Random(209850)
for i in range(20):
    m = i % 8 + 1; wp = i % 4
    ct, (idn, m, k, wp) = plant(AL, TH, rng, m, wp)
    out.write(f"P{i}\t{idn}\t{m}\t{k}\t{wp}\t0\t{''.join(chr(65 + c) for c in ct)}\n")
rng = random.Random(209853)
for i in range(10):
    m = (i * 3) % 8 + 1; wp = i % 2
    ct, (idn, m, k, wp) = plant(AL, TH, rng, m, wp, nerr=1)
    out.write(f"E{i}\t{idn}\t{m}\t{k}\t{wp}\t1\t{''.join(chr(65 + c) for c in ct)}\n")
