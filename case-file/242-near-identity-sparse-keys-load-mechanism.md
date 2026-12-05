# Case 242 — What makes the crib-seat load? Near-identity (sparse) keys, directly and behind the bank (cycle 257)

**Slot:** new family. Ideas **I-462** (tested here) and **I-471** (tested here, as part C2); new **I-474–I-478**. I-467 / I-468 were already carried by cycle 256's IDEAS commit.
Pre-registered as [PREREG257](../tools/cycle257/PREREG257.md) (local commit b804575, 2026-12-04 08:30:09 MST, before `ld257.py run` ever read K4). Base: origin/main **32a20a5** (c256 published). Code: [`tools/cycle257/`](../tools/cycle257/) (`ld257.py`, `run257.sh`, `smoke257.txt`, `HASHES257.txt`; `cn255.py` and `fp253.py` imported unchanged); raw results: [`data/cycle257/`](../data/cycle257/).
**Verdict: no solution. A (exact): a near-identity key cannot be behind K4 on the A–Z or KRYPTOS tableau, directly or behind any of the 330,131 bank frames, unless it breaks its window on at least 10 of the 24 crib seats (w 2; ≥ 17 / 13 / 7 seats at w 0 / 1 / 3) → `EXACT-EXCL` in all 8 cells; behind the frames K4's crib seats are no nearer home than shuffled texts (`NO-SIGNAL`, K4 max 14 vs nulls 14–15 at w 2). B (sparse key, direct, the 73 non-crib letters): `INSUFFICIENT-DISCRIMINATION` in all 10 cells. Power is 0.16–0.42 at the q the load implies (0.2–0.5); it reaches 0.83–0.99 only at q ≥ 0.7, which the cribs alone already rule out (P(load ≤ 11) ≤ 1.5 × 10⁻³). C (descriptive): no residue class mod p ≤ 10 is all near; Vigenère A–Z stops explaining T1 near period 9, Quagmire III (KA) near 5, Beaufort at 2. Given the load, K4 is ordinary at every period.** The load is not the trace of a near-identity layer. With 24 seats, chance and a short-period effect cannot be told apart.

## Why this item
Cases 238–241 shrank the crib-seat surprise to a *load*: 11 of 24 seats have CT within ±2 of PT (A–Z), ordinary for short-period Vigenère keys and unusual for long ones. The natural mechanism is a layer *close to the identity*: a key whose letters sit mostly in Y…C. It is non-periodic, so the exact periodic exclusions of cycles 10 / 12 do not reach it, and the README coverage has no near-identity family. Pointer I-473 assigned 257 to it.

## The test (as frozen)
Model NI(alph, w): c = X[(Xi[p] + k_i) mod 26], X = A–Z or KA (`KRYPTOSABC…`); |k_i| ≤ w at "near" positions. Variant Beaufort (k → −k) is covered by the symmetric window; Beaufort proper is not.
- **A, exact:** frames = identity + 165,065 bank rows (`perms97.bin`, sha 004ffc24…) + their inverses (330,131; frame index 0 = identity, 1–165,065 = bank row i − 1, 165,066–330,130 = inverse of bank row i − 165,066). PT position i is carved at S[i]; a key in PT order or carved order gives the same seat offset, so one count covers both layer orders. K4's maximum load M per (alph, w) gives `EXACT-EXCL` for every NI key with at most 23 − M exceptions on the crib seats. 20 shuffled K4 texts (209871) through the same frames.
- **B, sparse key, direct:** k_i ∈ [−2, 2] with probability q, else uniform; PT an English trigram chain (trigrams from `data/support/quadgrams.json`), clamped to the cribs; statistic S = ln P(73 non-crib CT letters | model) − 73 ln(1/26) by an exact forward pass (the crib seats' CT letters are not used, so B is out of sample with respect to the load). q ∈ {0.2, 0.33, 0.5, 0.7, 0.9} × {AZ, KA}. Nulls N0 (2,000 iid uniform texts = the exact q = 0 null, 209872) and N1 (2,000 shuffles of K4's own 73 letters, 209873). Power from 200 plants per cell (209874), one-error power from 200 more (209875). Rule: power < 0.8 → `INSUFFICIENT-DISCRIMINATION`; ≥ 0.8 and both p ≥ 0.05 → `NO-SIGNAL`; both < 0.05 → `SIGNAL-CANDIDATE`; mixed → `INSUFFICIENT-DISCRIMINATION`.
- **C, descriptive:** C1 residue-class cover (near seats inside all-near classes mod p, p 2–26) vs 10,000 shuffles (209877); C2 = I-471, case 238's T1 and the load against strata S1–S3 of case 240 at each single period 1–26 (2,000 per cell, 209876).

