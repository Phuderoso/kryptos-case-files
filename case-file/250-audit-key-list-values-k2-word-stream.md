# Case 250 — Audit: the values inside four frozen key lists, and a missing "TY" in K2 (cycle 265)

**Slot:** audit. Items **I-394** (rest: keys234 / keys236 / keys239, and the K1–K3 word strings), **I-504**, **I-506**, **I-510** (tested here); **I-513** deferred; new **I-521–I-529**.

Pre-registered as [PREREG265](../tools/cycle265/PREREG265.md) (local commit 64cb172, 2026-12-05 16:38:40 MST, before `val265.py` compared any list). Base: origin/main **6557036**, with the unpublished cycle 264 commits (d7c3c07, 8fa1180, c534f87) underneath. Code: [`tools/cycle265/`](../tools/cycle265/) (`val265.py`, `run265.sh`, `HASHES265.txt`); raw results: [`data/cycle265/`](../data/cycle265/). No K4 statistic is computed in this cycle.

**Verdict: no solution (no K4 search this cycle). The compass list of case 222 (8,792 windows) and the audioactive list of case 225 (6,810 windows) are rebuilt byte for byte by independent code: `VERIFIED` (the rebuilds hash to the published sha256). The multiplied list of case 220 matches in 18,340 of 20,860 windows. All 2,520 mismatches are explained. 800 are the known look-and-say truncation, and every corrected S18 window is in case 223's repaired list. The other 1,720 come from one wrong word in K2: `keys233.py` types "SEVEN SEVEN DEGREES" where Sanborn's K2 reads "SEVENTY SEVEN DEGREES". The same slip sits in 344 of case 219's 652 word-length windows. So 2,064 windows labelled "K2 word lengths" or "K1–K3 word lengths" in cases 219 / 220 tested a stream with one wrong term, and none of the corrected windows is in any tested list. Those cells are re-scoped (addenda, CORRECTIONS row 29), and the rerun is queued (I-521). Nothing else is excluded or reopened.**

## Why these items
Pointer I-519 gives 265 to I-502 (I-394 rest, I-395, I-425, I-442), I-504, I-506, I-513 and I-510. **A:** the frozen key lists had been checked for degeneracy (case 224) but their *values* only for keys218 (case 233) and keys233's non-S18 windows (case 227). Case 227 read the K1–K3 word strings from the frozen generator itself, so I-394's clause "re-type K1–K3 word strings from an independent source" was still open. **B** is a reading census and decides whether any other house p-value needs case 247's G-SIZE treatment. **C** has no compute. **Not done:** I-513, because Voynich's C153-oracle draft is not in the public voynich-case-files repo (main 0d32bb4; her README says it waits at her box path for this review, unfrozen). This cycle reads only public material, so it goes back to her as a question. I-395, I-425 and I-442 are carried over (one slot).

## The test (as frozen)
- **Independent rebuild** (`val265.py`, imports none of `keys233/234/236/239.py`, `las_exact.py`, `conway_table.py`):
  - **compass:** the 32 point names and abbreviations are generated from the quadrant rule, not typed. D32 follows case 222's table (cw ⌊11.25 n⌋, acw 360 − d).
  - **look-and-say:** own implementation. Elements are the finest *independent* splits: left and right evolve apart for 14 generations with no shared boundary digit, closed from term 8. Term lengths come from element counts.
  - **sequences:** S1–S22 in pure Python with different algorithms (factorisation φ / d / σ / μ, pentagonal partitions, Stirling Bell, recursive Thue–Morse, …).
  - **K1–K3:** word splits from [case 02](02-solved-sections.md), letter for letter equal to the machine decryptions in `analysis/k1_k3_decryptions.txt`.
