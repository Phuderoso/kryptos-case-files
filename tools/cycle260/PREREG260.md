# PREREG260 — Periodic key ⊕ near-identity key on the crib seats (cycle 260, new family, I-476)

Written and committed **before** `pn260.py run` is ever executed. The tool has only been run in `smoke` mode (seed 209894: random texts, plants, scalar-vs-C recount; K4 is never scored). The only K4 numbers quoted are published ones (case 242: near-identity keys `EXACT-EXCL` with ≤ 9 seat exceptions at w 2 behind the 330,131 frames; direct load 11 of 24 at w 2, A–Z).

## Why this item
Case 242 closed the pure near-identity layer and left one mechanism named for the load: the shadow of a **short-period additive key under another layer**. Pointer I-488 assigns 260 to I-476. No case file tests the combination as a family: cycles 10 / 12 exclude a pure periodic key exactly (w 0), case 242 excludes a pure near-identity key (p 1, k 0). Here the key is K[i mod p] + n_i with a free periodic part and a near-identity part, directly and behind the bank. Alternatives set aside: I-336, I-387, I-418, I-419, I-431, I-444 (pointer order; I-476 preferred).

## Model PNI(alph, sign, order, p, w)
- c = X[(Xi[pt_i] + K[idx(i)] + n_i) mod 26] (**V**: Vigenère A–Z / Quagmire III on KA; variant Beaufort is K, n → −K, −n with the same symmetric window, so covered) or Xi[c] = (K[idx(i)] + n_i − Xi[pt_i]) mod 26 (**B**: Beaufort proper).
- K: period p 1–26, free letters (any keyword included). n_i: |n_i| ≤ w (w 0–3) except at e "exception" seats.
- idx(i) = i mod p (**PT order**: substitution, then transposition) or S[i] mod p (**carved order**: transposition, then substitution).
- Frames S: identity + 165,065 bank rows (`perms97.bin`, sha 004ffc24…) + their inverses = 330,131; PT position i is carved at S[i].
- Seat offset d_j = Xi[c] − Xi[pt] (V) or Xi[c] + Xi[pt] (B) at the 24 crib seats (EASTNORTHEAST 22–34, BERLINCLOCK 64–74, 1-indexed). **Load** = Σ over key classes of the largest number of that class's seats inside one circular window of width 2w + 1. At w 0 this is the pure periodic consistency count.
- 832 cells = 2 alph × 2 sign × 2 order × 26 p × 4 w.

## Parts and rules (frozen)
- **Gates (all must pass, else the run is untrusted and no label is given):** P = 12 plants (seed 209893; 6 exact, 6 with one wrong crib letter; random alph / sign / order, p 1–13, w 0–3, e 0–3 exceptions, two on the identity frame): round trip, planted-frame load ≥ 24 − e − err, max over 20,000 random frames plus the planted frame ≥ that, Python brute-force recount = C. **R** = independent recount (brute force over k, plain Python, no shared code with the C kernel) of K4's load at its argmax frame in all 832 cells.
- **A exact:** K4's max load M per cell over all 330,131 frames → **`EXACT-EXCL`** of every PNI key in that cell with **e ≤ 23 − M** exceptions on the 24 seats (within the model: the stated tableaux, signs, orders, periods, windows and frames; a cell with M = 24 excludes nothing and is reported as such).
- **A statistical:** K4 + 20 shuffles of K4's 97 letters (seed 209892) through the same frames. Per cell, leave-one-out z of each text against the other 20 (sd floor 0.5; cells where all 21 agree dropped). Family statistics T = mean z, Zmax = max z; p = rank of K4 among the 21 (resolution 1/21). **Label:** p_T ≤ 0.05 and p_Z ≤ 0.05 → `SIGNAL-CANDIDATE` (a lead to audit, not a solution); both > 0.05 → `NO-SIGNAL`; mixed → `INSUFFICIENT-DISCRIMINATION`.
- **D direct (identity frame):** K4 vs 10,000 shuffles (seed 209895), per-cell upper-tail p; family p = share of shuffles whose own min-p is ≤ K4's min-p. **Label:** family p ≤ 0.05 → `SIGNAL-CANDIDATE`, else `NO-SIGNAL` (direct).
- **E English (descriptive):** for every text, at its argmax frame in each cell with p ≤ 13 and w 0–1, set n = 0, take the best per-class key, decrypt all 97 letters and score the 73 non-crib letters with quadgrams (log10 per quadgram); report K4's best against the 20 nulls. Any K4 decrypt above −5.0 is read by eye. Only a full coherent 97-letter English text with both cribs in place counts as a solution.
- Discrimination note (declared): a shuffled text already reaches loads of 21 at p 8, w 2 somewhere in the bank (smoke), so for large p and w the exact bound becomes weak; the case file reports where the bound bites (e ≥ 3) and where it does not.

## Budget, seeds
`setsid timeout 600 ./run260.sh OUTDIR`, OMP 6 threads; smoke measured 14.6 s per full scan (both tableaux), so ~6 min wall. Seeds 209892 (A null), 209893 (plants), 209894 (smoke), 209895 (D null). Next free seed **209896**.