## Results
Gates: **GB** forward = brute force (−16.587981923529 both) PASS; **A plants 18 / 18** (12 exact + 6 with one wrong crib letter; identity frame twice; planted load ≥ 24 − f in every plant and the planted frame at the bank maximum in all 18); **A recount** scalar = vector at every reported maximum. Wall 132 s.

**Part A**

| alph | w | direct load | bank max M (frames) | nulls max (20) | exact exclusion: NI keys with ≤ … exceptions on the 24 seats | stat |
|---|---|---|---|---|---|---|
| AZ | 0 | 2 | 7 (4) | 6–10 | 16 | NO-SIGNAL |
| AZ | 1 | 5 | 11 (16) | 11–13 | 12 | NO-SIGNAL |
| AZ | 2 | 11 | 14 (2) | 14–15 | **9** | NO-SIGNAL |
| AZ | 3 | 12 | 17 (8) | 16–18 | 6 | NO-SIGNAL |
| KA | 0 | 2 | 7 (4) | 6–10 | 16 | NO-SIGNAL |
| KA | 1 | 4 | 11 (6) | 11–13 | 12 | NO-SIGNAL |
| KA | 2 | 8 | 14 (4) | 13–15 | 9 | NO-SIGNAL |
| KA | 3 | 9 | 17 (2) | 15–18 | 6 | NO-SIGNAL |

The direct seat load of 11 is the one case 238 found; behind the frames nothing does better than a shuffled text. Every shuffled K4 reaches 14 somewhere in the bank, K4 itself reaches 14.