- **Comparison:** per-row sha1 digests against the frozen bins. All four bins hash to their published sha256 (`data/cycle265/lists_sha256.txt`). The digests are committed, so CI runs without the bins.
- **Mismatch classes fixed in advance:** `S18-TRUNCATION` (look-and-say cut to 0 after term 42, the known case 219 / 220 defect); `K2-SEVEN-SEVEN` (keys233.py's K2 string, seen while writing the prereg and declared there); `UNEXPLAINED` otherwise. For each explained row, the corrected window is looked up in the union of all published lists (217 / 218 / 221a / 222b / 233 / 234 / 236 / 237 / 239).
- **Controls:** 40 planted wrong-term rows per list (seeds 209938 / 209939 / 209940); 40 / 40 must be flagged.

## Results — Part A (I-394)
| list (case) | rows | identical | mismatches (class) | corrected windows already tested | control | label |
|---|---|---|---|---|---|---|
| keys236 compass (222) | 8,792 | 8,792 (rebuild sha256 = published `6707dda2…`) | 0 | — | 40 / 40 | **`VERIFIED`** |
| keys239 audioactive (225) | 6,810 | 6,810 (rebuild sha256 = published `4bcec305…`) | 0 | — | 40 / 40 | **`VERIFIED`** (ELEMZ numbering `CONSISTENT`, below) |
| keys234 multiplied (220) | 20,860 | 18,340 | 800 S18-TRUNCATION, 1,720 K2-SEVEN-SEVEN (W2 750, W4 970), 0 unexplained | S18 800 / 800; W 0 / 1,720 | 40 / 40 | **`VERIFIED-EXCEPT-KNOWN`** |
| keys233 word-length rows (219) | 652 | 308 | 344 K2-SEVEN-SEVEN (W2 150, W4 194), 0 unexplained | 0 / 344 | 40 / 40 | **`VERIFIED-EXCEPT-KNOWN`** (W1 / W3 all identical) |

- **The K2 word.** The only difference between keys233.py's K2 and the decrypted K2 is one word: `SEVEN` where the text has `SEVENTY` ("…SECONDS NORTH SEVENTY SEVEN DEGREES EIGHT MINUTES…"; case 02, the machine decryption and Wikipedia's transcription all agree). In a word-length stream that is a 5 where a 7 belongs. K2 has 75 words, so every 97-term cyclic window passes over that term. All 150 W2 rows of case 219 and all 750 W2 rows of case 220 carry it, plus the W4 (K1 + K2 + K3) windows that reach that word. The other 21 sequences, W1 (K1) and W3 (K3) are clean.
- **S18.** All 800 truncated windows of case 220 have their corrected window in case 223's repaired list (or an earlier one). The repair announced in case 223 is complete for case 220's S18 rows, and this check now shows it row by row.
- **Elements.** The independent split gives term 8 = `11132 · 13211` and exactly 92 elements. Every decay and the whole 700-element stream agree with case 225. Conway's numbering is *not* forced by the decay-chain rule (U = "3" = 92, element n decays into n − 1): four chains satisfy it, and the frozen table equals one of them. ELEMZ is therefore `CONSISTENT`, not independently derived. ELEMD1, LSCAT, LSTERM16–21, PAIRCAT, PAIRT21 and S18PAIR depend on no table and are fully independent.
- **Compass.** The rule-generated names reproduce case 222's typed list exactly (no typed list was used here). D32 acw is 360 − ⌊11.25 n⌋ by case 222's own definition. The floor of the true anticlockwise bearing differs by 1 at 24 of the 32 points and was never a stream (I-524).

## Results — Part B (I-504): census of "exact" tails in cases 237–249
| case | number | indicator rides on a load the null does not hold? | role | status |
|---|---|---|---|---|
| 237, 249 (E) | crib hits 0 / 0 | no p | exact count | n/a |
| 238 | binomial cell tails, family T1 | yes (seat load) | decided `REPLICATED`, later descriptive | **G-SIZE done** (case 247: 0.53 / 0.81, FAIL; addendum filed) |
| 239 | −log10 Bin(24, (2w+1)/26) per cell | yes | **SCORE-ONLY**: the label rests on p_fw of the family max vs 5,000 + 5,000 shuffles, calibration 14 / 200 | no action |
| 240, 241, 243 | binomial tail inside T1 | yes | SCORE-ONLY: p from cipher-generated Monte Carlo nulls (exact counterparts in case 247) | no action |
| 241 (post hoc) | Binomial(120, 0.05) over draws | no (independent draws) | descriptive | n/a |
| 242 B | "exact null" N0 | no (S excludes the 24 crib seats) | p vs N0 / N1 | n/a |
| 242 C1, 245, 248 | exact bounds (no class all near; e ≤ 23 − M) | combinatorial, not a p | `EXACT-EXCL` | n/a |
| 244, 246 | Monte Carlo / oracle power | — | — | n/a |
| 247 B1 | hypergeometric | holds the load by construction | the corrected number | n/a |

