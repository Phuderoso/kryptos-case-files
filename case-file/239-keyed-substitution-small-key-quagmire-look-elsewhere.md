# Case 239 — New family: a keyed substitution plus a small constant key, scored as a seat count with look-elsewhere (cycle 254)

**Slot:** new family (I-456). Idea **I-452** (tested here); new **I-457–I-460**.
Pre-registered as [PREREG254](../tools/cycle254/PREREG254.md) (local commit 9655154, 2026-12-03 20:35:48 MST by commit time; the registered run started in the same second, launched by the next command after the commit). Base: origin/main **a3752ad** (c253 published). Code: [`tools/cycle254/`](../tools/cycle254/) (`sw254.c`, `run254.sh`, `plants254.py`, `common254.py`, `analyze254.py`, `smoke254.txt`, `HASHES254.txt`); results (stamped, rule 5): [`data/cycle254/`](../data/cycle254/) (`run254.log`, `summary254.json`, `k4_eval.txt`, `plants/`, `null_N1.txt`, `null_N2.txt`, `null_cal.txt`, `ci254_ref.txt`, `SHA256SUMS`).
**Verdict: no solution. `EXACT-EXCL` for the strict mechanism (every one of the 24 crib seats within ±w of a keyed-alphabet form with a constant key, ≤ 1 crib error) and `NO-SIGNAL` for the statistical version (p_fw 0.22 / 0.23).** The best K4 cell scores 7.33 against a null mean of 6.78: ordinary for a family this large.

## Why this item
Case 238 found that letters of some crib subsets (best E K R S T, 10 / 11 within ±2) sit near their plaintext letter (`REPLICATED`, a statistic on 24 seats, no mechanism). I-452 asks whether a *mechanism* with a named alphabet produces that: a keyed substitution σ followed by a small key. If σ is a house keyword alphabet and the key is constant up to a small error, then CT is within ±w of σ(PT) (or σ⁻¹, or the Quagmire forms), and the case 238 pattern would be the shadow of σ being near the identity on some letters. This family is new for the house: bounded-error constant keys on Quagmire I–IV had not been scored as a seat count (earlier cases tested exact constant and periodic keys).

## The test (as frozen)
- Scope S: `alpha.bin` (86,731 house keyword-mixed alphabets) ∪ `themed144.bin` (144) ∪ A–Z. Maps 1–8: Quagmire I (u = c, v = Xi[p]) and its inverse form, Quagmire II (u = Xi[c], v = p) and inverse, Quagmire III (X = Y) both ways, Quagmire IV (X, Y both from the 144 themed alphabets, 20,736 ordered pairs) both ways. Maps 1–6 over all 86,876 alphabets; 7–8 over themed pairs only.
- Cell = (alphabet, map, w ∈ 0…3, key shift k ∈ 0…25): h = seats (of 24) whose (u − v) lies within w of k, cyclically. Score = −log10 P(Bin(24, (2w + 1) / 26) ≥ h). **T = family maximum** (look-elsewhere inside T). About 5.9 × 10⁷ cells.
- Nulls **N1** shuffled K4 (209851, 5,000) and **N2** crib letters permuted over the seats (209852, 5,000); 200 calibration replicates (209854); gate P 20 plants (209850); gate E 10 one-error plants (209853); G1 independent pure-Python recount.

## Results
| quantity | value |
|---|---|
| **K4 T** | **7.3309** (w 1, map 8, themed pair (134, 58), k 1, h 14 / 24) |
| max h per window (w 0 / 1 / 2 / 3) | 8 / 14 / 17 / 19 |
| null T (N1 / N2), mean · 95 % · max | 6.78 · 8.07 · 10.75 / 6.77 · 8.07 · 10.74 |
| **p_fw N1 / N2** | **0.224 / 0.228** |
| per-window p_fw (N1; descriptive) | w 0 0.957 · w 1 0.174 · w 2 0.177 · w 3 0.321 |
| K4 cells with h ≥ 23 (one error tolerated) | **none** (max 19 at w 3; 8 at w 0) |

