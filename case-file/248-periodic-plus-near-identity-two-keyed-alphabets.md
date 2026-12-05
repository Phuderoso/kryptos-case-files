# Case 248 — A short-period key with a near-identity tremor behind two different keyed alphabets (Quagmire I / II / IV), directly and behind the bank (cycle 263)

**Slot:** new family. Idea **I-492** (tested here, scope gap of case 245); new **I-508–I-515**. Pointer I-507 assigned 263 to I-492.
Pre-registered as [PREREG263](../tools/cycle263/PREREG263.md) (local commit c476117, 2026-12-05 08:37:39 MST, before `pn263.py run` ever scored K4; smoke and a `SMOKE263=1` run on a random text only). Base: local stack on origin/main **3fecf1c** (cycle 262, shas f8ede94 / bacf7ea / ea55636, not yet published). Code: [`tools/cycle263/`](../tools/cycle263/) (`pn263.py`, `pn263.c`, `run263.sh`, `smoke263.txt`, `smoke_run263.txt`, `HASHES263.txt`); raw results: [`data/cycle263/`](../data/cycle263/).
**Verdict: no solution. A (exact): a key made of a periodic part (period p, free letters) plus a near-identity part (|n| ≤ w) cannot be behind K4 under any of the 12 Quagmire I / II / IV alphabet pairs, directly or behind any of the 330,131 bank frames, with the key in PT or carved order and either sign, unless it breaks the window on more than 23 − M of the 24 crib seats, where M is K4's best load in that cell. In the weakest of the 48 cells per (p, w) that is e ≤ 7 / 2 / 0 / 0 exceptions excluded at p 7 for w 0 / 1 / 2 / 3, and e ≤ 14 / 9 / 6 / 4 at p 1 → `EXACT-EXCL` under those assumptions. The bound goes empty (M = 24 in some cell, and for shuffled texts too) from p 21 at w 0, p 16 at w 1, p 11 at w 2 and p 7 at w 3 (in all 48 cells from p 26 / 24 / 16 / 13) → `INSUFFICIENT-DISCRIMINATION` there. Statistically K4 is an ordinary shuffle (family T p 0.293, Zmax p 0.220, against 40 shuffles; direct family p 0.455) → `NO-SIGNAL`.** The best periodic-key decrypt reads like noise (−6.67 per quadgram, nulls −6.78 to −6.43). Case 245's conclusion does not change when the two alphabets differ.

## Why this item
Case 245 closed "periodic key + tremor" for the same alphabet on both sides (A–Z or KRYPTOS: Vigenère / Quagmire III / Beaufort) and named the gap: Quagmire I, II and IV (plain and cipher alphabets mixed differently). Cycle 206 (case 193) did SAT Quagmire I / II / IV directly, with no tremor and no frames. The news check also found an outside project (kryptosbot.com, status 2026-09-29) listing "repeating-key ciphers with two different keyword-mixed alphabets" as only partly tested, so this row is one that others read as open.

## The test (as frozen)
Model PNI2(P, C, sign, order, p, w): the cipher letter is C[(Pi[pt] + K[idx] + n) mod 26] (V) or the Beaufort form (B), with the plain-side alphabet P and cipher-side alphabet C taken from {AZ, KA (KRYPTOS), PA (PALIMPSEST), AB (ABSCISSA)}, P ≠ C: Quagmire I (P keyed, C = AZ) 3 pairs, II (P = AZ, C keyed) 3, IV (both keyed) 6 = 12. 4,992 cells = 12 pairs × 2 signs × 2 orders × p 1–26 × w 0–3. The seat offset is d = Ci[c] − Pi[pt] (V) or Ci[c] + Pi[pt] (B) at the 24 crib seats and the load is Σ over key classes of the largest number of seats inside one window of width 2w + 1 (the case 245 definition). Frames: identity + 165,065 bank rows + inverses (330,131), `perms97.bin` sha 004ffc24….
- **A exact:** K4 through all 330,131 frames, M per cell, `EXACT-EXCL` of e ≤ 23 − M.
- **A statistical (declared reduction):** K4 + 40 shuffles (seed 209909) through a fixed random 10 % subset of the frames (33,013, seed 209912), because 12 pairs cost ~55 s per full scan.
- **D:** identity frame only, K4 vs 10,000 shuffles (seed 209911), min-p family correction. **E:** quadgram readout of the best periodic-key decrypt (descriptive).
- **Gates:** plants (12, seed 209908, 6 with one wrong crib letter), independent scalar recount of K4's argmax in every cell, regression to case 245.

