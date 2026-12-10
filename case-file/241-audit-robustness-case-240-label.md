# Case 241 — Audit: how robust is case 240's STRATUM-DEPENDENT? Seeds, period window, one seat at a time (cycle 256)

**Slot:** audit. Idea **I-469** (tested here); new **I-470–I-473**; carried in this cycle's IDEAS commit: I-467, I-468 (2026-12-04, method).
Pre-registered as [PREREG256](../tools/cycle256/PREREG256.md) (local commit 10399eb, 2026-12-04 04:28:57 MST, before `au256.py run` ever read K4). Base: origin/main **a464d10** (c255 published). Code: [`tools/cycle256/`](../tools/cycle256/) (`au256.py`, `run256.sh`, `posthoc256.py`, `smoke256.txt`, `HASHES256.txt`; `cn255.py` and `fp253.py` imported unchanged); raw results (stamped): [`data/cycle256/`](../data/cycle256/).
**Verdict: no solution (no K4 search this cycle). R3 REPLICATED: a fresh-seed rerun of case 240 gives `STRATUM-DEPENDENT` again (pooled p 0.0255, Vigenère A–Z 0.061). R1 `PERIOD-DEPENDENT` (frozen): the "a short-key cipher explains it" reading holds only for short periods: at periods 1–4 every stratum explains K4 (pooled 0.133, `CIPHER-NULL-EXPLAINS`); at 11–16 and 17–26 every stratum is below 0.05 (pooled 0.005 / 0.003, `SURVIVES-CIPHER-NULL`). R2 (leave one seat out) INSUFFICIENT-DISCRIMINATION by the frozen rule: the NEG gate missed its bound (0.0809 > 0.08); descriptively, no single seat carries the result (pooled p 0.009–0.038 in all 24 drops) but the S1 border at 0.05 flips with one seat in 12 of 24 drops.** Given the load (≥ 11 seats within ±2) K4 stays ordinary in every window (p 0.11–0.94): still a load statistic.

## Why this item
Case 240 is the freshest conclusion and the base of cycle 257's planned family (I-462). Its label rested on one seed stream, one period window (5–10, chosen a priori but never varied) and all 24 seats at face value, with S1 at 0.058, close to the border. See PREREG256 for the candidates set aside.

## The test (as frozen)
Statistic: case 238's T1 (fp253.py, unchanged). Cipher strata S1–S6 as in case 240 (Vigenère / Beaufort A–Z, Quagmire III on KRYPTOS, Quagmire III / I / II on keyword alphabets), cribs at the official seats.
- **R3:** period 5–10, 20,000 per stratum (209862), calibration 1,000 (209863, ≤ 0.069). REPLICATED iff `STRATUM-DEPENDENT` again.
- **R1:** windows 1–4, 11–16, 17–26, 10,000 per stratum (209864), calibration 500 (209865, ≤ 0.076); case 240's rule per window; `PERIOD-DEPENDENT` iff any window gives `SURVIVES-CIPHER-NULL`.
- **R2:** drop each seat in turn (23-seat family rebuilt); shared null period 5–10, 2,000 per stratum (209866); `SEAT-ROBUST` iff pooled p < 0.05 in all 24 drops.
- **Gates:** RT 24 plants (6 strata × 4 windows, 209861); G1 (vectorised = brute force, full and per drop); P+ (VIG-AZ period 7 with keys in Y…C as K4, 209867: pooled ≤ 0.01 in every drop); NEG (120 fresh cipher draws × 24 drops, 209868: share of pairs with pooled p ≤ 0.05 ≤ 0.08).

## Results
K4 T1 **6.2021** (brute force identical), load 2 / 5 / 11 / 12 at w 0–3. Gates: RT **24 / 24**; G1 PASS (full and all 24 drops); P+ PASS (pooled 0.00008, the floor, in every drop); calibration PASS in all 6 + 18 cells (0.032–0.064); **NEG FAIL** (0.0809).

| part | window | S1 VIG | S2 BEAU | S3 Q3-KA | S4 Q3-KW | S5 Q1-KW | S6 Q2-KW | pooled | label |
|---|---|---|---|---|---|---|---|---|---|
| case 240 | 5–10 | 0.0582 | 0.0029 | 0.0294 | 0.0323 | 0.0145 | 0.0119 | 0.0248 | STRATUM-DEPENDENT |
| R3 (fresh) | 5–10 | **0.0607** | 0.0025 | 0.0305 | 0.0336 | 0.0130 | 0.0129 | **0.0255** | STRATUM-DEPENDENT → REPLICATED |
| R1 W1 | 1–4 | 0.201 | 0.066 | 0.136 | 0.142 | 0.131 | 0.125 | **0.133** | CIPHER-NULL-EXPLAINS |
| R1 W2 | 11–16 | 0.0118 | 0.0006 | 0.0066 | 0.0074 | 0.0034 | 0.0022 | **0.0053** | SURVIVES-CIPHER-NULL |
| R1 W3 | 17–26 | 0.0057 | 0.0007 | 0.0041 | 0.0045 | 0.0024 | 0.0011 | **0.0030** | SURVIVES-CIPHER-NULL |

