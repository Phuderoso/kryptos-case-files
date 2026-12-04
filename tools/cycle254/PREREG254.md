# PREREG254 — Cycle 254 (new-family slot): a keyed substitution plus a small constant key, scored with look-elsewhere (I-452)

Filed 2026-12-03 20:36 MST (commit time is authoritative) (UTC−7), **before** the registered run (plants, nulls, K4) of `sw254`. Base: origin/main **a3752ad** (c253 / case 238 published). Case file 239.
Slots (I-456): 253 audit done; **254 new family**; 255 free; 256 audit. Seeds: plants (gate P, 20) **209850**; null N1 **209851**; null N2 **209852**; one-error plants (gate E, 10) **209853**; calibration nulls **209854** (200); smoke / sampling seed **209855**. Next free after this cycle **209856**.

## Why this item
Case 238 (`REPLICATED`, statistic only): letters of some crib subsets (best E K R S T, 10 / 11 at |offset| ≤ 2) sit close to their plaintext letter. That is a fact about 24 seats and names no mechanism. I-452 asks the mechanism question: if a keyed alphabet σ is applied first and a small key second, then CT is near σ(PT) (or σ⁻¹, or the Quagmire forms), and the small offsets in case 238 would be the shadow of σ ≈ identity on those letters. This family is new for the house: constant-key (±w) Quagmire I–IV over the house alphabets was never scored as a *count of seats within a window*; earlier cases tested exact constant keys and periodic keys (cases 10, 12, 33, 228 / 242), not a bounded-noise key.

## Disclosed before filing (nothing hidden)
1. **One K4 evaluation happened before this file** (my slip: I ran the freshly compiled tool on K4 as a build test before filing). Output, for the record: T 7.330933; per window max h 8 / 14 / 17 / 19 (w 0 / 1 / 2 / 3); best cell w 1, map 8, h 14. No null had been run, so I had no reference for what that means. Nothing in the statistic, scope, nulls or decision rules below was changed after it; the rules were written in the code before the run. Treat K4's value as seen, the nulls and p-values as unseen.
2. Development smoke on a **random 97-letter text** (not K4), seed 209855 (`smoke254.txt`): scan time 0.14 s; three plants checked through `eval` and `cell`; a 120 / 120 / 40 replicate dry run of the whole wrapper and `analyze254.py` on that random text (gates P 20 / 20, E 10 / 10; calibration gate unevaluable at 40 replicates). Run-time estimate for the registered sizes ≈ 4 min with 6 processes.
3. **I-454 dry run done:** `run254.sh OUT true` (tool replaced by `true`) completed and produced every output file; timing uses bash `time` only.
4. Tools and support, sha256 in `HASHES254.txt` (`alpha.bin` 2b4ffb69… and `themed144.bin` e0c1b627… are the case 228 / 243 files; alpha.bin is outside the repo). Python 3.13.5, numpy 2.5.5 (not used by the run), gcc 14.2.0, Linux x86_64.

## Model (frozen)
- Scope **S**: `alpha.bin` (86,731 house keyword-mixed alphabets, built from the house word list and K1–K3 words, case 94 / 172 lists) ∪ `themed144.bin` (144 themed alphabets) ∪ the identity A–Z. For an alphabet X: X[i] is the letter at index i, Xi its inverse (index of a letter). Letters A = 0.
- **Maps** (u from the carved letter c, v from the plaintext letter p, at each of the 24 crib seats, EASTNORTHEAST 0-based 21–33 and BERLINCLOCK 63–73): 1 u = c, v = Xi[p] (Quagmire I); 2 u = c, v = X[p]; 3 u = Xi[c], v = p (Quagmire II); 4 u = X[c], v = p; 5 u = Xi[c], v = Xi[p] (Quagmire III); 6 u = X[c], v = X[p]; 7 u = Yi[c], v = Xi[p] (Quagmire IV, X and Y both from themed144, 144² ordered pairs); 8 u = Y[c], v = X[p]. Maps 1–6 over all of S (86,876 alphabets each); maps 7–8 only over themed pairs. (Both directions σ and σ⁻¹ are covered by the pairs 1 / 2, 3 / 4, 5 / 6, 7 / 8.)
- **Cell** = (alphabet or pair, map, window w ∈ {0, 1, 2, 3}, constant key shift k ∈ 0…25). h = number of the 24 seats with cyclic distance of (u − v) from k at most w. Score = −log10 P(Bin(24, (2w + 1) / 26) ≥ h). **T = max over all cells** (the family maximum; look-elsewhere is inside T). w = 0 is exact (Quagmire with a constant key); the "small key" is a constant key plus an error in −w…w.
- Reported also: per window the max h and its argmax cell; per map the max score.

