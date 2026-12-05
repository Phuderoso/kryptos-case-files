# Case 245 — A short-period key with a near-identity tremor on top, directly and behind the bank (cycle 260)

**Slot:** new family. Idea **I-476** (tested here); new **I-489–I-494**. Pointer I-488 assigned 260 to I-476.
Pre-registered as [PREREG260](../tools/cycle260/PREREG260.md) (local commit 903b705, 2026-12-04 20:28:36 MST, before `pn260.py run` ever read K4). Base: origin/main **53dbf06** (cycle 259 published, same sha as the local commit). Code: [`tools/cycle260/`](../tools/cycle260/) (`pn260.py`, `pn260.c`, `run260.sh`, `smoke260.txt`, `HASHES260.txt`, post-run `summ260.py`); raw results: [`data/cycle260/`](../data/cycle260/).
**Verdict: no solution. A (exact): a key made of a periodic part (period p, free letters) plus a near-identity part (|n| ≤ w) cannot be behind K4, directly or behind any of the 330,131 bank frames, on the A–Z or KRYPTOS tableau, Vigenère / variant or Beaufort proper, key in PT or carved order, unless it breaks the window on more than 23 − M of the 24 crib seats, where M is K4's best load in that cell. At p ≤ 7 that means at least 10 exceptions at w 0, 4 at w 1, 3 at w 2 and 1 at w 3 (worst case over periods 1–7 and the 8 tableau / sign / order combinations; at p 1 it is 16 / 10 / 8 / 5) → `EXACT-EXCL` under those assumptions. The bound goes empty (K4 reaches 24 of 24 somewhere in the bank, and so do shuffled texts) from p 22 at w 0, p 16 at w 1, p 12 at w 2, p 8 at w 3 → `INSUFFICIENT-DISCRIMINATION` there. Statistically K4 is an ordinary shuffle (family p 0.48 / 0.33 against 20 shuffles behind the bank; direct p 0.54 against 10,000) → `NO-SIGNAL`. The best periodic-key decrypt reads like noise (−6.81 per quadgram, nulls −6.87 to −6.61).** Case 242's load is not the shadow of a short-period key with a little jitter on top.

## Why this item
Case 242 ruled out a near-identity key as the source of the crib-seat load (11 of 24 seats within ±2 of home, A–Z) and left one mechanism with a name: a short-period additive key under another layer. Pure periodic keys are excluded exactly (cycles 10 / 12 directly; behind the bank to p ≤ 20 in cycle 41), but only with zero exceptions. A pure near-identity key is the case p = 1, k = 0. The mixture, periodic part plus a small tremor, sits between the two, and no case file tests it as a family.

## The test (as frozen)
Model PNI(alph, sign, order, p, w): c = X[(Xi[pt_i] + K[idx(i)] + n_i) mod 26] (**V**, Vigenère A–Z / Quagmire III on KA; variant Beaufort is the same with K, n → −K, −n) or Xi[c] = K[idx(i)] + n_i − Xi[pt_i] (**B**, Beaufort proper). K has period p 1–26 and free letters; n_i is near identity (|n_i| ≤ w, w 0–3) except at e exception seats. idx(i) = i mod p (key in PT order: substitution first) or S[i] mod p (carved order: transposition first). Frames: identity + 165,065 bank rows (`perms97.bin`, sha 004ffc24…) + their inverses; PT position i is carved at S[i]. 832 cells.
- **Load** of a frame = Σ over key classes of the most crib seats of that class inside one window of width 2w + 1 (circular). A true PNI configuration with e exceptions has load ≥ 24 − e at its own frame, so K4's maximum M excludes e ≤ 23 − M. At w 0 the load is the pure periodic consistency count.
- **Gates:** 12 plants (209893; 6 with one wrong crib letter; two on the identity frame), RT, planted load ≥ need, scalar recount. **R:** K4's load at its argmax frame recounted in all 832 cells by a separate brute-force Python routine (loop over k rather than over anchor seats; no code shared with the C kernel).
- **A statistical:** K4 + 20 shuffles of its 97 letters (209892) through the same frames; per cell a leave-one-out z; family statistics T (mean z) and Zmax, p by rank among 21.
- **D direct:** identity frame only, 10,000 shuffles (209895), per-cell p, min-p family correction.
- **E (descriptive):** periodic-key decrypt (n = 0) at each text's argmax frame, p ≤ 13, w 0–1, quadgrams on the 73 non-crib letters.

## Results
Gates: **plants 12 / 12** (each planted load ≥ need; one-error plants included), **recount 832 / 832**. Wall 5 min 28 s (20:28:39–20:34:07 MST, OMP 6 threads).

