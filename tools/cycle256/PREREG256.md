# PREREG256 — Robustness audit of case 240's frozen label (cycle 256, audit slot, I-469)

Written and committed **before** `au256.py run` is ever executed (the tool has only been run in `smoke` mode, seed 209869, which never reads K4). No new K4 number is quoted here; the case 240 numbers cited are the published ones (b74925f).

## Why this item
Case 240 (cycle 255) froze `STRATUM-DEPENDENT` for the case 238 statistic: pooled primary p 0.025 against six short-key cipher strata, with Vigenère A–Z (S1) the only stratum at p ≥ 0.05 (0.058), and a load reading (given 11 of 24 seats within ±2, K4 is ordinary). The label rests on three analyst choices made once: one seed stream, the period window 5–10, and all 24 seats at face value. S1 sits close to the 0.05 border, the window was chosen a priori but never varied, and a single transcription / crib-seat error would change one of the 24 offsets. It is the house's freshest conclusion and the base for cycle 257's planned new family (I-462), so it is audited before anything is built on it. The other audit candidates (I-394 rest, I-395, I-396, I-413, I-417, I-425, I-426, I-438, I-442) are bookkeeping on older, settled cases; no Voynich blind audit of PREREG255 has arrived.

## Code
`tools/cycle256/au256.py` imports `tools/cycle255/cn255.py` (generators, `hall`, `cp95`, `pval`) and `tools/cycle253/fp253.py` (statistic T1, brute force) **unchanged** (hashes in `HASHES256.txt`). Run: `setsid timeout 720 ./run256.sh OUTDIR` in its own process group (smoke timing suggests ≈ 3–4 min). Only that group may be killed.

## Parts (all frozen)
- **R3 replicate:** case 240's primary design with fresh seeds: period 5–10, S1–S6 × 20,000 (209862), calibration 1,000 per stratum (209863, share with p ≤ 0.05 must be ≤ 0.069). Label by case 240's frozen rule. **`REPLICATED`** iff the label is `STRATUM-DEPENDENT` again, else **`NOT-REPLICATED`** (the new label named).
- **R1 period windows:** the same six strata at W1 period 1–4, W2 11–16, W3 17–26 (10,000 each; streams SeedSequence([209864, w]); calibration 500 per stratum and window from [209865, w], share ≤ 0.076, the binomial 99 % bound at n 500). Case 240's rule per window. Summary: **`PERIOD-DEPENDENT`** iff any window gives `SURVIVES-CIPHER-NULL` (named); else **`PERIOD-ROBUST`**. Expectation stated in advance: long periods make seat offsets nearly independent, so W3 may well behave like the shuffle; a `PERIOD-DEPENDENT` result then says that the explanation needs *short* keys, not that case 240 was wrong. Per window also the share of replicates with load (w 2) ≥ 11 and p given that load (descriptive).
- **R2 leave-one-seat-out (one-letter-error robustness):** for each of the 24 crib seats, drop it; the 23-seat family is rebuilt (its own letter sets, n_S ≥ 5); K4 and a shared null (period 5–10, S1–S6 × 2,000 from 209866, generated on 24 seats and rescored per drop) are scored. Per drop: per-stratum p, pooled p (12,000), and case 240's rule (descriptive only at N 2,000). Summary: **`SEAT-ROBUST`** iff pooled p < 0.05 in all 24 drops; **`SEAT-FRAGILE`** otherwise (the seats named).

## Gates (any FAIL → `INSUFFICIENT-DISCRIMINATION` for the affected part)
- **RT:** 24 full-text plants (K1–K3 English window with the cribs over the official seats), 6 strata × 4 windows (209861): independent scalar decryption gives 97/97, seat path = full path, vectorised T1 = brute force. All parts.
- **G1:** K4 T1 vectorised = brute force on 24 seats (all parts) and in each of the 24 drops (R2).
- **P+ (positive control, R2):** a planted text with VIG-AZ period 7, key letters in Y…C (209867), scored as if it were K4 in every drop: pooled p ≤ 0.01 in all 24 drops.
- **NEG (negative control, R2):** 120 fresh cipher draws (20 per stratum, 209868) scored as if each were K4 in every drop against the same null: share of (draw, drop) pairs with pooled p ≤ 0.05 must be ≤ 0.08.
- Calibration gates for R3 / R1 as above.

## Not claimed
A statistic on 24 seats: no decryption, no solution and no exclusion can come out of this cycle. The strata are a model of the null, not candidate keys (K4 is not periodic on these tableaux, exact exclusions since cycles 10 / 12). Labels `EXACT-EXCL` / `NO-SIGNAL` / `LOW-POWER` do not apply; R2 at 2,000 per stratum is not used for tail claims below 1/12,001.

## Seeds
plants 209861, R3 209862, R3 calibration 209863, R1 209864, R1 calibration 209865, R2 209866, P+ 209867, NEG 209868, smoke 209869. Next free seed after this cycle: **209870**.
