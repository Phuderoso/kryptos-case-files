# PREREG269 — Fold-partner key (Best's fold made invertible): exact crib census on a 98-cell fold grid (cycle 269, new family, I-422)

Written and committed **before** any K4 statistic of this cycle except the declared slips below. Frozen code in this commit:
`fold269.c`, `mk269.py`, `run269.py`, `recount269.py` (sha256 in `data/cycle269/SHA256SUMS` later).

## Declared slips (honesty block)
- **K4 totals seen twice before this commit.** While smoke-testing the C kernel I passed K4's own letters as the "TEST" text (once to `fold269 run`,
  once through `run269.py` before it had a `SKIP_K4` switch). I read only the `SUM` / `HIST` lines: **K4: strict 0, one-wrong 0, max 8 of 24
  crib letters over the determined configurations; bijective tables S1 0 / S2 0 / S3a 624 / S3b 624 of 624.** I did not read the per-cell table, the best
  quadgram scores or any decryption. The strict / one-wrong exact result is therefore **not blind**; what stays blind are the per-cell counts, the
  quadgram statistics (Part H) and the comparison with the 20 nulls. The C kernel was edited once after the first look (the S2 bijectivity test;
  it changes only the `bij_tables` field, not a single census count) and `mk269.py` (plants) was fixed; nothing in the census counting changed.
- **Smoke** (not K4): `mk269.py plants` with smoke seed **7** (not a registered seed, outside the house stream) and `mk269.py nulls` with 0 nulls;
  the 26 smoke plants were run through `fold269` (25/26 recovered; the miss was a bug of the plant generator at single cells inside a crib, fixed;
  then 26/26) and `recount269.py` on a plant (300 configs, 0 mismatches). Timing: one full census of the family ≈ 0.4 s on 8 threads.

## Why this item
Cycle 269 had to be a family not yet in the case files (266 was the last new family; 267, 267b and 268 were corrections / tooling). I-422 was queued
since case 232 A1 and `grep -rniE "fold|Best"` over `case-file/`, `IDEAS.md` and the journal finds it only as queued (case 232 tested Best's grid
as a *transposition* layer with periodic keys, A2, and showed the sum protocol itself is many-to-one; I-422 is the invertible variant and was never run).
It was chosen over I-403, I-336, I-418 / I-419, I-431 and I-444 because it is the one fully specified by an earlier case, needs no outside text source
and has a sharp exact test.

## Model (frozen)
- **Grids** (98 = 97 letters + 1 null slot): 14×7, 7×14, 2×49, 49×2 (97 is prime, so no 97-cell grid but 1×97). **Paths** (6): row-major; row-serpentine
  starting L→R; row-serpentine starting R→L; column-major; column-serpentine starting down; starting up. **Null slot** n at every path position 0..97
  (letter i sits at path index i if i < n, else i + 1). **Fold**: H (row r ↔ R−1−r, same column), V (column c ↔ C−1−c), HV (both = half turn).
  Partner of a cell = the letter on the mirror cell; **null partner or self-mirrored cell** (middle row / column) = key index 0 (a constant shift).
  Raw grids 4 × 6 × 3 × 98 = 7,056 per orientation; **duplicates removed by identical pair list**: 791 symmetric units, 2,792 ordered units
  (the code prints both counts).
- **Cipher** c = f(p, k) over index spaces: V: xp + xk + d; B: xk − xp + d; VB: xp − xk + d (mod 26), with xp / xk / xc in the plain / key / cipher alphabet,
  each **A–Z or KRYPTOS-keyed (KA = KRYPTOS + remaining letters)** (8 alphabet triples) and offset constant d = 0..25: **624 tables per source**.
- **Key sources:** **S1** key = partner **plaintext** (both cells); **S2** key = partner **ciphertext** (both cells, self-referential, decrypted as
  p_i = f⁻¹(c_i, c_j)); **S3a** (I-422 as written: c_top = p_top + p_bottom, c_bottom = p_bottom + c_top) first cell keyed by the second's plaintext,
  second keyed by the first's ciphertext; **S3b** first keyed by the second's ciphertext, second by the first's plaintext. "First" = lower text index
  (orientation 0) or lower grid cell r·C + c (orientation 1); orientation matters only for S3. Total configurations: 791 × 2 × 624 + 2,792 × 2 × 624 =
  **4,471,584 per text**.
