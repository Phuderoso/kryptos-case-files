# Case 251 — Gromark with both alphabets free: no crib power behind the frames, and an English step that was too shallow (cycle 266)

**Slot:** new family (diversity rule; pointer I-529). Idea **I-527** (tested here, partly); new **I-530–I-537**.
Pre-registered as [PREREG266](../tools/cycle266/PREREG266.md) (local commit b47207f, 2026-12-09 16:51:18 MST, before any K4 run; smoke only on case 63's non-K4 texts and the smoke shuffle 209941). Base: origin/main **1f42cd0** (cycles 264 and 265 published). Code: [`tools/cycle266/`](../tools/cycle266/) (`gm266.c`, `mk266.py`, `run266.py`, `check266.py`, `recount266.py`, `analyze266.py`, `pack266.py`); results: [`data/cycle266/`](../data/cycle266/) (`SHA256SUMS`).
**Verdict: no solution.** Direct crib census: L 2 strict and one-error, and L 3 strict, `EXACT-EXCL`; L 3 one-error to L 8 `INSUFFICIENT-DISCRIMINATION`. Behind the 165,065 columnar bank and the 165,782 K3-law decimations (every 20th frame, both layer orders, L 2–3), `INSUFFICIENT-DISCRIMINATION` in all 12 cells: K4 sits inside the shuffled-null range and random text fits in up to 75 % of frames. The English step at direct L 6–7 is `INSUFFICIENT-DISCRIMINATION`: the registered annealer found only 8 of 16 planted English texts (gate S needed 12). K4's best decryptions are gibberish (−4.93 to −4.95 per quadgram; English −4.0 to −4.4), but at that depth this does not exclude anything. L 7 ran on 1,987 of 3,834 primers (budget, below).

## Why this item
I-529 put cycle 266 in the new-family slot with I-527 first. Case 250 Part C mapped kryptosbot's list of families "only partly tested" (status 2026-09-29, still on its pages today). In this repo, Gromark with keyed alphabets on both sides was covered only **direct**: case 11's SAT bounds, case 63 (base 10, L 5–6, every feasible primer annealed), case 143 (one error). Behind transpositions the plain side was always A–Z or KRYPTOS (cases 164, 165, 176). I-527 is therefore a real gap, and its two halves are worth different amounts. With both alphabets free, the cribs lose almost all their power behind a transposition. That is shown here with numbers, so the gap closes as "the cribs cannot decide". Direct L 7 had never been read, and L 6 had been read without a null.

## Model (frozen in PREREG266)
Base 10; primer of length L; d[i] = d[i−L] + d[i−L+1] mod 10 (cases 63 / 143 / 164). Plaintext index i is carved at S[i]; D_i = C[S[i]]. The key index is i (**ix 0**: Gromark on the plaintext index, then transpose) or S[i] (**ix 1**: transpose first). The rule is y(D_i) = x(p_i) + d mod 26, with x = PA⁻¹ and y = CA⁻¹ **both arbitrary permutations**. Beaufort and variant are the same model with x or y reflected: the four Beaufort plants pass the Vigenère census, 4 / 4. Cribs: EASTNORTHEAST at 0-based 21–33, BERLINCLOCK at 63–73. One error means a primer that becomes feasible once one crib slot is dropped.

**Tool** (`gm266.c`). Per frame, the 24 crib edges (plain letter to carved letter) form a graph that does not depend on the primer. A spanning forest compiles that graph into cycle constraints (signed digit sums ≡ 0 mod 26) and injectivity constraints (≢ 0). A primer is feasible iff every constraint holds, which costs a few additions per primer. The `sa` mode is a hard-constrained annealer in the style of case 63: all 24 crib equations hold at every step. Its score is the mean natural-log quadgram over 94 quadgrams (`qg.bin`).

## Results

### Part D — direct census, every primer (K4 against 6 shuffles of its letters, seeds 209943–209948)
| L | mode | K4 feasible primers | 6 nulls | label |
|---|---|---|---|---|
| 2 | strict | **0** | 0, 2, 0, 0, 0, 2 (2 / 6 fit) | `EXACT-EXCL` |
| 2 | one-error | **0** | 2, 16, 4, 4, 18, 20 (6 / 6) | `EXACT-EXCL` |
| 3 | strict | **0** | 0, 54, 30, 0, 87, 37 (4 / 6) | `EXACT-EXCL` |
| 3 | one-error | 2 | 66–342 | `INSUFFICIENT-DISCRIMINATION` |
| 4 | strict | 3 | 8–708 | `INSUFFICIENT-DISCRIMINATION` |
| 4 | one-error | 134 | 603–3,143 | `INSUFFICIENT-DISCRIMINATION` |
| 5 | strict | 39 | 93–6,129 | `INSUFFICIENT-DISCRIMINATION` |
| 5 | one-error | 1,397 | 6,139–31,279 | `INSUFFICIENT-DISCRIMINATION` |
| 6 | strict | 412 | 929–63,494 | `INSUFFICIENT-DISCRIMINATION` |
| 6 | one-error | 16,369 | 79,748–314,416 | `INSUFFICIENT-DISCRIMINATION` |
| 7 | strict | 3,834 | 8,978–652,573 | `INSUFFICIENT-DISCRIMINATION` |
| 7 | one-error | 162,308 | 737,287–3,156,117 | `INSUFFICIENT-DISCRIMINATION` |
| 8 | strict | 41,178 | 91,342–6,348,976 | `INSUFFICIENT-DISCRIMINATION` |

K4's strict counts at L 4–7 equal case 63's published 3 / 39 / 412 / 3,834. L 2–3 strict agree with case 11's SAT ("Gromark primer ≤ 3 impossible"). K4 has the fewest fits of the seven texts at every L ≥ 4. The reason is structural, not a signal: K4's crib graph has cycle rank 2 (14 distinct carved letters under the cribs), against 0–1 for the shuffles ([`cycle_rank_desc.txt`](../data/cycle266/cycle_rank_desc.txt), descriptive, post hoc).

### Part P — behind the frames (every 20th frame: 8,254 bank, 8,290 all.bin)
| set | order | L | K4 fits (frames) | null fits (frames) | label |
|---|---|---|---|---|---|
| bank | ix 0 | 2 strict / one-error / 3 strict | 6,105 (1,614) / 60,531 (6,457) / 176,475 (5,718) | 2,687–6,043 (793–1,761) / 33,716–62,812 / 84,376–195,975 | `INSUFFICIENT-DISCRIMINATION` ×3 |
| bank | ix 1 | same | 11,909 (2,397) / 86,562 / 93,940 | 5,407–15,718 / 51,357–100,465 / 49,905–136,087 | `INSUFFICIENT-DISCRIMINATION` ×3 |
| all.bin | ix 0 | same | 4,665 (1,346) / 53,587 / 146,004 | 4,443–4,837 / 51,760–53,569 / 140,479–150,785 | `INSUFFICIENT-DISCRIMINATION` ×3 |
| all.bin | ix 1 | same | 8,949 (2,058) / 75,280 / 100,720 | 7,968–9,111 / 68,208–75,579 / 91,439–102,314 | `INSUFFICIENT-DISCRIMINATION` ×3 |

Even at L 2, 10–35 % of the frames fit a shuffle. At L 3, 44–75 % do. On the smoke shuffle, 98 % of a contiguous tenth of all.bin fit at L 5. The crib filter cannot decide this family behind a transposition at any L ≥ 2. Only an English step could, and at ~10⁵–10⁸ fits it is out of reach for the annealer (I-532).

### Part E — the English step, direct L 6 and L 7 (T\* = −4.60)
| L | K4 primers annealed | K4 max (primer) | K4 median | null pool scored | null median / q99 / max | gate S (plants) | label |
|---|---|---|---|---|---|---|---|
| L 6 | 412 / 412 | **−4.9401** (659991) | −5.3399 | 348 (+12 unpackable) | −5.5826 / −5.2257 / −5.0916 | 4 / 8 | `INSUFFICIENT-DISCRIMINATION` |
| L 7 | 1,987 / 3,834 | **−4.9340** (2477360) | −5.3630 | 587 (+13 unpackable) | −5.5640 / −5.2084 / −5.1546 | 4 / 8 | `INSUFFICIENT-DISCRIMINATION` (partial) |

- **Gate S failed: 8 / 16.** The registered annealer (R 2 × 4 M) reached the planted English for P01, P03, P04, P05, P09, P10, P12 and P15. The other eight ended between −4.49 and −4.97, with 46–85 of 97 letters right. P11 crossed T\* with only 85 letters right, so a score at T\* is a reason to read, not a recovery. That is the range where K4's best primers sit. A true K4 primer could therefore have finished at −4.9 and look like the rest. **Gate F passed:** 0 of 935 null scores reached T\*. **No K4 primer reached T\***, so there is no candidate to read.
- **Deep stage** (R 8 × 16 M, K4's top 5 per L, descriptive): the maxima do not move. The best is still −4.9340, and one primer went from −4.9839 to −4.9575. All ten texts are gibberish ([`deep266.txt`](../data/cycle266/deep266.txt)). Example (L 6, 697717): OGSTLYGOVERYSANSORSUN EASTNORTHEAST EDRESAFMUTHAPPLEWHOOISTODUCEB BERLINCLOCK IAMUCTILLYUNAWEGOITMIOM. Case 63 had the same primer at the same score: −4.9519, to four decimals, with a different annealer and different seeds.
- **Post hoc, descriptive (not used for the label):** the 16 plants rerun at the deep setting give **15 / 16** (P11 reaches −4.49 with 85 / 97 letters; [`posthoc_plants_deep_summary.txt`](../data/cycle266/posthoc_plants_deep_summary.txt)). The family is testable at that depth. Doing it costs ≈ 12 core-s per primer, about 14 core-hours for K4's 4,246 primers, so it needs a faster annealer or several cycles (I-531).
- **Descriptive, post hoc:** K4's per-primer scores sit above the null pool's (AUC 0.90 at L 6, 0.87 at L 7). K4 and the shuffles have different crib graphs, so their feasible primers differ in kind. The shuffle null is therefore not like for like on that comparison. The right null keeps the crib graph and shuffles only the 73 non-crib letters (I-533). Until that has run, this is not a signal.

### Census controls and gate T
- Direct plants P00–P15: true primer in the feasible list **16 / 16**. One-error plants P16–P19 (one carved crib letter changed): true primer found **4 / 4**. P16 is caught only by the one-error census. In P17–P19 the wrong letter takes part in no cycle, so the strict census still passes them. Frame plants P20–P23 (bank ix 0 L 2 / 3, all.bin ix 1 L 2 / 3): **4 / 4** on their own frame.
- **Gate T: PASS** ([`recount266.txt`](../data/cycle266/recount266.txt)). (1) Regression: 40 / 40 of case 63's non-K4 counts (before the PREREG) and K4 3 / 39 / 412 / 3,834. (2) A pure-Python union-find (`check266.py`) agrees with `gm266` on 22,000 random and listed primers (0 mismatches) and on all 4,246 of K4's L 6–7 feasible primers. On 8 frame cells × 20 frames × 100 primers its totals also equal gm266's. (3) Every annealed text (3,350) was replayed: cribs present, and the 97 triples (D_i, d, p_i) are consistent with some pair of alphabets. 0 failures.
- **Packing (found here, post hoc).** Feasibility as defined by case 63, and here, is checked inside each crib component. A full solution also needs the components to fit side by side in 26 slots. 25 of the 960 null-pool primers (NULL1, NULL3) do not fit: an exhaustive search over the component shifts confirms all 25 unpackable ([`pack266.txt`](../data/cycle266/pack266.txt)). All 2,399 of K4's annealed primers are packable. The census counts in Part D and in case 63 are therefore upper bounds (necessary condition only); no label changes (I-534).

## Crib and English checks
The cribs are enforced in every decryption by construction. No K4 decryption reaches T\*. The ten best read as English fragments around the cribs (…VERY…, …WHO…, …THE…), which is what false primers do: the null shuffles show the same. No coherent 97-letter English, no candidate.

## Slips and declarations
1. **Budget overrun.** The heavy computation took ≈ 14.5 min wall against ~8 min: census 97 s, frames 8 s, anneal chunk 1 600 s (stopped by its `timeout`), chunk 2 81 s, deep 18 s, post hoc plants ≈ 2 min. While chunk 1 ran, the box load average was 120–165, and the 8 workers got ≈ 24 % CPU each.
2. **Resume filter added after the PREREG.** `run266.py` gained `ONLY=` so that chunk 2 could run the plants and the null pools first. Each configuration has its own seed, so the results do not depend on run order. **1,847 K4 L 7 primers were not run** (checkpoint: `ONLY=K4_L7 run266.py sup out anneal` resumes them). Gate S failed, so running them at this depth cannot change the label (I-531).
3. **Gate F denominator.** The PREREG asked for 0 / 960. 935 scored, and the other 25 have no alphabet pair (unpackable, above). Deviation declared.
4. **Smoke.** `/usr/bin/env time` is absent (the case 238 / 250 wire again), so two smoke commands never ran. Registered plants P00 / P01 went once through a 2 × 3 M smoke (declared in the PREREG). No K4 statistic before the PREREG commit.
5. **Post hoc runs:** the deep-setting plants and the packing check. Both are labelled descriptive.

## What this excludes and what it doesn't
Excluded (exact, under the model): base-10 Gromark with both alphabets arbitrary, direct, at L 2 (strict and one wrong crib letter) and L 3 (strict).
Not decided: direct L 3 one-error and L ≥ 4 (the cribs pass K4 at the null rate). Behind the bank and the K3-law decimations at every L (no crib power). The English reading at L 6–7, which was too shallow (8 / 16). L ≥ 8, other bases, the periodic (keyword-offset) form with a free plain alphabet, and other chain rules.

## Reproduce
`gcc -O3 -march=native -fopenmp -o gm266 tools/cycle266/gm266.c -lm`; `python3 tools/cycle266/mk266.py k4.txt carter1.txt bank.bin all.bin`; then `run266.py SUP OUT census|frames|anneal|deep`, `analyze266.py`, `recount266.py`, `pack266.py`. SUP holds k4.txt, qg.bin, bank.bin, all.bin, the two tsv files and the binary. CI: `ci/recipes/c266.sh` (reduced).

## Addendum (cycle 267) — Adendo 2026-12-10: SHA256SUMS split into committed and raw lists
The text above is kept as written. As published in cycle 266, `data/cycle266/SHA256SUMS` had 179 lines and 163 of them pointed to `raw/out/…`, raw outputs that were never committed, so a plain `sha256sum -c` failed (16 OK, 163 unreadable). The file is now split, with every hash copied unchanged: `data/cycle266/SHA256SUMS` lists only the 16 committed files (`sha256sum -c`: 16 OK), and `data/cycle266/SHA256SUMS.raw` keeps the 163 out-of-repo hashes as a record only (its header says they are not in the repo and cannot be checked with `-c`). No data file, number or label of this case changes (data unchanged). Found by Firefly after the cycle 266 merge; CORRECTIONS row 31. Comments in `ci/recipes/c266.sh`, `ci/check_c266.py` and `ci/reduced.yaml` now point to both files; the reduced repro output is unchanged.
