# Case 231 — Trifid with separate fractionation and recombination cubes: Trifid + any simple substitution, row-order variants, keyword cube pairs (cycle 245)

**Slot:** new family (I-415). Idea **I-404** (widened; tested here); new **I-416–I-420**.
Pre-registered as [PREREG245](../tools/cycle245/PREREG245.md) (local commit 1c56427, 2026-11-29 10:30 MST, before any null, plant or Part R / K number; one K4 prototype count disclosed in its §0). Base: origin/main **31c673e** (c244 published). Code: [`tools/cycle245/`](../tools/cycle245/) (`tri245.py`, `kc245.c`, `run245.sh`, `analyze245.py`, `proto.py`, `HASHES245.txt`); results: [`data/cycle245/`](../data/cycle245/) (`summary245.txt`, `sat245.json`, `plants245.json`, `nulls245.tsv`, `outK/`, `SHA256SUMS`).
**Verdict: no solution.** Row-order Trifid variants and every keyword-cube pair tested are **EXACT-EXCL**. Two fully arbitrary cubes are excluded at **171 of 194** (period, orientation) cells. The other 23 cells fit the cribs, but so do 10–20 of 24 shuffled nulls at the same cells. There the cribs cannot decide, and these cells stay **NOT TESTABLE** without an English search (queued as I-416).

## Why this and not "keyed trifid"
I-404 asked for keyword-ordered trifid cubes. Case 20 (cycle 21) already solved Trifid with an **arbitrary** cube by SAT at every period 1–97 in both orientations: 0 consistent cells. A keyword cube, a per-axis digit relabeling or a permuted layer order is one arbitrary cube, so standard keyed Trifid was **already EXACT-EXCL** here. kryptosbot's findings page ("Trifid … only partly tested") describes their coverage, not ours. Their fractionation table has "Trifid p16 ELIMINATED, Trifid extended NOISE". Alexis Rondeau's experiment 33 tested 498 keyword cubes at p 2–20, and his experiment 40 solved the cube exactly from the cribs, which agrees with case 20. What case 20 left open was **fractionation followed by another substitution**. Trifid followed (or preceded) by any simple substitution is a Trifid whose recombination cube **B** differs from its fractionation cube **A**. That is the family tested here.

## Model
Cribs EASTNORTHEAST 21–33 and BERLINCLOCK 63–73 (0-indexed). There are 27 symbols (26 letters plus `#`, never carved), and cell t = 9·layer + 3·row + col. The stream encoding is the one from case 20: a block of L = min(p, rest) letters writes all layer digits, then all row digits, then all column digits, and output k is stream[3k..3k+2]. **o0:** carved = Trifid(pt; in A, out B). **o1:** pt = Trifid(carved; in B, out A). The model assumes no carving error and no further layer.

## Part S — two arbitrary cubes (exact SAT)
Here A and B are independent 27×27 one-hot bijections (CaDiCaL 1.5.3 via pysat). The grid is p 1–97 × {o0, o1} = 194 cells per text.
| text | SAT cells o0 | SAT cells o1 | total / 194 |
|---|---|---|---|
| **K4** | 6 (p 5, 7, 10, 16, 23, 29) | 17 (p 6, 7, 13, 17, 18, 19, 30, 67, 70, 71, 75, 76, 85, 88, 89, 92, 93) | **23** |
| 24 nulls (209808), min / median / max | 2 / 10 / 15 | 21 / 40 / 47 | 24 / 52 / 60 |
- **171 K4 cells UNSAT → `EXACT-EXCL`** (two arbitrary cubes, period p, that orientation, official cribs, no error).
- **23 K4 cells SAT → NOT EXCLUDED.** At each of them, 10–20 of the 24 nulls are also SAT, so the cribs give **insufficient discrimination** there. The decrypt depends on B through all 73 free letters, and no English search was registered (**NOT TESTABLE** here, I-416). For each SAT cell I extracted one model (A, B) and decrypted K4. Every model shows both cribs in place inside gibberish (e.g. o0 p5 `YUTINCXRUQXMOCZK#KLQJ EASTNORTHEAST PJBEUDNAAD…`). This is the underdetermination in plain sight; the full list is in `summary245.txt`.
- The null SAT rate depends on the period band: p 1–10 0.35, 11–30 0.40, 31–60 **0.035**, 61–97 0.29 (both orientations pooled).
- **Descriptive, post hoc direction:** K4 has *fewer* SAT cells than every null (23 vs 24–60; one-sided rank p (≤) 0.04, o1 alone 0.04, o0 0.20). The registered direction (≥) gives rank p 1.00, so this is **not a signal for the family**. Shuffling keeps the letter counts but breaks K4's positional repeats, and the deficit says those repeats clash with two-cube Trifid more often than random positions do. Queued as I-417 to locate which repeats drive it; no claim is made.