- **Exact test.** The ciphertext is known, so every pair relation PRE[c_first][c_second] = {(p_first, p_second)} is a table. A pair with an empty list
  is infeasible for **any** plaintext (crib-free). Otherwise the pair's best preimage costs 0..2 crib mismatches. **Strict** = every pair feasible and
  0 mismatches over the 24 crib letters (EASTNORTHEAST 0-based 21..33, BERLINCLOCK 63..73); **one-wrong** = ≤ 1 mismatch. When every pair has a
  unique preimage the config is **determined** and the full 97-letter text is scored (mean ln quadgram over 94 quadgrams, house table `qg.bin`
  sha256 4a02ba4e…9f69). This test does not need the partner to be a crib cell (the partner's letter comes from the ciphertext); the number of crib–crib pairs
  matters only for non-injective tables (S1 / S2) and is not the limiting factor.
- **Validity of the cipher.** A scheme is a usable cipher only if its pair map is a bijection of the 26² letter pairs; the code reports how many of the 624
  tables are bijective per source (seen in the slip: S3a and S3b all, **S1 and S2 none**). S1 / S2 are still run (exact, crib-free infeasibility) and labelled
  "not a cipher" when 0 tables are bijective.

## Registered statistics, gates and labels
- **Exact:** counts of strict and one-wrong configurations for K4, per (source, fold, grid) cell (48 cells), plus feasible-free and determined counts.
  K4 strict = 0 in a cell → `EXACT-EXCL` for the frozen model class in that cell, **only if gate S passes**; K4 strict > 0 → read every hit
  (full decryption, quadgram, coherent English?) → candidate analysis; **"solution" only for full coherent English with both cribs at the official positions**.
- **Gate S (sensitivity):** 26 plants (seed **209951**; 7 S1, 6 S2, 6 S3a, 6 S3b in the order P00.. by `pid mod 4`; random grid, path, fold, null slot, orientation,
  cipher, alphabet triple, d; plaintext = English from `carter1.txt[30000:]` with both cribs at the official positions; S2 plants are built by choosing ciphertext
  pairs consistent with the cribs, because S2 cannot encrypt arbitrary text; P20–P25 carry **one wrong crib letter**). Need **all 20 strict plants recovered**
  (planted configuration present among the strict hits, pair list equal) and **≥ 5 / 6 one-wrong plants** among the ≤ 1 hits. Descriptive: number of hits per plant
  (equivalence classes of null slots) and whether the best-quadgram determined configuration is a hit.
- **Gate F (false alarm):** 20 shuffled-K4 nulls, seeds **209952–209971** (`random.Random(seed).shuffle` of K4's letters). Need strict = 0 in all 20 (chance level
  per config 26⁻²⁴ ≈ 1.4e−34 × 4.5e6 configs ≈ 1e−27 per text). Any null strict hit is a gate failure → labelled `INSUFFICIENT-DISCRIMINATION`.
- **Gate T (code):** `recount269.py` (pure Python, brute-force preimages, shares no table code with the C kernel): **3,000 random configurations** (seed **209972**) on K4,
  on NULL1 and on plant P00: 0 mismatches in feasible / mismatches / determined.
- **Part H (heuristic, determined configs only):** per text the maximum crib matches (24 − mismatches) and the maximum full-text quadgram score over all determined
  configurations. K4's rank among K4 + 20 nulls: p = (1 + #nulls ≥ K4) / 21 for each statistic. **Threshold T\* = −4.60** (house value: planted English −4.04 … −4.21,
  shuffles −5.07 … −5.21). K4 max Q ≥ T\* or any strict hit → **CANDIDATE** (read the text). Otherwise p > 0.05 on both statistics → `NO-SIGNAL`;
  p ≤ 0.05 → flag, read the top 5, descriptive only (21 texts, two statistics: no claim).
- **Labels:** exact cells `EXACT-EXCL` (gates S, F, T pass); S1 / S2 additionally "not a valid cipher" (0 bijective tables); Part H `NO-SIGNAL`;
  any cell with feasible-free but non-determined K4 configs that are not excluded by the cribs → `INSUFFICIENT-DISCRIMINATION` for that cell (reported separately).
- **Not covered (blind spots, stated in the case file):** other grids and folds (diagonal folds, folds not at the midpoint, several folds), key = partner letter plus a
  position-dependent offset schedule, three-alphabet mixes beyond A–Z / KA, two or more nulls, K4 read through a transposition before the fold (case 232 covered the grid as a
  transposition layer with periodic keys), the fold applied to the ciphertext carved order of K3-style routes.
- **Budget:** one census ≈ 0.4 s; 47 texts + recount ≈ 1 minute. No heavy compute.