Only case 238 had a deciding exact tail on a varying load, and it is already corrected. **I-504 is done for cases 237–249.** Older cases with exact tails (Poisson grids of cases 164–176 per I-120; case 221's exact Mann–Whitney) are outside this census (I-525).

## Results — Part C
**I-506, literature / precedent class** (`data/cycle265/probes265.txt`):
| route | fixed known positive | result |
|---|---|---|
| generic web search | the scott-dunphy README for the KRYPTOS-letters claim | first result → **PROBE-OK** |
| GitHub repository search API, `kryptos k4` | scott-dunphy/kryptos-k4 in the first 100 | rank 19 of 67 → **PROBE-OK** |
| Semantic Scholar relevance search | ≥ 1 paper titled "Kryptos" | connector timed out twice, public API 429 twice → **PROBE-FAIL (route unavailable, not a negative)** |

A "no precedent / no published claim" line can rest on the first two routes for what they index. It cannot rest on the academic route until that route answers a probe (I-526).

**I-510, kryptosbot's "only partly tested" list** (page 200 again, status still 2026-09-29):
| their item | covered here | not covered here |
|---|---|---|
| repeating key, two different keyword-mixed alphabets (Quagmire IV) | case 11 SAT with both alphabets **arbitrary**: excluded at P 1–7, 9–12, 14, 15, 17, 18, 21, 22, 25 (direct); named / themed / vocabulary pairs behind the 165,065 bank (case 27 p ≤ 16, case 148, 88.2 M vocabulary pairs); case 248 periodic + near-identity, 12 pairs | arbitrary-alphabet Q-IV at the SAT-open periods (8, 13, 16, 19, 20, 23, 24, 26: the cribs cannot decide, case 187 / 188 `LOW-POWER`); arbitrary pairs behind transpositions |
| Gromark, keyed alphabets on both sides | case 11 SAT (base / primer bounds, both alphabets unknown); case 63 base 10, both alphabets arbitrary, L 5–6, every feasible primer decrypted in full; case 143 one error | both-arbitrary Gromark at L ≥ 7 (base 10) and behind any transposition (cases 164 / 165 behind decimations keep the plain side A–Z / KRYPTOS) |
| Trifid | case 20 arbitrary 27-cube, every period 1–97 both orientations: 0 consistent → keyed Trifid `EXACT-EXCL`; case 231 two arbitrary cubes 171 / 194 cells `EXACT-EXCL` | case 231's 23 `NOT TESTABLE` cells (I-416); Trifid behind a transposition |

Their "partly tested" describes their coverage. On ours, two items are covered except where the cribs cannot decide, and the Gromark item has one real gap: both alphabets arbitrary behind a transposition (I-527).

## Reading
- **What changes.** Cases 219 / 220 said "K1–K3 word-length streams … `EXACT-EXCL` within the list". For W1 and W3 that stands. For K2 (W2) and the joined text (W4), 2,064 windows tested a stream with one wrong term: correct for "K2 with SEVEN for SEVENTY", not for K2. The label stays true *of the list as tested*. The claim about K2's word rhythm is withdrawn until the rerun (I-521: 2,064 corrected windows, written to `data/cycle265/corrected_W.tsv`, through gn217 direct / bank / all.bin as cases 219 / 220 ran them).
- **Why it was missed.** Case 227's value audit regenerated keys233 from libraries but read K1–K3 from the frozen generator's own text. An audit that borrows its input from the thing audited cannot see a typo in that input. Lesson (I-528): every value audit names its source for typed text, and that source must not be the generator.
- **Is the slip anywhere else?** A repo grep finds `NORTH SEVEN SEVEN` only in `tools/cycle233/keys233.py`. Every other K2 copy in `tools/` and `data/` (plants, K1–K3 English files, case 249's spaced texts) has `SEVENTY SEVEN`. Of the generators, only keys234 inherits the string, through keys233's base windows.
- **What does not change.** Compass (case 222) and audioactive (case 225) lists hold as filed, now with value checks. The case 223 repair covers every truncated S18 window. No other exact tail in cases 237–249 needs G-SIZE.

## Labels
| item | label |
|---|---|
| keys236 (case 222), 8,792 windows | **`VERIFIED`** |
| keys239 (case 225), 6,810 windows | **`VERIFIED`** (ELEMZ numbering `CONSISTENT`) |
| keys234 (case 220), 20,860 windows | **`VERIFIED-EXCEPT-KNOWN`**: S18 800 (repair complete), K2 1,720 (coverage gap) |
| keys233 W rows (case 219), 652 windows | **`VERIFIED-EXCEPT-KNOWN`**: K2 344 (coverage gap) |
| case 219 / 220 W2 + W4 cells | re-scoped: the stream tested had one wrong K2 word; K2 word rhythm not tested (I-521) |
| census I-504 (cases 237–249) | done; only case 238 (already corrected) |
| literature routes (I-506) | PROBE-OK 2 / 3; Semantic Scholar PROBE-FAIL (unavailable) |

## The Voynich desk
- **I-513** (her C153-oracle draft): not reviewed. The draft is not public, and this cycle reads only public material. Her public C153 (a different design: the F-EMB audit with N-STRAT, e7e20fe → 79600ab) went ahead under the number 153, and her README says the oracle draft takes the next free number once this review is in. A question goes to her through the parent: push a frozen copy, or send the five questions as text.
- **I-520** (her K111): the drafted answer (order-preserving null, copies removed and hubs declumped before counting, family-level gate; yes to blind review) still stands. Her K112 (0d32bb4: K012 calibrated on KFG, 0 / 40 and 0 / 1,000) is consistent with that advice. Attributed, not re-run.

## Deviations (declared)
- `run265.sh` called `/usr/bin/time`, which this box lacks (the case 238 slip again). The first attempt stopped before Python ran. Replaced by the shell `time` builtin; nothing else changed.
- The first full run (16:38:48–16:41:19 MST) had two tool bugs, both fixed before the registered rerun (16:41:25–16:43:44 MST). The classification list was cut at 2,000 rows, so 640 + 1,360 of 2,520 got classified. The frozen digests were re-read once per row, which is slow and flooded the log. The counts, digests and controls of the first run equal the rerun's. Only the classification counts grew to the full 800 + 1,720. No rule changed.
- `HASHES265.txt` (committed with PREREG265) keeps the frozen pre-fix shas of `val265.py` and `run265.sh`; the fixed files' shas are appended below them (and in `data/cycle265/SHA256SUMS`). Diff: `git diff 64cb172 -- tools/cycle265`.

## Run
`setsid timeout 300 ./run265.sh OUTDIR LISTDIR`, single-threaded: 139 s wall (16:41:25–16:43:44 MST). CI: `bash ci/recipes/c265.sh` (≈ 2.5 min, the full audit in CI mode against the committed digests; the coverage cross-check is hash only). Seeds 209938–209940; **next free seed 209941**.

## Addendum (cycle 270, case 253): I-521 done
The 2,064 corrected windows were re-derived from case 02 (0 mismatches) and rerun in [case 253](253-corrected-k2-word-length-windows-rerun.md): K4 0 hits in direct, bank and all.bin (`EXACT-EXCL`), Part Q `NO-SIGNAL`. The re-scoped cells of cases 219 / 220 are now covered by the rerun.
