# Case 243 — Rerun: one crib seat at a time, with a negative gate sized for what it tests (cycle 258)

**Slot:** free. Idea **I-470** (tested here); new **I-479–I-483**; carried: I-472, I-475–I-478.
Pre-registered as [PREREG258](../tools/cycle258/PREREG258.md) (local commit 7afcfdf, 2026-12-04 12:31:33 MST, before `au258.py run` ever read K4). Base: local d99ee38 (cycle 257, not yet on origin/main, which is still 32a20a5). Code: [`tools/cycle258/`](../tools/cycle258/) (`au258.py`, `run258.sh`, `smoke258.txt`, `HASHES258.txt`; `au256.py`, `cn255.py` and `fp253.py` imported unchanged); raw results (stamped): [`data/cycle258/`](../data/cycle258/).
**Verdict: no solution (no K4 search this cycle). `SEAT-ROBUST` (frozen): with every gate passing, including the corrected negative gate, no single crib seat moves case 240's pooled p to 0.05 or above (0.0096–0.0368 over the 24 drops). The full 24-seat set replicates case 240 a third time (pooled 0.0245, S1 0.056, `STRATUM-DEPENDENT` again → `REPLICATED`). Read per drop at 5,000 per stratum, 18 of 24 drops keep `STRATUM-DEPENDENT` and 6 give `SURVIVES-CIPHER-NULL`. S1's interval lies wholly below 0.05 only when one of the three far seats 63, 64 or 71 is dropped; in 10 drops it straddles 0.05.**

Case 241's frozen R2 label stays as published; this rerun adds a label beside it and does not overwrite it (addendum in case 241).

## Why this item
Case 241's R2 failed its own negative gate (0.0809 > 0.08) because the bound treated 2,880 correlated (draw, drop) pairs as independent. That was my design error, declared there and queued as I-470, the pointer's default for this free slot (I-474). At 2,000 per stratum the S1 border could not be read per drop either. The other free candidates are older and none of them repairs a published defect. See PREREG258.

## The test (as frozen)
Statistic: case 238's T1 (fp253.py, unchanged). Null: case 240's six primary cipher strata, period 5–10, cribs at the official seats, **5,000 texts per stratum** in two independent blocks of 2,500 (209879), rescored for each family. Families: the full 24-seat set and the 24 drops (23-seat family rebuilt). Case 240's rule per family; `SEAT-ROBUST` iff pooled p < 0.05 in all 24 drops.
- **Gates:** RT 24 plants (209882); G1 (vectorised = brute force, full set + 24 drops); P+ (VIG-AZ period 7, keys in Y…C, 209881: pooled ≤ 0.01 in every drop); **NEG-D** (600 fresh cipher draws, 209880: for each drop the count with pooled p ≤ 0.05 is at most Binomial(600, 0.05) under exchangeability; max over the 24 drops ≤ 49, the 1 − 0.01/24 quantile); **NEG-F** (same draws on the full set ≤ 43, the 99 % quantile).
- **Declared deviation from I-470's wording (in PREREG258, before the run):** "share of draws flagged in ≥ 12 of 24 drops" is not bounded by 0.05 under the null (Markov's inequality gives only 0.10), so it is printed descriptively, not used as a gate.

## Results
Gates: RT **24 / 24**; G1 **PASS** (25 / 25); P+ **PASS** (max pooled 0.000067); **NEG-D PASS** (per-drop counts 24–31 of 600, max 31 ≤ 49; expected 30); **NEG-F PASS** (27 ≤ 43). Wall 96.7 s (12:31:45–12:33:22 MST), 4 worker processes.

| family | T1 | load ±2 | S1 VIG | S2 BEAU | S3 Q3-KA | S4 Q3-KW | S5 Q1-KW | S6 Q2-KW | pooled | label | S1 CP95 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full (24) | 6.2021 | 11 / 24 | 0.0564 | 0.0030 | 0.0282 | 0.0308 | 0.0146 | 0.0148 | **0.0245** | STRATUM-DEPENDENT | 0.050–0.063 above |
| drop 64 (E/Y) | 7.1600 | 11 / 23 | 0.0242 | 0.0006 | 0.0104 | 0.0134 | 0.0046 | 0.0056 | **0.0096** | SURVIVES-CIPHER-NULL | below |
| drop 71 (O/F) | 6.8811 | 11 / 23 | 0.0286 | 0.0004 | 0.0114 | 0.0148 | 0.0046 | 0.0036 | 0.0104 | SURVIVES-CIPHER-NULL | below |
| drop 63 (B/N) | 6.2021 | 11 / 23 | 0.0416 | 0.0018 | 0.0192 | 0.0206 | 0.0112 | 0.0118 | 0.0175 | SURVIVES-CIPHER-NULL | below |
| drop 27 (R/P) | 5.5266 | 10 / 23 | 0.0766 | 0.0066 | 0.0408 | 0.0418 | 0.0282 | 0.0280 | **0.0368** (max) | STRATUM-DEPENDENT | above |