**Part A, exact bound** (K4's best load M over all 330,131 frames, maximum over the 8 tableau / sign / order combinations; exceptions excluded e ≤ 23 − M; shuffled-null maximum in brackets)

| p | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 13 | first p with M = 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w 0 | 8 [10] → **15** | 11 [11] → 12 | 11 [13] → 12 | 12 [13] → 11 | 12 [13] → 11 | 14 [15] → 9 | 14 [16] → 9 | 16 [16] → 7 | 16 [17] → 7 | 19 [19] → 4 | 18 [20] → 5 | 22 (nulls 20) |
| w 1 | 14 [14] → **9** | 15 [16] → 8 | 15 [17] → 8 | 17 [17] → 6 | 18 [19] → 5 | 18 [19] → 5 | 20 [20] → 3 | 20 [21] → 3 | 21 [21] → 2 | 22 [23] → 1 | 23 [23] → 0 | 16 (nulls 15) |
| w 2 | 16 [18] → **7** | 18 [18] → 5 | 19 [21] → 4 | 19 [21] → 4 | 20 [22] → 3 | 21 [22] → 2 | 21 [22] → 2 | 22 [23] → 1 | 23 [24] → 0 | 24 [24] → — | 24 [24] → — | 12 (nulls 9) |
| w 3 | 19 [21] → **4** | 20 [22] → 3 | 21 [22] → 2 | 22 [23] → 1 | 22 [23] → 1 | 23 [23] → 0 | 23 [24] → 0 | 24 [24] → — | 24 → — | 24 → — | 24 → — | 8 (nulls 7) |

- p 1 is a constant key plus tremor; at w 2 the best frame holds 16 of 24 seats (case 242, with k fixed at 0, found 14). Every K4 maximum lies inside or below the shuffled range: in 8 of 832 cells K4 tops all 20 shuffles (largest margin 2: KA-V-carved p 12 w 0, 19 vs 17), in 1 it falls below all of them. Per-cell table in `run260.log` and `summary260.json`.
- w 0 is a regression check against older work: no pure periodic key fits all 24 seats behind any frame up to p 21 (cycle 41 had p ≤ 20); from p 22 a full fit exists somewhere in the bank, as it does for shuffled texts from p 20. The cribs cannot test that range.

**Part A, statistical:** 565 informative cells. T: K4 0.001, nulls −0.125 to 0.099, **p 0.476**; Zmax: K4 4.20, nulls 2.79–5.50, **p 0.333** → **`NO-SIGNAL`**.

**Part D, direct:** K4's smallest per-cell p is 0.0078 (AZ-B-PT p 13 w 0, load 16); 20 of 832 cells below 0.05; family **p 0.537** → **`NO-SIGNAL`** (direct). The constant-key cells (p 1, w 2) sit at p 0.046–0.047 on A–Z (load 11, case 238's number again, now with k free) and are not special once the family is counted.

**Part E (descriptive):** K4's best decrypt scores −6.810 per quadgram (AZ-B-carved p 11 w 0, frame 3536: `LYZHSAPPGAWNYGWRTVYROWASTJORQHEGPQHNOTIBLFFNDLOLCUCXVDNGERICRNGBERLIXCLOCMYOOPEKEFGNLDUAWXNDNSZSN`); the 20 shuffles score −6.873 to −6.612 (p 0.62). K1–K3 English scores about −4.4. Nothing to read.

## Reading
- The periodic-plus-tremor key fails for the same reason both of its parts failed alone: the crib seats do not sort into classes that agree with each other, even with a ±2 margin, more often than a shuffled text's seats do. Where the cribs could have caught such a key (short p, small w) it needs between 1 and 16 exceptions out of 24 (more the shorter the period and the narrower the window), so most of its "near" structure would have to be missing. That empties the hypothesis.
- Where the bound goes empty (long p or w 3), shuffled texts fit as well as K4. That is the crib-testability limit (24 seats against p classes of window 2w + 1), not a lead.
- Case 242 left two explanations for the load: chance, or the shadow of a short-period additive key under another layer. Within this bank and these tableaux, the second one now has an exact bound, and the statistic does not prefer it. The load reads as chance plus case 240's post hoc family.
- Labels: `EXACT-EXCL` (A, bound per cell as tabled, within the model); `INSUFFICIENT-DISCRIMINATION` (A, cells where M = 24: 322 for K4, 386 for the null maximum); `NO-SIGNAL` (A statistical, D); E descriptive.

## Scope (what is not covered)
Frames outside the 165,065-row bank and its inverses. Two different keyed alphabets (Quagmire I / II / IV) and keyword alphabets other than KRYPTOS. Exceptions off the cribs are invisible by construction (the test only sees the 24 seats). A tremor added to the plaintext instead of the key is the same model up to sign, so it is covered by the symmetric window.

## Deviations (declared)
- **Summary file:** `pn260.py run` printed every result line to `run260.log` and then stopped at `json.dump` (a numpy int64 in the summary dict), so `run260.sh` never wrote its last wall line. The box path in the traceback of `time260.txt` was replaced by `<repo>/`. No number was lost. `summary260.json` was rebuilt from the log by `summ260.py` (post-run, hashed in HASHES260); the registered tool is unchanged. `wall260.txt` carries a note and the wall time comes from `time260.txt` (5 min 28 s).
- Plants check bank maxima over 20,000 random frames plus the planted frame, not over all 330,131 (frozen in PREREG260; the exactness requirement is the planted load).

## Run
`setsid timeout 600 ./run260.sh OUTDIR` in its own process group: 5 min 28 s wall. Reduced CI: `bash ci/recipes/c260.sh` (~5 s, no support bank: K4's 832 direct loads, their brute-force recount and part D in full; byte-identical to `data/cycle260/ci260_ref.txt`).