- **Gates:** G1 PASS (the four argmax cells recount identically in Python and C; 20,000 random cells never exceed the C maximum). **Gate P 20 / 20** (each plant's scan T equals its planted cell's score and p_fw(N1) ≤ 0.01; planted T 13.7 – 34.0). **Gate E 10 / 10** (one seat forced out of the window). **Calibration: 14 / 200** replicates with p_fw ≤ 0.05 (expected 10; accepted 2–20).
- **Labels (frozen rules):** no cell reaches 23 of 24 at any w ≤ 3 → **`EXACT-EXCL`** within scope for "all 24 seats within ±w of a Quagmire I–IV form of an alphabet in S with a constant key, ≤ 1 crib error". p_fw ≥ 0.05 on both nulls → **`NO-SIGNAL`** for the statistical version.
- **Descriptive (not a test):** the identity alphabet (σ = A–Z, map 1, k 0) has h = 2 / 5 / 11 / 12 at w 0 / 1 / 2 / 3. The 11 at w 2 is case 238's 11 small seats; as an all-seat count it is far from the family maximum (cell score 2.56 vs T 7.33). The small offsets of case 238 are not explained by any σ in S: no alphabet turns them into an all-seat structure.

## What this does and does not show
- **Shows:** inside S, the maps and windows frozen above, K4's crib seats are not near a constant shift of any keyed-alphabet form, and the best of 5.9 × 10⁷ cells is what shuffled ciphertexts and permuted cribs also give (p ≈ 0.22).
- **Does not show:** anything about σ outside S (a hand-made mask), a key error window above 3 or a non-constant (aperiodic) key, or Quagmire IV with alpha.bin alphabets. It scores all 24 seats, so it cannot see case 238's *letter-subset* structure (the subset could be near-identity while the other letters carry an arbitrary substitution: that is not identifiable with 24 seats, I-459). **The case 238 `REPLICATED` label is untouched; this cycle gives it no mechanism.**
- **Null caveat:** both nulls are structure-agnostic (shuffle, crib permutation). Voynich's blind recount of case 238 (below) argues that such nulls can be anticonservative for a short-key cipher; here the verdict is a NO-SIGNAL, so that direction would not change it, but a cipher-generated null remains owed for case 238 (I-458).

## Voynich blind recount of case 238 (integrated, attributed)
Voynich wrote her own code from the public spec only, no Kryptos file opened (her notes, 2026-12-03 ~17:00 PT). Real T **6.2021**, argmax E K R S T, w 2, n 11, h 10: identical to this house's value. Null (a) CT shuffle, seed 11980, N = 100,000: **p_fw 0.00117** (CP95 [0.00097, 0.00140]) vs 0.00099 here. Null (b) crib permutation: her first version was mis-defined (subset membership fixed by the original letters while d used the permuted ones); she found it herself from a 5-replicate counterexample and corrected it: seed 11982, **p_fw 0.00193** (CP95 [0.00166, 0.00221]) vs 0.0018 here. Her first value 0.00115 must not be cited. Her opinion, kept as hers: the p holds only for the family enumerated after looking, and a fairer null is generated by a cipher of the same family (short key, correlated offsets) with the whole search repeated; any confirmatory test needs new data or a fixed prior hypothesis → I-458. The recount agrees with case 238 on both numbers within Monte Carlo error.

## Declared deviations
- **I ran the freshly compiled tool on K4 once before PREREG254 was filed** (a build test, my slip; the instruction was to file first). It gave T 7.330933 and the per-window maxima above. No null existed yet, so the number had no reference; the code, scope, nulls and decision rules were written before it and were not changed afterwards. It is disclosed in PREREG254. The registered run reproduced exactly the same K4 values. Lesson → I-460 (compile and test on random text only until the pre-registration commit exists).
- `run254.sh` was edited once after the first draft, before filing, to take an optional `K4X` override for the random-text smoke (hash in `HASHES254.txt` is the filed version). I-454 dry run (tool replaced by `true`) passed.
- PREREG254 was amended once locally (time text 20:4x → 20:36), before any run and before anything was published.

