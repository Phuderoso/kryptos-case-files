# Case 244 — Audit: case 242's order effect after one correction and a cipher null; the LOAD-MISMATCH retro-check of cases 238–243 (cycle 259)

**Slot:** audit (pointer I-483). Ideas **I-475** (tested here) and **I-481** (done here, descriptive); K104 readout on case 242 A (Voynich's open request, I-479); new **I-484–I-488**.
Pre-registered as [PREREG259](../tools/cycle259/PREREG259.md) (local commit 50cb60f, 2026-12-04 16:34:44 MST, before `au259.py run` ever read K4; the run started at 16:34:48). Base: origin/main **aec5652** (c257 and c258 published). Code: [`tools/cycle259/`](../tools/cycle259/) (`au259.py`, `run259.sh`, `smoke259.txt`, `HASHES259.txt`; `ld257.py`, `cn255.py`, `fp253.py` imported unchanged); raw results (stamped, rule 5): [`data/cycle259/`](../data/cycle259/).
**Verdict: no solution (no K4 search this cycle). I-475: with one correction across case 242 B's ten cells, K4's letter order is not above its own shuffles (family p 0.097; the statistic has power 0.45 on true near-identity plants) → `INSUFFICIENT-DISCRIMINATION`. Against 360 full cipher texts of English (case 240's strata, period 5–10) K4's order score is ordinary (pooled p 0.10) → `CIPHER-NULL-EXPLAINS`. I-481: every registered null of cases 238–243 keeps the real denominator (ratio 1.000 in all 14 rows) → `LOAD-MATCHED`, no correction.** Case 242's line "K4's letter order scores a little better than a random order" was descriptive and uncorrected. After the correction across cells it is gone (addendum on case 242).

## Why these items
Case 242 B printed three of ten correlated cells with p_N1 0.029–0.045 (K4 against shuffles of its own 73 non-crib letters) and queued the correction (I-475). That sentence is in a published case, so it needed either a corrected number or a withdrawal. Voynich's K105 note brought a lesson from her khipu work: a null that changes the denominator of a share can manufacture both a "not testable" and a "signal". Cases 238–243 are all share-shaped (a count of crib seats near home), and none of them had printed the null's denominator beside the real one (I-481). The rest of the audit list (I-394 rest, I-395, I-425, I-442) has no published sentence at stake today and stays queued (I-488).

## The test (as frozen)
- **Statistic** (case 242 B, `ld257.py` unchanged): S(alph, q) = ln P(the 73 non-crib CT letters | sparse near-identity key, trigram English PT clamped to the cribs) − 73 ln(1/26), w 2, cells AZ / KA × q 0.2–0.9. For a text against a reference of its own letters reshuffled: z per cell, **Zmax over the ten cells** (the correction); p per cell and minp secondary.
- **A1:** reference 2,000 shuffles (209885); 1,000 pseudo-K4 shuffles for calibration and 500 more for the NEG gate (209886); 20 sparse-key plants per (tableau, q 0.5 / 0.9) with 100 own shuffles each (209889). Label: p_fw < 0.05 → `ABOVE-SHUFFLE-NULL`; else `NO-SIGNAL` if power at q 0.9 ≥ 0.8 on both tableaux, otherwise `INSUFFICIENT-DISCRIMINATION`.
- **A2:** 60 full 97-letter texts per stratum S1–S6 (Vigenère / Beaufort A–Z, Quagmire III on the KRYPTOS tableau, Quagmire III / I / II on keyword alphabets; period 5–10; K1–K3 English windows with the cribs at the official seats; 209887), each against 100 shuffles of its own letters (209888). Pooled p ≥ 0.05 → `CIPHER-NULL-EXPLAINS`.
- **A3 / A4 (descriptive):** one non-crib block shuffled at a time (0–20, 34–62, 74–96; 500 each, 209891); doubled letters and p_fw given the doubles count.
- **B (descriptive, I-481):** denominator D and event count E (seats within ±2, the load), real vs null mean; `LOAD-MISMATCH` if D_null / D_real is outside 0.8–1.25. **K104** on case 242 A: null mass at K4's frame maximum, p with ≥ and with >.

## Results
Gates: **RC PASS** (case 242's N1 stream 209873 regenerated: K4's ten p_N1 and S values equal summary257.json, |Δp| < 1e-12); **RT 6 / 6** (one full cipher text per stratum decrypts back; seats equal the seat-only encryption); **NEG 21 / 500** at p_fw ≤ 0.05 (bound 37 = Binomial(500, 0.05) q99) PASS. Wall 125 s (16:34:48–16:36:53 MST).

**A1 — look-elsewhere across the ten cells**

| cell | AZ 0.2 | AZ 0.33 | AZ 0.5 | AZ 0.7 | AZ 0.9 | KA 0.2 | KA 0.33 | KA 0.5 | KA 0.7 | KA 0.9 |
|---|---|---|---|---|---|---|---|---|---|---|
| p vs 2,000 fresh shuffles | 0.308 | 0.214 | 0.144 | 0.076 | **0.032** | 0.150 | 0.094 | 0.060 | **0.050** | **0.045** |
| z | +0.49 | +0.77 | +1.07 | +1.45 | **+1.94** | +1.03 | +1.35 | +1.59 | +1.72 | +1.78 |

- The fresh reference reproduces case 242's pattern (0.029 / 0.045 / 0.037 there; 0.032 / 0.050 / 0.045 here).
- **Zmax 1.94 → family p_fw 0.097** (calibrated q95 of Zmax 2.22); the minp version agrees (0.0315 → 0.095; calibrated q05 of minp 0.018).
- **Power:** sparse plants at q 0.9 clear the calibrated bar 9 / 20 on AZ and 9 / 20 on KA (0.45); at q 0.5, 3 / 20 and 2 / 20. Even a text that *is* a near-identity encipherment at 90 % of its letters rarely shows an order effect this statistic can see.
- **Label (frozen): `INSUFFICIENT-DISCRIMINATION`.** The correction removes the effect, and the statistic is too weak to exclude one.

**A2 — cipher-generated null** (K4's Zmax on the first 100 reference shuffles: 2.01)

| stratum | S1 VIG-AZ | S2 BEAU-AZ | S3 Q3-KA | S4 Q3-KW | S5 Q1-KW | S6 Q2-KW | pooled (360) |
|---|---|---|---|---|---|---|---|
| Zmax median · q95 | 0.85 · 2.20 | 1.00 · 2.33 | 0.91 · 2.27 | 1.05 · 2.25 | 0.94 · 2.24 | 0.92 · 2.86 | — |
| p (K4) | 0.082 | 0.098 | 0.164 | 0.131 | 0.082 | 0.131 | **0.1025** |

- **Label (frozen): `CIPHER-NULL-EXPLAINS`.** About one classical cipher text of English in ten shows an order effect at least as large as K4's. The smoke run made the same point by accident: its stand-in, an ordinary Vigenère text, gave family p 0.02. Spearman(load, Zmax) +0.05, so the effect does not ride on the crib-seat load. Nine of 360 texts had load ≥ 11, and one of those reached K4's Zmax (descriptive).

**A3 / A4 (descriptive)**
- Block-local shuffles: shuffling 74–96 (after BERLINCLOCK) costs K4 up to 3.0 nats (KA q 0.9) and 1.8 (AZ q 0.9); shuffling 34–62 costs 2.2 / 1.7; shuffling 0–20 costs nothing, and it even helps at KA q 0.9 (−0.9). `max_influence_unit=block 74–96; max_influence=3.02 nats; label_without_it` not computed (the family label is already `INSUFFICIENT-DISCRIMINATION`). What there is sits in the two blocks after each crib. That is post hoc and is not a lead (I-486 records it so nobody rediscovers it as one).
- Doubled letters at adjacent non-crib pairs: K4 3, shuffles 2.84 (p 0.57). Conditioning the family p on ≥ 3 doubles (K105 form) gives 0.083 (n 527). Doubles do not carry it.

**B — I-481 LOAD-MISMATCH retro-check** (D = denominator; E = load at w 2, the event count)

| case | null | D real · null | ratio | flag | E real · null mean | note |
|---|---|---|---|---|---|---|
| 238 / 239 | N1 shuffled K4 (5,000 fresh) | 24 · 24.00 | 1.000 | LOAD-MATCHED | 11 · 4.70 | seats |
| 238 | N1, n_S of the best set E K R S T | 11 · 11.00 | 1.000 | LOAD-MATCHED | 10 · 2.45 | set |
| 238 / 239 | N2 permuted crib letters (5,000 fresh) | 24 · 24.00 | 1.000 | LOAD-MATCHED | 11 · 5.34 | seats |
| 238 | N2, n_S of E K R S T | 11 · 11.00 | 1.000 | LOAD-MATCHED | 10 · 3.12 | set |
| 240 | S1–S6 (stored, 20,000 each) | 24 · 24.00 | 1.000 | LOAD-MATCHED | 11 · 4.57–4.65 | p given load ≥ 11 rests on 1,390 / 31 / 483 / 570 / 451 / 419 null texts |
| 241 / 243 | drop-one, S1 (2,000 fresh, mean of 24 drops) | 23 · 23.00 | 1.000 | LOAD-MATCHED | 10.54 · 4.48 | seats |
| 242 A | frame maximum, AZ / KA w 2 (stored 20) | 24 · 24.00 | 1.000 | LOAD-MATCHED | 14 · 14.20 / 14.25 | per frame |
| 242 B | N0 / N1 | 73 · 73.00 | 1.000 | LOAD-MATCHED | — | likelihood, no event count |

- **No `LOAD-MISMATCH` anywhere** (the denominators are fixed by the cribs and the nulls never move them). The event ratio (K4 2.1–4.1 × the shuffle mean) is the case 238 surprise itself, and it is the reason case 240 conditioned on the load. It is not a defect of the null.
- One thing the check did turn up: case 240's "p given load ≥ 11" for S2 (Beaufort) rests on **31** null texts (15 of 31, CP95 0.30–0.67). The reading "ordinary in every null" stands, but the S2 number is loose. That is now said in a case 240 addendum and in I-485; no label changes.

**K104 on case 242 A** (null mass at K4's frame maximum among the 20 shuffles; p with ≥ and with >)

| | AZ w 0 | AZ w 1 | AZ w 2 | AZ w 3 | KA w 0 | KA w 1 | KA w 2 | KA w 3 |
|---|---|---|---|---|---|---|---|---|
| K4 max | 7 | 11 | 14 | 17 | 7 | 11 | 14 | 17 |
| null mass at K4's value | 0.55 | 0.40 | **0.80** | 0.65 | 0.55 | 0.50 | 0.65 | 0.35 |
| p (≥) · p (>) | 0.95 · 0.43 | 1.00 · 0.62 | 1.00 · 0.24 | 0.81 · 0.19 | 0.95 · 0.43 | 1.00 · 0.52 | 0.95 · 0.33 | 0.52 · 0.19 |

- Voynich suspected case 242 had heavy ties (her khipu case had 85–87 % of null maxima on one value). It does: up to 80 % of the shuffled maxima sit exactly on K4's value. Both readings of the tie stay far above 0.05 (p(>) ≥ 0.19), so `NO-SIGNAL` holds, and no `EDGE` arises. The `EXACT-EXCL` side does not depend on the null at all.

## Reading
- Case 242's order-effect sentence was a description of three uncorrected cells. With the one correction it lacked, it is a 1-in-10 event among K4's own shuffles. For a classical cipher of English it is a 1-in-10 event too. And the statistic is weak: it sees a true near-identity encipherment less than half the time at q 0.9. There is nothing here to follow, and nothing excluded either.
- The LOAD-MISMATCH flag is clean for this whole series: every null in cases 238–243 is load-matched in the denominator. The series' main finding (the load, not the letter set, is the surprise) was already reached by conditioning in case 240, which is Voynich's K105 remedy applied two days before she wrote it down.
- Labels: `INSUFFICIENT-DISCRIMINATION` (A1), `CIPHER-NULL-EXPLAINS` (A2, outside the shared vocabulary as in case 240), `LOAD-MATCHED` (B, descriptive, new flag word, I-481 / I-484).

## Declared deviations
- Before the PREREG commit, in smoke only (K4 never scored): the first draft had a hard P+ gate (≥ 9 / 10 plants detected at q 0.9). Smoke showed the statistic's real power is far lower (1 / 3 per tableau), so the frozen design reports power and uses it only in the label rule, the house's usual `INSUFFICIENT-DISCRIMINATION` form. The NEG bound also changed from a fixed 0.07 to the Binomial(500, 0.05) q99 (37 / 500), and the primary statistic was switched from minp to Zmax (minp kept as secondary). All of this was frozen in PREREG259 before the run.
- Stamp lines were added to the head of `run259.log` at filing (rule 5); the raw log's sha256 is in the stamp.

## News (2026-12-04, evening)
Nothing solves K4. Paradigm's K4 page still answers 200 (www.paradigm.xyz/writing/kryptos), K5 "in the future". kryptosbot findings (200 at www.kryptosbot.com/findings/) is still dated 29 September 2026. The fmsg.ai hackathon, open since 28 November, has no winner. nitsuah/kryptos pushed today (23:12 UTC = 16:12 MST), but only type-annotation and dependency fixes. Its negative-space page is still dated 24 October. No new paper or authenticated solution found.

## Run
`setsid timeout 480 ./run259.sh OUTDIR` in its own process group: 125 s wall. Reduced CI: `bash ci/recipes/c259.sh` (~15–30 s: RC, RT, K4's ten z against the first 400 reference shuffles, part B, K104).

Seeds 209884 (smoke, RT), 209885 (A1 reference), 209886 (A1 calibration + NEG), 209887 (A2 texts), 209888 (A2 shuffles), 209889 (plants), 209890 (B), 209891 (A3). **Next free seed 209892.**