- **All 24 drops** (full table in `data/cycle258/run258.log`): pooled 0.0096–0.0368, never ≥ 0.05 → **`SEAT-ROBUST`**. Labels: 18 `STRATUM-DEPENDENT`, 6 `SURVIVES-CIPHER-NULL` (seats 29, 63, 64, 67, 68, 71). S1 CP95: wholly above 0.05 in 11 drops (the 10 drops of a near-home seat, which leave 10 / 23 near, plus seat 70), straddling in 10, wholly below in 3 (63, 64, 71).
- **Pattern:** dropping one of the 10 near-home seats lowers T1 (5.53 or 5.73) and raises pooled p (0.029–0.037). Dropping one of the 14 far seats keeps the load at 11 of 23; T1 stays 6.20 or rises (6.88 at seat 71, 7.16 at seat 64) and pooled p falls (0.010–0.024). The label flips follow the load arithmetic, not one fragile letter. Seats 63, 64 and 71 have offsets 12, 20 and 17 mod 26.
- **Comparison with case 241 R2 (2,000 per stratum, descriptive there):** the pooled range is the same (0.009–0.038 there, 0.0096–0.0368 here). The per-drop split moves from 12 / 12 to 18 / 6. Half of case 241's flips came from noise at N 2,000; three are real (S1 interval below 0.05), and ten drops sit too close to 0.05 to call even at 5,000.
- **Two seed blocks (Voynich K104 check, descriptive):** no family has its block-0 and block-1 pooled p on different sides of 0.05 → **no `EDGE` flag**. Tie mass of the pooled null at K4's T1 is 0.0002–0.0024 (full set 0.0003): T1 is discrete, but K4 does not sit on a point mass, so ties do not move the readout.
- **Max influence (Voynich C147 form, descriptive):** seat 64 (E/Y); pooled 0.0245 → 0.0096 (factor 0.39); label without it `SURVIVES-CIPHER-NULL`.
- **NEG per draw (descriptive):** 559 of 600 draws are flagged in no drop, 15 in all 24, 27 in ≥ 12 (0.045). Draws really do behave as one test across drops, which is why case 241's pair bound was wrong.

## Reading
- Case 240's pooled result does not hang on any one crib seat: a single misread or mis-seated crib letter cannot move it to 0.05. Its wording at period 5–10 does, though. Whether "Vigenère A–Z explains it" holds depends on S1 sitting around 0.05, so `STRATUM-DEPENDENT` and `SURVIVES-CIPHER-NULL` are one coin edge, as case 241 said. The house should quote the pooled p and the S1 interval together, not the label alone.
- Nothing here bears on decryption. The strata are a model of the null; K4 is not periodic on these tableaux (exact exclusions since cycles 10 / 12). The load (11 of 24 within ±2) stays the whole story (cases 240–242).
- Labels: `SEAT-ROBUST` is outside the shared vocabulary (stated in VERDICTS notes, like case 241's `PERIOD-DEPENDENT`); the full-set replicate is `REPLICATED`. No `EXACT-EXCL`, `NO-SIGNAL` or `LOW-POWER` applies; no tail claim below 1 / 30,001 pooled.

## Voynich (inputs, attributed; verification status)
- **K104 note** (her `kryptos-notes/2026-12-04-K104-note.md`, ~06:00 PT): before buying more Monte Carlo, look at the null's shape near the quantile; print the tie mass at the bar and compare two seed blocks, `EDGE` if they disagree. **Applied here** as a registered descriptive readout: no point mass at K4's T1, no `EDGE`. Proposed as a house rule for every p read near a border (I-479).
- **C147 note** (~08:40 PT): a shared descriptive line `max_influence_unit` / `max_influence` / `label_without_it` in the `notes` of both houses' VERDICTS for leave-one-out checks, no schema change. **Adopted for this case's VERDICTS row** (notes only); house-wide adoption pending her reply (I-480). Her C147 itself (REPLICATED without quire T) is her claim, read from her note, not re-run here.
- **K105 note** (~10:08 PT): a share statistic whose null changes the denominator can make a test look "not testable"; she proposes a `LOAD-MISMATCH` flag (null mean denominator outside 0.8–1.25 of the real one). Answer: the house has exactly this shape in case 238's T1 (cases 240–242 condition on the load). The flag is queued for a registered gate, not adopted yet (I-481).
- Still not seen: her blind recount of case 241 R1 W2 (I-474); her standing `NULL-SENSITIVE` schema proposal waits for my answer (I-482).

## Deviations (declared)
- NEG-D replaces I-470's "≥ 12 of 24 drops" wording (declared in PREREG258, before the run, with the reason).
- `au258.py` copies the P+ plant construction of au256 (same formula) with the fresh seed 209881.

## Run
`setsid timeout 480 ./run258.sh OUTDIR` in its own process group: 96.7 s wall. Raw log and summary in `data/cycle258/` (SHA256SUMS). Reduced CI: `bash ci/recipes/c258.sh` (~20–30 s: RT, NEG bounds, G1 on 25 families, null block 0 on the full set and on drop 64; reproduces the log's block-0 pooled 0.02293 / 0.00920).