## Part R — row-order variants (exact SAT)
Here there is one cube A, and the output triple is read in axis order π ∈ S₃ \ {id}. This is equivalent to B = A∘π, and π = id is case 20. The grid is 5 π × 97 p × 2 o = 970 cells per text.
**K4: 0 / 970 SAT → `EXACT-EXCL`** for every row-order variant at every period and orientation. All 24 nulls are also 0 / 970. Plants: every one is SAT at its true cell (gate R-P 10/10), and 9 of 10 are SAT *only* there (PR03, p 1, has 8 SAT cells). The single-cube constraint is sharp, as in case 20.

## Part K — keyword cube pairs, A ≠ B allowed (exact, `kc245.c`)
Each cube is an alphabet with `#` at the end (E) or the front (F), giving 4 placements per pair. The grid is p 1–97 × o0/o1, with a strict 24/24 crib check (bucketed on the first 3 equalities, still exact).
| scope | A × B | K4 pair-checks (194 cells) | K4 hits |
|---|---|---|---|
| K1 | themed144 × themed144 (incl. A = B, regression of case 20) | 736,775 | **0** |
| K2a | alpha.bin (86,731) × themed144 | 386,584,073 | **0** |
| K2b | themed144 × alpha.bin | 325,682,817 | **0** |
| K3a | alpha.bin × {AZ, KA} | 3,934,468 | **0** |
| K3b | {AZ, KA} × alpha.bin | 5,553,988 | **0** |
**`EXACT-EXCL` within every scope** (≈ 2.5 × 10⁷ ordered pairs × 4 `#` placements × 194 cells; "pair-checks" counts only candidates that survive the bucket). BUG check: no hit at any Part S-UNSAT cell, because there were no hits at all. The 24 nulls also gave 0 hits in every scope. For the nulls and the K plants, `kc245` was run only on that text's Part S-SAT cells. This is exact, since a keyword pair is a special case of two arbitrary cubes, but it is an implementation shortcut that PREREG245 did not spell out, so I declare it here. K4 got all 194 cells.

## Controls
- **Gate S-P 10/10:** the true cell is SAT for every plant (seed 209807). Decrypting each plant with the *model* cubes reproduces the 24 crib letters. The model decrypt matches the planted English at only 28–56 / 97 letters for p ≥ 8 (79 and 87 / 97 at p 1). The plants themselves are SAT at 4–63 cells, which is the same underdetermination K4 shows.
- **Gate R-P 10/10** (2 plants per π).
- **Gate K-P 10/10:** every plant was recovered by `kc245` with its exact (A, B, placements, p, o), 2 per scope, and Part S was SAT at the true cell 10/10.
- **Gate T:** on 2,000 random list configurations (89 positives), the equality check and the full decrypt-and-compare check gave **0 mismatches**.
- **Nulls:** 24 shuffles (209808). Part R 0 everywhere and Part K 0 hits. The Part S distribution is in the table above.
- **Compute:** about 3 min wall for `run245.sh` plus 1 s for the analysis, inside `setsid timeout 480`.
- **Disclosed:** before the registered run, while timing the first (unbucketed) build, `kc245` ran on K4 for K1 and K3a and printed "hits 0". The later bucketed timing runs on K4 printed nothing, because the timer binary was missing. Timings used reversed K4, which is not a registered text.

## Labels
| part | cells | label |
|---|---|---|
| S, two arbitrary cubes | 171 / 194 | `EXACT-EXCL` (model as stated) |
| S, two arbitrary cubes | 23 / 194 | NOT EXCLUDED: crib-consistent, insufficient discrimination (nulls 10–20 / 24 at those cells), NOT TESTABLE without English search |
| R, row orders π ≠ id | 970 / 970 | `EXACT-EXCL` |
| K, keyword cube pairs K1–K3b, `#` E/F | all 194 cells | `EXACT-EXCL` within the lists |
| S count deficit (23 vs 24–60) | descriptive | post hoc direction, not a signal (I-417) |
The successful plants validate the scope only. Not in scope: one-error variants, Trifid behind transpositions (I-024), alpha × alpha keyword pairs, Z3 × Z9 layouts, and periodic (non-simple) substitution after Trifid.

## News check (2026-11-29)
Nothing cracks K4. Paradigm's verifier ($1) and the ten-puzzle CTF are unchanged, and K5 is unreleased. glthr's W-rectangle (rows of 19, updated 15 Nov) and S. Best's Zenodo "Raytracing Revision" v2 (24 Nov, already I-414) are still the live geometric claims. Trifid pointers: kryptosbot's findings and FAQ (Trifid / Bifid 6×6 "not conclusive"); nitsuah/kryptos's capability table (6 keyword candidates × 13 periods, null); Alexis Rondeau's K4 experiments 33 and 40 (keyword cubes exact, free cube solved from the cribs). On AI cipher work: CEUR Vol-4323 paper 39 (local LLM agents, deterministic validation), DescryptTool (Cryptologia), Vigenère-Squad (Zenodo 23807557, French, multi-agent classical-cipher breaking), arXiv 2611.27729. Nothing was submitted anywhere.
