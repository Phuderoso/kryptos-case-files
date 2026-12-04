# PREREG258 — Rerun of case 241's leave-one-seat-out with a correctly sized negative gate (cycle 258, free slot, I-470)

Written and committed **before** `au258.py run` is ever executed (the tool has only been run in `smoke` mode, seed 209883, which never reads K4: a cipher draw stands in for K4). No new K4 number is quoted here; the case 240 / 241 numbers cited are the published ones.

## Why this item
Case 241 (cycle 256) left R2, the leave-one-seat-out check of case 240's label, at `INSUFFICIENT-DISCRIMINATION` because its negative gate failed (0.0809 > 0.08). That bound was my design error: it treated 2,880 (draw, drop) pairs as independent, while the 24 drops of one draw are almost the same test. R2 also ran only 2,000 texts per stratum, so the S1 border (case 240 S1 0.058, case 241 0.061) could not be read per drop. I-470 is the queued fix and the pointer's default (I-474). The other free candidates (I-393, I-400, I-406, I-411, I-421, I-422, I-434, I-436, I-448, I-467) are older and none of them closes an open defect of a published case. It also lets me apply two method checks Voynich proposed this week (K104 tie mass / two seed blocks, C147 max-influence unit) as registered descriptive readouts.

## Code
`tools/cycle258/au258.py` imports `tools/cycle256/au256.py` (`gen_seats`, `score`, `label`, `plants`), `tools/cycle255/cn255.py` and `tools/cycle253/fp253.py`, all **unchanged** (hashes in `HASHES258.txt`). Run: `setsid timeout 480 ./run258.sh OUTDIR` in its own process group, 4 worker processes (smoke timing suggests ≈ 2–3 min). Only that group may be killed.

## Design (frozen)
- **Statistic:** case 238's T1 (fp253.py), cribs at the official seats (21–33 EASTNORTHEAST, 63–73 BERLINCLOCK, 0-indexed).
- **Null:** case 240's primary cipher strata S1–S6 (Vigenère / Beaufort A–Z, Quagmire III on the KRYPTOS tableau, Quagmire III / I / II on keyword alphabets), period 5–10, **5,000 texts per stratum** (30,000), generated as two independent blocks of 2,500 per stratum from `SeedSequence([209879, b]).spawn(6)`, b = 0, 1; generated on the 24 seats and rescored for each drop.
- **Families:** the full 24-seat set (a fresh-seed replicate of case 240's design, reported beside the drops) and the 24 drops (drop seat j, 23-seat family rebuilt with its own letter sets, n_S ≥ 5 as in fp253).
- **Per family (frozen labels, now read per drop):** per-stratum p = (1 + k) / (5,001), pooled p = (1 + Σk) / (30,001), case 240's rule: pooled ≥ 0.05 → `CIPHER-NULL-EXPLAINS`; else max stratum p < 0.05 → `SURVIVES-CIPHER-NULL`; else `STRATUM-DEPENDENT`.
- **Summary (frozen):** **`SEAT-ROBUST`** iff pooled p < 0.05 in all 24 drops; **`SEAT-FRAGILE`** otherwise (seats named). Any gate FAIL → `INSUFFICIENT-DISCRIMINATION`. Beside it, the count of per-drop labels and the S1 CP95 class per drop (interval wholly above 0.05 / wholly below / straddles).

## Gates (any FAIL → `INSUFFICIENT-DISCRIMINATION`)
- **RT:** 24 full-text plants, 6 strata × 4 windows (au256's `plants`, seed 209882): 24/24 round trips, seat path = full path, vectorised T1 = brute force.
- **G1:** K4 T1 vectorised = brute force on the full set and in each of the 24 drops.
- **P+:** a planted text with VIG-AZ period 7, key letters in Y…C (209881), scored as K4 in every drop: pooled p ≤ 0.01 in all 24 drops.
- **NEG-D (the fix):** 600 fresh cipher draws (100 per stratum, 209880), each scored as if it were K4, in every drop, against the same null. For each drop j the number of draws with pooled p ≤ 0.05 is, under exchangeability, at most Binomial(600, 0.05). Gate: the **maximum over the 24 drops** of that count ≤ the Binomial(600, 0.05) quantile at 1 − 0.01/24 (= 49; Bonferroni over drops, so a correct tool fails with probability ≤ 0.01).
- **NEG-F:** the same 600 draws on the full set: count ≤ the Binomial(600, 0.05) 99 % quantile (= 43).
- **Declared deviation from I-470's wording:** I-470 suggested gating on the share of draws flagged in ≥ 12 of 24 drops. That event is *not* bounded by 0.05 under the null (by Markov's inequality only by 24 × 0.05 / 12 = 0.10; case 241's post hoc readout saw 11 / 120), so it would be a mis-sized gate again. It is printed as a descriptive readout only.

## Descriptive readouts (registered, no label depends on them)
- **Two seed blocks (Voynich K104):** pooled p from block 0 and block 1 separately; a family whose two block p fall on different sides of 0.05 is flagged `EDGE` (descriptive).
- **Tie mass:** the share of the pooled null exactly equal to K4's T1 (T1 is discrete) and the share strictly above it.
- **Max influence (Voynich C147 form):** the seat whose drop moves pooled p most (|log10 ratio| to the full set), its pooled p and the label without it.
- **Load:** number of the 23 remaining seats within ±2.

## Not claimed
A statistic on 24 seats: no decryption, no solution and no exclusion can come out of this cycle. The strata model the null; they are not candidate keys (K4 is not periodic on these tableaux, exact exclusions since cycles 10 / 12). `EXACT-EXCL` / `NO-SIGNAL` / `LOW-POWER` do not apply. N 5,000 per stratum supports no tail claim below 1 / 30,001 pooled or 1 / 5,001 per stratum. Case 241's frozen R2 label stays as published; this cycle adds a new label beside it, it does not overwrite it.

## Seeds
null blocks 209879, NEG 209880, P+ 209881, RT plants 209882, smoke 209883. Next free seed after this cycle: **209884**.
