# PREREG252 — Cycle 252 (free slot): the case 236 families that were run direct only, behind the transposition banks (I-443)

Filed 2026-12-03 12:41 MST (UTC−7), **before** any plant, null or K4 run with `rest252.bin`. Base: origin/main **ba59122** (c251 published as 3ba7a08 / 1c2fb0a, then the CI fix ba59122). Case file 237.
Slots (I-446): **252 free**, 253 audit, 254 new family. Seeds: timing-smoke text **209836** (declared below, not a null), plants **209837**, nulls **209838–209843**; next free after this cycle **209844**.

## Why this item (free slot; choice among I-393 / I-400 / I-406 / I-421 / I-422 / I-434 / I-436 / I-443)
- **I-443 chosen.** Case 236 froze 67,128 named-sequence letter windows but, for budget, ran only tier B (11,940) behind bank.bin / all.bin. The other **55,188** windows (German with SUD, French 32 / 16 / 8, English with BY as B / omitted, German / French X-joined, element names / symbols / name lengths) were tested **direct only**. A K3-style transposition plus a plain-sight running key is the house's central layered model, so the blind spot is the cheapest real extension of a frozen list: no new list, no new model, no new gate.
- The others stay queued: I-406 needs a sourced word split of K1–K3; I-421 is a 5–8 min SA/SAT design that needs its own plant ladder; I-393 needs ≥ 36 fresh gn217 nulls (~10 min); I-400 / I-422 / I-434 / I-436 are lower value or provenance-only.

## Disclosed before filing
- Window list = **`keys251.bin` windows 11,940–67,127** (`rest252.bin`, sha 96516861…8d79, 55,188 windows; rebuilt from `tools/cycle251/keys251.bin.gz`, sha of the unpacked file 88bd88c2…9f31; rest index w ↔ keys251 window 11,940 + w). Frozen in case 236, unchanged; no window is added or dropped.
- **Timing smoke (declared, `smoke252_time.txt`):** one shuffled K4 text (seed **209836**, `smoke252.txt` sha b08cfb40…7519), never a null, never scored. (1) `gn217` with 2,760 rest windows: bank killed by a 200 s timeout, all.bin ≈ 230 s → gn217's cost is the (X, Y, form) pair loop, almost independent of the window count, so the full rest behind both banks with nulls would be ≈ 15–20 min (over the 8-min budget, I-445). (2) **`gn252`** (below), all rest windows, row stride 20 (I-445 rule: the exact scope file at ≥ 1/20): bank 9.0 s, all.bin 9.0 s, 0 hits → full scale ≈ 180 s per scope.
- **New tool `gn252.c`** (sha 3a30d483…8d4d, `gcc -O3 -march=x86-64-v2 -fopenmp`): gn217's model Q, hit rule (≥ 23 / 24 crib seats, two 4-seat anchors), H / T line format and counts, with a faster pair loop for the permutation scopes (one pair loop per (S, dir) probing both ix indexes; ix 0 index built once; anchors computed first behind an occupancy bitmap; 97-letter guard, I-437). Direct mode = gn217's code. Before filing it was compared with gn217 on 4 case-236 plants (tier B, row stride 2000): sorted outputs identical 4 / 4. **Gate E** below repeats this on all 20 new plants.
- `gn217.c` unchanged (97bae55f…d793), `check237.py` unchanged (42e8ad28…5a48). `plants252.tsv` (acebc1b9…23e0) and `nulls252.tsv` (6f4afb5a…6f46) generated before filing, not run. Plant windows by family: ELN 5, DE32X 3, EN32O 3, FR16 2, EN32B 2, ELNX 2, ELNUKX 1, FR8 1, DE32U 1.
- No K4 run of any kind with `rest252.bin` behind a bank has been made. (Direct, all 67,128 windows: case 236, 0 hits.)

## Model and commands
`gn252` model Q (as gn217, cases 219–236): one transposition row S from bank.bin (165,065 K3-style rows) or all.bin (165,782 rows: K3-law decimations / routes), dir 0 / 1, Vig / variant / Beaufort on two keyed alphabets from `themed144.bin` (144²), key on plaintext index (ix 0) or carved index (ix 1); hit = ≥ 23 / 24 crib seats agree (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73).
- `runP.sh` (gate P / E / T): 20 plants (ids 0–9 bank, 10–19 all.bin; odd ids one corrupted crib letter → 10 one-error plants), each on its own row slice (row stride 2000, offset row mod 2000), gn252 and gn217 on the same slice.
- `runA.sh` (Part A): **K4 full scale**, rest252 behind bank.bin and all.bin (timeout 300 s per scope); **6 nulls** 209838–209843 (shuffled K4) at **row stride 20**, offset 0, both scopes (timeout 60 s per run). Wall and load average logged per step (I-445).
- Whole run `setsid timeout 660 ./runAll.sh` in its own process group (expected ≈ 8–9 min: P ≈ 1 min, K4 ≈ 6 min, nulls ≈ 2 min). Only that process group may be killed.

## Gates and labels (frozen)
- **P:** ≥ 19 / 20 plants recovered with the planted (w, form, X, Y, perm, dir, ix) and ≤ 1 letter off the planted plaintext; Wilson reported. **E:** gn252 and gn217 sorted outputs identical on 20 / 20 plant slices; any DIFF → gn252 is not trusted and Part A is labelled `INSUFFICIENT-DISCRIMINATION` (no verdict from it). **T:** `check237.py` re-derives every plant H line; mismatches 0.
- **Expected chance hits (I-425):** P(≥ 23 / 24 | random) = 6.6 × 10⁻³²; cells per scope ≈ 165,000 rows × 2 dir × 2 ix × 3 forms × 144² × 55,188 ≈ 2.3 × 10¹⁵ → expected false hits ≈ 1.5 × 10⁻¹⁶ per scope. A null hit is a machinery alarm.
- **I-342 NC bar** for any K4 / null H line (as PREREG239 / 251); candidate only if NC ≥ bar **and** the 97 letters read as English with both cribs at the official positions.
- **Labels:** K4 0 hits with P and E passing → `EXACT-EXCL` within the frozen list and model Q behind bank / all.bin (one wrong crib letter tolerated); hits failing the bar and null-like → `NO-SIGNAL`; P failing → `INSUFFICIENT-DISCRIMINATION`. A K4 scope killed by its timeout → `NOT TESTED` for that scope (declared deviation, no rerun this cycle).

## Honesty clause
Any plain-English decrypt with both cribs at the official positions and NC ≥ bar is reported prominently and reproduced independently (gn217 on the same row) before being called a solution. Nothing is submitted anywhere.
