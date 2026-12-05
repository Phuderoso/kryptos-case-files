# PREREG261 — Power ceiling for sparse keys on 73 letters (cycle 261, free slot, I-477)

Written and committed **before** `pc261.py run` is ever executed. The tool has only been run in `smoke` mode (seed 209901 and offsets: random texts, plants, gates; K4 is never scored). The only K4 numbers quoted are published ones (case 242 part B: S3 −53.87 … −58.11 per cell, power 0.16–0.42 at q 0.2–0.5, `INSUFFICIENT-DISCRIMINATION` in all 10 cells; P(load ≤ 11 | q) 0.90 / 0.58 / 0.12 / 1.5e-3 / 6.6e-9).

## Why this item
Case 242 part B could not tell a sparse near-identity key from noise on K4's 73 non-crib letters with a trigram model (power ≤ 0.42 where the load lives, q 0.2–0.5). Case 244 measured 0.45 for its order statistic at q 0.9. The open question (I-477) is whether that is a weak test or a weak problem: **what is the best power any test could reach here?** If the ceiling itself is below 0.8, more modelling cannot help and the cell is `NOT TESTABLE`, not "not yet discriminated". Pointer I-494 makes I-477 the preferred free item. Alternatives set aside: I-393, I-400, I-406. Voynich's C150 lesson (a planted size must be checked against the statistic's ceiling before freezing) is the same move from her side and is credited in the case file.

## Model (case 242 part B, unchanged)
c = X[(Xi[p] + k_i) mod 26], X = A–Z or KA (`KRYPTOSABC…`); k_i uniform on [−2, 2] with probability q, uniform on Z26 otherwise (w 2). Cells: {AZ, KA} × q ∈ {0.2, 0.33, 0.5, 0.7, 0.9} (10, as in case 242). The 24 crib letters (EASTNORTHEAST 21–33, BERLINCLOCK 63–73, 0-indexed) clamp the plaintext; their CT letters are **not** read (out of sample w.r.t. the load). Under q = 0 the 73 CT letters are iid uniform for **any** plaintext, so N0 is the exact null.

## Statistics
- **S3** = case 242's statistic (trigram chain; `ld257.py` imported unchanged, sha 8b4902da…). Anchor: K4's S3 must reproduce case 242's table to 2 decimals (reproduction check, reported).
- **S4 (oracle)** = ln P(73 non-crib CT | true q, w, tableau; PT an order-3 quadgram chain from `data/support/qg.bin`, sha 4a02ba4e…, clamped to the cribs) − 73 ln(1/26), exact forward over 26³ states (`pc261.c`). It equals the log likelihood ratio against N0 plus a constant per cell (ln P(cribs) under the chain).

## Plants and nulls (seeds)
- **N0:** 5,000 iid uniform texts (209896), shared across cells. **N1:** 2,000 shuffles of K4's own 73 non-crib letters (209897).
- **M (model-matched):** 1,000 plaintexts drawn from the same quadgram chain conditioned on the 24 crib letters (forward-filter backward-sample, 209898), keys per cell from the true law (stream [209898, tableau, q]). For M, S4 **is** the Neyman–Pearson statistic, so **power_M(S4) at N0's 95th percentile is the ceiling** of any level-0.05 test against that alternative (Wilson 95 % intervals printed).
- **E (real English):** 500 K1–K3 plaintext windows with the cribs written in (209899; windows overlap, 1,159-letter source, as in case 242), same key stream. power_E(S4) is what the best model achieves on real English.
- **PC (positive control):** 20 plants per tableau with q = 1 (every key letter in the window), K1–K3 plaintext (209900).

## Gates (all must pass, else no labels)
- **G1:** C forward = vectorised brute force over 26⁴ paths (4 free seats, rest clamped), |Δ| < 1e-8.
- **G2:** S4 at q = 0 is text-independent (range < 1e-9).
- **G3:** FFBS plaintexts keep the 24 crib letters.
- **G5:** ≥ 90 % of PC plants per tableau above N0's 95th percentile under the q 0.9 model.

## Rules (frozen), per cell
1. power_M(S4) < 0.8 → **`NOT TESTABLE`** (no level-0.05 test reaches 0.8 even when the plaintext law is the model's own; the direct sparse-key family is not testable on 73 letters at that q with an order-3 English model).
2. else power_E(S4) < 0.8 → **`INSUFFICIENT-DISCRIMINATION`** (testable in principle, not on real English with this model).
3. else K4's S4 vs N0 and N1: both p ≥ 0.05 → `NO-SIGNAL`; both < 0.05 → `SIGNAL-CANDIDATE` (a lead to audit, not a solution); mixed → `INSUFFICIENT-DISCRIMINATION`.
- **Analytic PT-law-free bound (descriptive, reported beside every cell):** H(CT) ≥ H(key) gives D(P_CT ‖ U) ≤ 73 (ln 26 − H(key)), and for any test d(power ‖ 0.05) ≤ D. It holds for every plaintext law (no language model involved); it bites only where D < ln 20 ≈ 3.0 nats.
- **Declared limit:** the ceiling in rule 1 is relative to an order-3 chain. Real English has lower entropy than the chain, so a much stronger language model could in principle lift power above the M ceiling; the only model-free ceiling is the analytic bound. The case file must say so.
- **E English (descriptive):** Viterbi of K4 at its highest-S4 cell, quadgram score per letter. Case 242 showed such readings are the model talking to itself; only a full coherent 97-letter English text with both cribs in place counts as a solution.

## Budget
`setsid timeout 600 ./run261.sh OUTDIR`, 7 OpenMP threads; smoke (320 texts per cell) took 0.5 s per cell, the registered sizes (8,500 S4 texts per cell + S3) are expected at ~1–3 min wall. Seeds 209896–209901 (209901 smoke). Next free seed **209902**.

## Deviation before freezing (smoke only, K4 never scored)
First draft of G2 asked for S4 = 0 at q = 0; the forward pass includes ln P(cribs) under the chain, so the correct identity is "constant across texts". First draft of G5 asked for 100 % of PC plants above N0's **maximum**; one q = 1 smoke plant on a K1–K3 coordinate window sat below it (−54.61 vs N0 max −50.96, threshold −54.01). The frozen gate uses the test's own threshold and ≥ 90 %.