- **Load readout (R1, descriptive):** share of replicates with load ≥ 11: W1 0.002–0.19, W2 0.001–0.024, W3 0.003–0.013; p given that load: W1 0.41–0.94, W2 0.17–0.28, W3 0.11–0.27. The load stays the whole story: what changes across windows is how often a cipher makes 11 near-home seats.
- **R2 (24 drops):** pooled p 0.0090 (drop seat 64, E/Y) to 0.0377 (seat 27); never ≥ 0.05. Dropping a seat that is *not* near home (e.g. 64, 71) lowers p; dropping a near-home seat raises it, to at most 0.038. Per-drop rule (N 2,000 per stratum, descriptive only): 12 drops `STRATUM-DEPENDENT`, 12 `SURVIVES-CIPHER-NULL`, all through S1 crossing 0.05 (S1 0.021–0.0755). Full table: `data/cycle256/run256.log`.
- **NEG, post hoc (posthoc256.py, no new seed, descriptive):** the 24 drops of one draw are almost the same test: 106 of 120 draws are flagged in 0 drops, 6 in all 24. At draw level 11 / 120 are flagged in ≥ 12 drops, against Binomial(120, 0.05) P(X ≥ 10) = 0.079. The pair-level bound 0.08 treated 2,880 correlated pairs as independent; it was too tight for its own design. That is my design slip, declared here; the frozen R2 label stays `INSUFFICIENT-DISCRIMINATION` and the rerun with a draw-level gate is queued (I-470).

## Reading
- Case 240's label is not a seed artifact (S1 0.058 → 0.061, both CP95 intervals above 0.05).
- The period window is a real analyst choice with a large effect. "Explained by a short-key cipher" means *periods ≤ 10*, and is strongest at ≤ 4, where a key repeating every 1–4 letters puts whole residue classes of seats near home. For periods 11–26 K4's load is unusual for every stratum (p ≤ 0.012). This sharpens I-462 (cycle 257): the load looks like a short-period or near-identity key effect, or chance, not like a long periodic key. K4 is *not* periodic on these tableaux at any of these periods (exact exclusions since cycles 10 / 12): the strata model the null, they are not candidates.
- One seat cannot move the pooled result across 0.05, but the line between `STRATUM-DEPENDENT` and `SURVIVES-CIPHER-NULL` at period 5–10 is a coin edge: it hangs on S1 at about 0.05 and moves with a single seat. Neither wording should be quoted without the other.
- Labels: no `EXACT-EXCL`, `NO-SIGNAL` or `LOW-POWER` applies; this is a null-model audit of a 24-seat statistic, and R2 at 2,000 per stratum supports no tail claim below 1 / 12,001.

## Deviations (declared)
- NEG gate bound mis-sized (pairs, not draws): frozen label kept, post hoc readout added, rerun queued (I-470).
- `posthoc256.py` is post hoc (hash in HASHES256.txt after the registered lines).

## Run
`setsid timeout 720 ./run256.sh OUTDIR` in its own process group: 228 s wall (04:29:00–04:32:49 MST). `null256.npz` (sha 22409d1b…e6c1) in the support backup only. Reduced CI: `bash ci/recipes/c256.sh` (~10 s).

## Addendum (cycle 258, case 243): R2 rerun with a correctly sized negative gate
Rerun in [case 243](243-rerun-leave-one-seat-out-draw-level-gate.md) (PREREG258), with 5,000 per stratum, fresh seeds, and a NEG gate bounded per drop (max over 24 drops of 600 draws ≤ 49) instead of over correlated pairs. All gates pass. Pooled p stays below 0.05 in every drop (0.0096–0.0368), so the result is **`SEAT-ROBUST`**. Per drop, 18 / 24 keep `STRATUM-DEPENDENT`; S1 lies wholly below 0.05 only when seat 63, 64 or 71 is dropped. The frozen R2 label above is not rewritten; it was the right label for the gate as built. The "12 of 24 drops flip" readout above came half from noise at N 2,000.

## Addendum (cycle 267b) — Adendo 2026-12-10: SHA256SUMS line of null256.npz
The text above is kept as written. As published in cycle 256, line 7 of `data/cycle256/SHA256SUMS` (7 lines) listed `null256.npz`, which is not in the repo (support backup only), with a note on the same line, so `sha256sum -c` gave 6 OK and 1 unreadable. The line moved to `data/cycle256/SHA256SUMS.raw`, a hash-only record, with the hash copied unchanged and without the note (which named a local path). `SHA256SUMS` keeps the 6 committed files: 6 OK. No data file, number or label of this case changes (data unchanged). Found by Firefly at the cycle 267 gate (I-538 legacy lists); CORRECTIONS row 36.