## Controls (frozen)
- **Nulls** (same family, same code): **N1** shuffled K4 ciphertext (all 97 letters permuted; seed 209851, **5,000** replicates); **N2** crib plaintext letters permuted over the 24 seats (CT fixed; seed 209852, 5,000). Replicate r has its own stream, so the split over processes does not matter. p_fw = (1 + #{null T ≥ K4 T − 10⁻⁹}) / (N + 1); the floor is 0.0002.
- **Calibration:** 200 further N1-type replicates (seed 209854) scored against the N1 distribution; the number with p_fw ≤ 0.05 must be in 2…20 (expected 10).
- **Gate P (20 plants, seed 209850, `plants254.py`):** random text with, at all 24 crib seats, a planted (cell) in map (i mod 8) + 1, random σ from S (themed pair for maps 7–8), random k, key error uniform in −w_p…w_p with w_p = i mod 4. A plant passes iff the scan's T ≥ the planted cell's own score − 10⁻⁶ **and** p_fw(N1) ≤ 0.01. **PASS iff ≥ 18 / 20.**
- **Gate E (10 one-error plants, seed 209853):** the same with w_p ∈ {0, 1} and one random seat forced outside the window. Same pass rule; **PASS iff ≥ 9 / 10.**
- **Gate G1 (independent recount):** for each of the 4 windows the argmax cell is recomputed by the pure-Python scorer (`common254.py`, shares nothing with `sw254.c`) and by the C `cell` mode, and 20,000 random cells (seed 209855) must never exceed the C maximum. PASS iff 0 mismatches and 0 exceedances.

## Decision rules (frozen)
- A gate fails → **`INSUFFICIENT-DISCRIMINATION`**, no label for the family.
- Gates pass and K4 has **no cell with h ≥ 23 at any w** (one crib error tolerated) → **`EXACT-EXCL`** for the strict mechanism: carved = σ-form(plain) ± ≤ w, constant k, all 24 crib seats, ≤ 1 crib error, in S × maps 1–8 × w ≤ 3 as defined above (the claim "every seat within ±w", not "most seats").
- Statistical part: p_fw(N1) < 0.05 **and** p_fw(N2) < 0.05 → **`LEAD-STAT`** (a lead on 24 seats; read the argmax cells, no decryption claimed). Otherwise **`NO-SIGNAL`** (p reported). The per-window p-values are descriptive.
- Any K4 cell with h ≥ 23: decrypt all 97 letters through the cell's σ (and the free positions) before anything else; a **solution** needs 97 coherent English letters with both cribs at the official positions and a reproduction. Anything less is a lead or noise.
- Whatever the label: no solution can follow from a 24-seat statistic alone.

## Honesty clause / blind spots
`[speculation]`: no source says the K4 mask is a house keyword-mixed alphabet. Not covered: σ outside S (any other keyed alphabet, e.g. a hand-made mask), a key error window larger than 3 or not constant (aperiodic key), a subset of seats (the case 238 letter-set structure, which this family scores only through all 24 seats), transposition layers, Quagmire IV with alphabets from alpha.bin, X ≠ Y in maps 5–6. `EXACT-EXCL` here says nothing about those.

## Run
`setsid timeout 600 ./run254.sh OUTDIR` (own process group, 6 processes; only that group may be killed); then `python3 analyze254.py OUTDIR alpha.bin themed144.bin sw254`. Outputs: `k4_eval.txt`, `plant_*.txt`, `null_N1.txt`, `null_N2.txt`, `null_cal.txt`, `summary254.json`, `wall254.txt`, `time254.txt`.