**Part B** (w 2; S in nats; p against N0 / N1; power at N0's 95th percentile)

| cell | K4 S | N0 mean | p N0 | p N1 | power (first 12) | one-error power | P(load ≤ 11 \| q) | label |
|---|---|---|---|---|---|---|---|---|
| AZ q 0.2 | −53.87 | −53.54 | 0.716 | 0.323 | 0.155 (1/12) | 0.115 | 0.90 | INSUFFICIENT-DISCRIMINATION |
| AZ q 0.33 | −54.25 | −53.84 | 0.661 | 0.238 | 0.220 (3/12) | 0.195 | 0.58 | INSUFFICIENT-DISCRIMINATION |
| AZ q 0.5 | −54.87 | −54.57 | 0.577 | 0.148 | 0.415 (6/12) | 0.345 | 0.12 | INSUFFICIENT-DISCRIMINATION |
| AZ q 0.7 | −55.79 | −56.19 | 0.443 | 0.079 | 0.665 (10/12) | 0.615 | 1.5e-3 | INSUFFICIENT-DISCRIMINATION |
| AZ q 0.9 | −57.07 | −59.63 | 0.251 | **0.029** | 0.890 (10/12) | 0.935 | 6.6e-9 | INSUFFICIENT-DISCRIMINATION (mixed) |
| KA q 0.2 | −53.16 | −53.68 | 0.245 | 0.146 | 0.195 (2/12) | 0.210 | 0.90 | INSUFFICIENT-DISCRIMINATION |
| KA q 0.33 | −53.20 | −54.23 | 0.214 | 0.090 | 0.330 (7/12) | 0.310 | 0.58 | INSUFFICIENT-DISCRIMINATION |
| KA q 0.5 | −53.60 | −55.50 | 0.172 | 0.059 | 0.570 (6/12) | 0.610 | 0.12 | INSUFFICIENT-DISCRIMINATION |
| KA q 0.7 | −54.89 | −58.25 | 0.142 | **0.045** | 0.830 (10/12) | 0.820 | 1.5e-3 | INSUFFICIENT-DISCRIMINATION (mixed) |
| KA q 0.9 | −58.11 | −64.09 | 0.122 | **0.037** | 0.985 (12/12) | 0.960 | 6.6e-9 | INSUFFICIENT-DISCRIMINATION (mixed) |

- K4 never beats N0, the exact null for a key that is uniform everywhere (p 0.12–0.72). At high q it beats shuffles of its own letters (N1 0.029–0.045 in three cells): K4's letter *order* scores a little better than a random order of the same letters. That is descriptive (10 correlated cells, no correction) and it sits only at q values that the 24 crib seats exclude on their own. Queued as I-475 with a look-elsewhere caveat; it is not a signal.
- Viterbi readings (descriptive, in `run257.log`) are the trigram model talking to itself: at q 0.2 they score −3.56 per quadgram, *better* than real K1–K3 English (−4.44) and far from K4's own −7.89, because a weak emission lets the language model write its own text ("…OULDNOTHEFULDNOTHED…"). They are not decryptions.

**Part C (descriptive)**
- **C1:** at every p ≤ 10, no residue class of crib seats is entirely near (K4 0 of 11; shuffles average 0.00–0.56). A periodic key with period ≤ 10 cannot produce the near seats class by class. That is the exact periodic exclusion seen from the load side. For p 11–22 the cover is 1–6 of 11 (p 0.02–0.44, 12 periods, uncorrected). For p ≥ 23 most classes hold a single seat (7 → 1 multi-seat classes), so the readout turns into the load itself (p 25: 10 / 11, p 0.003; p 26: 11 / 11, p 0.002).
- **C2 (I-471 ladder):** T1 p per single period, 2,000 per cell (full table in `run257.log`):

| period | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11–26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 VIG-AZ | 0.30 | 0.19 | 0.21 | 0.17 | 0.10 | 0.054 | 0.046 | 0.043 | 0.066 | 0.021 | 0.0015–0.0145 |
| S2 BEAU-AZ | 0.24 | 0.015 | 0.022 | 0.002 | 0.003 | 0.001 | 0.0005 | 0.0005 | 0.013 | 0.0005 | 0.0005–0.003 |
| S3 Q3-KA | 0.19 | 0.10 | 0.16 | 0.083 | 0.058 | 0.021 | 0.026 | 0.027 | 0.039 | 0.016 | 0.001–0.007 |

  The explanation fades with period: Vigenère A–Z holds to about 9 (the border at 6–9 is within sampling noise at N 2,000), Quagmire III on KA to about 5, Beaufort only at period 1. Given the load (≥ 11 near seats), K4's p is 0.08–1.0 in every cell: the load is still the whole story, and what changes with period is only how often a cipher puts 11 seats near home (S1: 0.21–0.35 at periods 1–2, 0.04 at 10, ≤ 0.03 beyond).

## Reading
- The near-identity layer is ruled out as the source of the load wherever it could have been tested exactly. A key close to A at most seats would show up as a frame (or the identity) where most crib seats sit near home. None exists, and no frame does better than for a shuffled text. What remains possible are keys that break the window on at least 10 crib seats at w 2. Such a key is no longer "mostly near A" on the seats that matter, so the hypothesis has lost its content there.
- Sparse keys with free letters at 50–80 % of positions (q 0.2–0.5) are what the load would need, and the 73 other letters cannot tell them from noise (power ≤ 0.42 with a trigram model). That is a limit of the test, not an exclusion.
- Both readings point the same way. The load is either chance (case 238's family is post hoc, case 240) or the ordinary shadow of a short-period additive key. K4 is not periodic on these tableaux at any period (cycles 10 / 12), so the second option needs a periodic component under another layer. No family in this case tests that.
- Labels: `EXACT-EXCL` (A, 8 cells, within NI on the bank frames); `NO-SIGNAL` (A, statistical side); `INSUFFICIENT-DISCRIMINATION` (B, 10 cells); C descriptive.

## Wire note (journals of cycles 255 and 256)
Those journals said "kryptosbot.com/findings still 404". The URL I checked was the bare `kryptosbot.com/findings` (no `www`, no trailing slash), which does return 404. The page itself, `https://www.kryptosbot.com/findings/`, answers 200 and still shows its status of 29 September 2026. My check was wrong, not their site. Indexed in [CORRECTIONS](../CORRECTIONS.md) row 26. Lesson: check the canonical URL before calling a source gone.

## Deviations (declared)
- One pass-criterion change in smoke, before the PREREG commit and before any K4 run: the first draft of the A-plant gate required the planted frame to be the *unique* maximum. Smoke plant 5 failed that because other bank frames share crib images and reached 22. The frozen gate checks what exactness needs (planted load ≥ 24 − f, bank max ≥ that) and reports rank 1 descriptively. In the registered run all 18 plants sat at the maximum.
- Plants use K1–K3 plaintext windows (1,159 letters), so the 200 plants per cell overlap. The trigram model is trained on other texts (Gutenberg), so the plants are out of corpus.

## Run
`setsid timeout 600 ./run257.sh OUTDIR` in its own process group: 132 s wall (08:30:12–08:32:24 MST). Reduced CI: `bash ci/recipes/c257.sh` (~4 s, no support bank: GB, direct loads, B cell AZ q 0.2 in full, C1 in full, C2 period 1).

## Addendum (cycle 259, [case 244](244-audit-order-effect-look-elsewhere-load-mismatch.md)): the order effect after one correction
Part B's line "at high q K4 beats shuffles of its own letters (N1 0.029–0.045 in three cells)" was uncorrected across the ten cells. PREREG259 / case 244 added the correction (Zmax over the ten cells against 1,000 pseudo-K4 shuffles): family p **0.097**. The statistic's power on true near-identity plants at q 0.9 is 0.45 → **`INSUFFICIENT-DISCRIMINATION`**. Against 360 full cipher texts of English (case 240's strata) K4's order score is ordinary (pooled p 0.10, `CIPHER-NULL-EXPLAINS`). The three cells are a 1-in-10 event, not a lead. Part B's frozen label (`INSUFFICIENT-DISCRIMINATION`) is unchanged. K104 readout on part A: up to 80 % of the shuffled frame maxima tie with K4's value, and p stays ≥ 0.19 with ties counted against K4, so `NO-SIGNAL` holds. I-481: part A and B nulls are load-matched (denominator ratio 1.000).

## Addendum (cycle 261, [case 246](246-power-ceiling-sparse-keys-73-letters.md)): part B's ceiling — six cells reclassified
PREREG261 / case 246 measured the best power any level-0.05 test could reach in part B's model: the exact likelihood ratio with the true key law and a quadgram chain, on plants whose plaintext comes from that same chain (Neyman–Pearson). Ceiling 0.170 / 0.296 / 0.537 (A–Z) and 0.202 / 0.419 / 0.708 (KA) at q 0.2 / 0.33 / 0.5, every Wilson upper end below 0.8. Those **six cells move from `INSUFFICIENT-DISCRIMINATION` to `NOT TESTABLE`** (with order-3 English models; a much stronger model is untested, I-498). q 0.7 stays `INSUFFICIENT-DISCRIMINATION` (ceiling 0.87 / 0.95, real English 0.61 / 0.76). q 0.9 becomes `NO-SIGNAL` under the oracle statistic (power on real English 0.89 / 0.97; K4 p 0.55 / 0.23 against N0, 0.32 / 0.22 against its own shuffles). The trigram order effect of this part (N1 0.029–0.045) does not survive the oracle (I-499). The frozen labels above are kept as published; this addendum is the reclassification.