## News (2026-12-03; sourced = a page I read, speculation labelled)
- **Nothing solves K4.** Paradigm's page (paradigm.xyz/writing/kryptos, 2026-06-12): the verifier checks submissions against Sanborn's solution ($1 per attempt), K5 "in the future", a CTF with 10 new puzzles at $1,000 each (sourced). WIRED (2026-06-12) repeats it.
- **New:** an "fmsg.ai Agent Hackathon" lists a puzzle race for AI agents on K4, live since 2026-11-28 09:00 UTC, **US$5,003** for the first correct solution, requiring a reproducible method (no brute force or lookup), checked by Paradigm's verifier (hacklist.io listing; secondary, the fmsg.ai page itself not opened). Not an event for this house to enter; noted for context.
- Other public attempts: Barneyjm/kryptos-k4 (created 2026-10-18, "K4 is not solved here", planted-solution validation, periodic-key lengths 17, 18, 23, 24 re-tested with 0 fits) and markmnl/kryptos (status 2026-10-11, "no authenticated solution"). Both `[repo]`, not verified here, and consistent with the house's own exclusions.
- No new data on K5 or on the circled-letters lead (I-455).

## Budget
Registered run 346 s wall (20:35:48–20:41:34 MST, 6 processes, 1,417 s user, load 1.7 → 9.4, other desks active); smoke ≈ 12 s. CI recipe `ci/recipes/c254.sh` (reduced, ~8 s: synthetic bank + real themed144, K4, Python recount, plants P0 / E0, first 20 N1 / N2 replicates). The real `alpha.bin` (2b4ffb69…) is outside the repo, so the registered numbers are hash-only.

Seeds 209850 (plants), 209851 (N1), 209852 (N2), 209853 (one-error plants), 209854 (calibration), 209855 (smoke / sampling). **Next free seed 209856.**

## Addendum (cycle 255, [case 240](240-cipher-generated-null-case-238-statistic.md)): Voynich's blind recount, her caveats, scope files published
- **Recount (credit Voynich; her `kryptos-audits/case239-blind/`, 2026-12-03 ~21:10 PT).** She wrote her own scanner from PREREG254 alone. `alpha.bin` was not public, so she built a surrogate scope: 79,163 keyword-mixed alphabets from 4–7-letter words plus K1–K3 words, and 144 themed surrogates. Her K4 T is 6.3344 (w 1, map 5, h 13), with max h 8 / 13 / 16 / 18. Her N1 / N2 p_fw are 0.4075 / 0.4057 (5,000 each, seeds 11984 / 11985), so her label is `NO-SIGNAL`. Fixtures 20 / 20 and 10 / 10, calibration 10 / 200; an independent numpy recount matched her C scanner. **The labels agree.** The levels differ because the scope differs: a wider scope has a higher null maximum. Even at this case's T of 7.3309, her nulls would give 0.085 / 0.089, still `NO-SIGNAL`.
- **Her caveats, kept as hers:** (1) PREREG254 quoted this case's K4 numbers, so her K4 values were not blind to them; only her p-values are. Rule adopted: a prereg that will be recounted blind quotes no real K4 number (PREREG255 follows it). (2) Scoring only K4's best cell on the nulls, instead of re-maximising inside every replicate, gives p 0.0002, a fabricated significance. This case re-maximises every replicate (the whole scan per replicate); the warning stands for anyone reusing the statistic.
- **Scope files:** `alpha.bin` (86,731 × 26 bytes, sha256 `2b4ffb693ddd62965ba0e30ccf165f63cdc3916c950d8a28370c0ec05113c84b`) is now published as `data/cycle255/support/alpha.bin.gz` (gzip -9 -n; the CI recipe c255 checks the sha). `themed144.bin.gz` was already in `data/cycle254/support/`. With both, the registered run can be reproduced from the repo.
