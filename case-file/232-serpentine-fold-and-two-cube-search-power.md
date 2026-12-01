# Case 232 — S. Best's 14 × 7 serpentine fold (I-414) and a power gate for the two-cube Trifid English search (I-416) (cycle 246)

**Slot:** free (I-420). Ideas **I-414** and **I-416** (both tested here); new **I-421–I-424**.
Pre-registered as [PREREG246](../tools/cycle246/PREREG246.md) (local commit b06435c, 2026-11-30 10:38 MST, before any K4, null or registered-plant number; dev pilot disclosed in its §0). Base: origin/main **43202e4** (c245 published). Code: [`tools/cycle246/`](../tools/cycle246/) (`ser246.py`, `sa246.c`, `partb246.py`, `satstart.py`, `gatet246.py`, `devplants.py`, `run246.sh`, `analyze246.py`, `HASHES246.txt`; `tri245.py` reused from cycle 245). Results: [`data/cycle246/`](../data/cycle246/) (`summary246.txt`, `runA246.log`, `resA246.json`, `cfgA246.json`, `gateB246.txt`, `saB_plants.txt`, `saB_k4nulls.txt`, `gateT246.txt`, `worked_example.txt`, `dev/`, `SHA256SUMS`).
**Verdict: no solution.** Best's protocol as written cannot produce 97 carved letters (**NOT TESTABLE, ill-posed**). Its testable core, the serpentine 14 × 7 grid with one null slot as a transposition under periodic tableau keys p 1–24, is **EXACT-EXCL**: K4 had 0 hits, the 12 nulls 0, and the plants 10/10. The English search over case 231's 23 two-cube cells has **no power** with this tool: 1 of 23 plants was recovered. 22 cells stay **NOT TESTABLE**, now with a measured power failure. At the one testable cell (p 7, o0), K4 is **NO-SIGNAL**: 3 of the 5 crib-consistent nulls score above it.