## Results
Gates: **plants 12 / 12**; **recount 4,992 / 4,992** (plain Python, brute force over k, no shared code with the C kernel); **regression 832 / 832** (the same kernel on AZ/AZ and KA/KA reproduces case 245's K4 maximum in every cell). Smoke added: the kernel equals `pn260.c` on all 4,992 cell values of random texts and frames. Wall 4 min 18 s (08:37:45–08:42:02 MST, OMP 7 threads, box load 7–10 from other jobs).

**Part A, exact bound** (K4's best load M over all 330,131 frames, maximum over the 48 cells at that (p, w): 12 pairs × 2 signs × 2 orders; the bracket is the maximum over the 40 shuffles on the 10 % subset only, so it is a lower bound on the full-bank null maximum and not comparable one for one; exclusion e ≤ 23 − M in the cell with the largest M)

| p | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| w 0 | 9 [10] → **14** | 11 [13] → 12 | 12 [12] → 11 | 12 [14] → 11 | 13 [14] → 10 | 14 [15] → 9 | 16 [16] → 7 | 16 [16] → 7 | 17 [18] → 6 | 19 [19] → 4 | 19 [20] → 4 |
| w 1 | 14 [16] → **9** | 16 [16] → 7 | 16 [17] → 7 | 18 [18] → 5 | 18 [19] → 5 | 19 [20] → 4 | 21 [20] → 2 | 21 [21] → 2 | 22 [22] → 1 | 22 [23] → 1 | 23 [24] → 0 |
| w 2 | 17 [17] → **6** | 18 [19] → 5 | 20 [20] → 3 | 20 [21] → 3 | 21 [22] → 2 | 21 [23] → 2 | 23 [23] → 0 | 22 [23] → 1 | 23 [24] → 0 | 24 [24] → — | 24 [24] → — |
| w 3 | 19 [20] → **4** | 21 [21] → 2 | 21 [22] → 2 | 22 [22] → 1 | 23 [23] → 0 | 23 [23] → 0 | 24 [24] → — | 24 [24] → — | 24 [24] → — | 24 [24] → — | 24 [24] → — |

- The first p with M = 24 in some cell is 21 / 16 / 11 / 7 for w 0 / 1 / 2 / 3 (case 245: 22 / 16 / 12 / 8 with 2 alphabets); in all 48 cells from p 26 / 24 / 16 / 13. 1,909 of the 4,992 cells have M = 24 (nothing excluded there); the shuffles on the subset already reach 24 in 182 / 416 / 729 / 886 cells at w 0 / 1 / 2 / 3. Twelve pairs give the key more places to fit, so the bound is a little weaker than case 245's (e ≤ 7 against 9 at p 7, w 0 for the worst cell).
- By class the picture is the same: at p ≤ 7 K4's largest maxima by class are Q-I 16 / 19 / 22 / 24 (w 0–3), Q-II 14 / 19 / 21 / 24 and Q-IV 15 / 21 / 23 / 24 (`summary263.json` has every cell).
- K4's subset maximum tops all 40 shuffles in 26 of 4,992 cells (largest margin 2: KA/AZ-B-carved p 7 w 0, 16 against 13–14) and sits below all shuffles in 9. That is what 41 exchangeable texts give by chance.

**Part A, statistical (subset, 41 texts):** 3,695 informative cells. All 12 pairs: T K4 0.021 (nulls −0.055 to 0.067), **p 0.293**; Zmax 5.45 (nulls 3.70–8.30), **p 0.220** → **`NO-SIGNAL`**. By class (same rule, descriptive; 3 sub-families, no correction): Q-I p 0.39 / 0.098, Q-II p 0.22 / 0.90, Q-IV p 0.39 / 0.61 → `NO-SIGNAL` in all three.

**Part D, direct:** K4's smallest per-cell p is 0.0012 (Q-I AB/AZ-B-PT p 13 w 0, load 17); 94 of 4,992 cells below 0.05 (4,992 × 0.05 = 250 expected from independent cells, fewer since cells are strongly dependent); family **p 0.455** (Q-I 0.144, Q-II 0.723, Q-IV 0.887) → **`NO-SIGNAL`** (direct).

**Part E (descriptive):** K4's best decrypt scores −6.672 per quadgram (Q-II AZ/KA-V-PT p 6 w 0, frame 174,028: `SRHQRQMELAYJIKEBQMONFDATMJORTNEASTREULLVYLOELSLUNJOSLEISUNTUTPYNEEKZNDLOCKMAWQKMCULALPWZQUKTHOVKU`); the 8 shuffles tested score −6.781 to −6.434 (p 0.67). K1–K3 English scores about −4.4. Nothing to read.

## Reading
- The reason is case 245's, with more room: the crib seats do not sort into key classes that agree with each other, even with a ±w margin, more often than a shuffled text's seats do. Where the cribs could catch such a key (short p, narrow w) it needs from 1 to 14 exceptions out of 24, which empties the hypothesis for Quagmire I / II / IV with the four Kryptos-sculpture alphabets.
- Where the bound goes empty (long p or w 3) shuffled texts fit as well as K4. That is the crib-testability limit (24 seats against p classes of window 2w + 1), not a lead.
- Combined with case 245 and cycle 206, a short-period additive key with a small tremor is excluded for 14 alphabet pairs within the stated bank (the 12 here plus A–Z and KRYPTOS with themselves), with the scope below still open.
- Labels: `EXACT-EXCL` (A, bound per cell as tabled, within the model); `INSUFFICIENT-DISCRIMINATION` (A, cells with M = 24: 1,909 of 4,992); `NO-SIGNAL` (A statistical, D); E descriptive.

## Scope (what is not covered)
Frames outside the 165,065-row bank and its inverses. Keyword alphabets other than the four above (a mixed alphabet has 26! forms; a keyword-free bound for arbitrary alphabets is I-508). PA / AB with themselves (Quagmire III on those alphabets: not run). Exceptions off the cribs are invisible by construction. The statistical part saw only 10 % of the frames, so a signal confined to frames outside the subset would not show there; the exact bound used all of them. A cipher alphabet shifted by a key letter is covered (the key is free per class). Gromark and Trifid, which the news check also saw listed as partly tested elsewhere, are not additive periodic keys and are not covered here (I-510).

## Deviations (declared)
- **Prereg wording:** PREREG263 says the regression gate covers 416 cells; the true count is 832 (2 pairs × 2 signs × 2 orders × 26 × 4), and the code computes it. The frozen file was not edited (its sha is in HASHES263); the gate passed 832 / 832.
- **p-value convention:** while writing the part D code I found that `pn260.py` divides the nulls' tail counts by 10,000 but K4's by 10,001, which matters only when K4's min-p sits at the floor. `pn263.py` uses (1 + #≥)/10,001 for both (declared in PREREG263). Recomputing case 245's part D with the consistent convention gives family p **0.549** instead of 0.537 (K4's min-p 0.0078 is unchanged); the label `NO-SIGNAL` (direct) stands.
- **Smoke** ran the registered path on a random text (`SMOKE263=1`, I-493) and caught an int64 in the summary dict before the real run: fixed in the tool before PREREG263 was committed.
- The 10 % subset and 40 nulls are a declared reduction of the case 245 design (full bank, 20 nulls).

## Run
`setsid timeout 600 ./run263.sh OUTDIR` in its own process group: 4 min 18 s wall. Reduced CI: `bash ci/recipes/c263.sh` (~15 s, no support bank: K4's 4,992 direct loads, their brute-force recount, the same-alphabet regression on the identity frame and part D in full; byte-identical to `data/cycle263/ci263_ref.txt`).