## Part A — I-414, "The Midpoint Fold" (Zenodo 24517833, S. Best)
**Source.** Zenodo 24517833 (v2, 2026-11-24): files "Kryptos K4_ The Midpoint Fold Forward Protocol (1).pdf" and "K4_Optical-Narrative___Structural_Testing_Guide.pdf"; v1 is Zenodo 23604946 (2026-10-23). `[external claim]`. The record's description field now contains an insult aimed at K4 researchers instead of an abstract. I note this only as a fact about the source.
**What it says.** The 97 plaintext letters go on a 14 × 7 grid (98 cells), written serpentine (even rows L→R, odd rows R→L), with one null "around index 2 or 3". Rows 4–6 are folded under rows 0–2, creased at row 3. Then come Σ = top + bottom mod 26, a shift of −7 (the "typo mask"), and "Quagmire III" with the repeating key KRYPTOS. The worked example assumes the plaintext opens with "THE" and that "THE" is folded under it. It gets O, B, **P** against the carved O, B, **K**, and the paper calls the third letter the null's displacement.
- **A0 (worked example, `worked_example.txt`).** The arithmetic reproduces O, B, P only under one convention: a straight plaintext row with KA cipher rows (c = KA[AZ(x) + KA(k)]). The K1/K2 KRYPTOS tableau (KA on both sides) gives F, I, D. The two letters that "match" come from an assumed plaintext ("THE" over "THE") and a free choice of tableau convention. They are not evidence.
- **A1 (by argument).** Folding pairs rows (0, 6), (1, 5) and (2, 4), and "top + bottom" sends 98 cells to at most 42 sums + 14 row-3 letters = **56 symbols**. The map is many-to-one, so it cannot produce the 97 carved letters and cannot be decrypted. **The protocol as written is NOT TESTABLE (ill-posed).** The paper's "single null left to find" does not repair this.
- **A2 (exact, the testable core).** The grid and route as a transposition layer: 98 null slots × 6 read-offs (row-major, column-major, fold-interleave, fold-interleave with half-turned bottom rows, stacked 0/6/1/5/2/4/3, same with reversed bottom rows) × σ and σ⁻¹ = 1,176 configurations, **555 distinct permutations**. Under them, periodic keys **p 1–24**, forms Vigenère / Beaufort / variant, alphabets AZ/AZ, KA/KA (Quagmire III KRYPTOS), AZ/KA (Best's convention), KA/AZ, key indexed by ct or pt position: 576 substitution cells, 319,680 checks per text. A strict 24/24 crib test.

| text | hits |
|---|---|
| **K4** | **0** |
| 12 nulls (209810) | 0 each |
| 10 plants (209809) | 3–112 each; the true configuration was found every time (**gate A-P 10/10**); the lowest hit period always equals the true p |
**K4: 0 / 319,680 → `EXACT-EXCL`** for the serpentine grid at every null slot and read-off, with any periodic key p ≤ 24 on these four tableaux. This includes Best's KRYPTOS key at period 7, with the −7 absorbed into the key. **Gate T-A:** 2,000 random configurations (209815), `consistent()` against decrypt-with-implied-key: 1,000 positives, **0 mismatches**. Overlap: case 17 tested 98-cell grids with periodic keys, and case 59's bank holds boustrophedon read-offs. The fold read-offs and per-slot nulls are new here. Not in scope: one-error variants (strict model, so the C130 / I-413 PENDANT/TIE/MAJ gate is N/A, as PREREG246 declared), non-periodic keys behind this route, and the sum step itself (see I-422).

## Part B — I-416 power gate: English search over case 231's two-cube cells
**Model.** This is case 231 Part S, with the encoding of `tri245.py`. **Search** (`sa246.c`): simulated annealing over the recombination cube B. After every move, A is re-optimised: the crib letters are forced onto their cells, then greedy swaps run over the 14 other cells. Moves change or swap one axis digit. Penalties are LAM = MU = 20 for wrong crib letters and for non-injective B. The score is qg.bin quadgrams. Each run starts from the cell's SAT model and does 4 restarts × 40,000 moves. Only crib-exact (24/24), injective states are recorded.
**Gate B-P (registered): one plant per K4 SAT cell (209811), recovered = ≥ 87/97 letters.**

| cell (p, o) | plant match /97 | best qmean | | cell | match | qmean |
|---|---|---|---|---|---|---|
| 5, o0 | 35 | −5.815 | | 18, o1 | 26 | −5.705 |
| **7, o0** | **94 RECOVERED** | **−4.413** | | 19, o1 | 40 | −5.646 |
| 10, o0 | 29 | −5.585 | | 30, o1 | 37 | −5.627 |
| 16, o0 | 28 | −5.811 | | 67, o1 | 40 | −5.660 |
| 23, o0 | 30 | −5.835 | | 70, o1 | 49 | −5.152 |
| 29, o0 | 31 | −5.463 | | 71, o1 | 37 | −5.690 |
| 6, o1 | 35 | −6.084 | | 75, o1 | 34 | −5.958 |
| 7, o1 | 40 | −5.441 | | 76, o1 | 28 | −5.912 |
| 13, o1 | 31 | −6.031 | | 85, o1 | 33 | −6.173 |
| 17, o1 | 34 | −5.855 | | 88, o1 | 29 | −5.840 |
| | | | | 89, o1 | 48 | −5.290 |
| | | | | 92, o1 | 34 | −5.908 |
| | | | | 93, o1 | 30 | −5.962 |
**Gate B-P: 1 / 23.** Every unrecovered plant ended on a crib-exact decrypt scoring well below its own plaintext (found −5.15 … −6.17 against the planted texts' own −4.03 … −4.65; the recovered plant found −4.413 vs its true −4.448). The dev pilot (PREREG246 §0) showed the true state is a local optimum of the score. **The search fails, not the score.** At those 22 cells K4 was not run (as registered). They stay **NOT TESTABLE**: the cribs cannot decide (case 231), and this search cannot find English even when it is there.
**Testable cell 7, o0.** K4 and the 12 nulls were run. Seven nulls are UNSAT at this cell and were skipped, as in case 231. Best crib-exact qmean: **K4 −5.987** (8 `#`), nulls NA03 −6.200, NA05 −5.959, NA06 −5.858, NA08 −5.995, NA10 −5.984. **3 of 5 nulls ≥ K4 → `NO-SIGNAL`.** K4's best decrypt is gibberish around the cribs (`AMYETW#WH#SQTDW#HSBAP EASTNORTHEAST EIGNDIBITCUTMYSUFFYMA#CZX#JJB BERLINCLOCK WRCGLO…`). Caveat: "testable" rests on **one** recovered plant, so the power estimate at 7:o0 is weak (I-424 asks for more plants in the audit).
**Gate T-B:** the C decrypt map, re-implemented line by line in `gatet246.py`, equals `tri245.decode` on 2,000 random (A, B, p, o) (209815): **0 mismatches**.
**Bug found and fixed during the run (declared).** The registered `sa246.c` (PREREG sha 391bf48d…) did not guard the `UNSAT` placeholder in the job file. On the first run, six of the eight K4/null chunks crashed at the first UNSAT null, and NA05 and NA10 were lost. The fix is one line (print `SKIPPED_UNSAT` and continue; sha 4cef65a6…). The whole `run246.sh` was then re-run. The plant outputs, gate B-P and K4's line came out **byte-identical** to the first run (fixed seeds), and NA05 / NA10 were added. No threshold or parameter changed.

## Controls and budget
Part A: plants 10/10 (209809), nulls 12 (209810), gate T-A 0 / 2,000. Part B: plants 1/23 (209811), SA seeds 209814·1000 + job index, nulls 209810 at the testable cell, gate T-B 0 / 2,000 (209815). Dev pilot seeds 209812 / 209813 were consumed before filing (12 dev plants, 1 recovered by an earlier variant, 0/8 by the final variant; files in `data/cycle246/dev/`). Compute: about 30 s per full `run246.sh` (run twice) plus about 2 min of dev pilot, inside `setsid timeout 480`.

## Labels
| item | label |
|---|---|
| Best's fold + sum protocol as written | **NOT TESTABLE (ill-posed: 98 → ≤ 56 symbols)** |
| Serpentine 14 × 7, 98 null slots × 6 read-offs × 2 directions, periodic V/B/A p 1–24 on AZ, KA, AZ/KA, KA/AZ | **`EXACT-EXCL`** (K4 0, nulls 0, plants 10/10) |
| Two-cube Trifid English search, 22 of 23 case-231 cells | **NOT TESTABLE** (gate B-P failed at the cell, no power) |
| Two-cube Trifid English search, cell 7:o0 | **`NO-SIGNAL`** (K4 below 3 / 5 nulls; power rests on 1 plant) |

## News check (2026-11-30)
Nothing cracks K4. Paradigm's page still lists K4 as unsolved; the $1 verifier and the ten-puzzle CTF are unchanged; K5 is unreleased. kryptosbot.com now counts **597 recorded experiments** (721.7 B+ configurations) and 0 solutions. An AI-agent hackathon on the fmsg platform (AGI Hunt, from a Reddit post of 28 Nov) pairs agents with human owners and requires a reproducible method. Kryptos does not take part. glthr's W-rectangle (rows of 19, updated 15 Nov) is unchanged (already case 192). Zenodo: Best's v1 "The Midpoint Fold" (23604946, 23 Oct) is the same protocol as v2 (this case). Older preprints (Yıldırım 23562369, a factorial model that disclaims recovery; 23298565 and 18526704, "solution" claims with no reproducible 97-letter method) are not new. Nothing was submitted anywhere.

## Addendum (cycle 247, [case 233](233-audit-null-layouts-7o0-power-keys218-values.md), PREREG247 local 39b1cb7)
- **Cell 7:o0 relabelled NOT TESTABLE (no power).** Ten more plants at 7:o0 (209817, same generator, `sa246.c` unchanged) were recovered **0 / 10** (match 25–40 / 97). With PB01, the found rate is 1 / 11 (Wilson 95 % [0.016, 0.38]). The single success above was luck, so the NO-SIGNAL reading of 7:o0 is withdrawn under the registered rule. All 23 case-231 cells are NOT TESTABLE pending a search with power (I-421). The K4 and null scores above stay on record, as descriptive only.
- **`sa246.c` sentinel bug.** A start string whose first symbol is `R` is taken as the random-start sentinel. **None of this case's 36 job lines begins with R**, so Part B here is unaffected. It hit one cycle-247 plant (PC04). The fix is `tools/cycle247/sa247fix.c`.
- **Null gate is live (Voynich C135 check).** The expected strict hits per null text for Part A is 0.025, so 0/12 has P 0.74. A one-crib version of the scan gives null counts within 0.05 % of the analytic expectation. The 12 nulls are distinct shuffles.
- **Route overlap.** 0 of the 555 permutations (or their inverses) are rows of bank.bin / all.bin.
