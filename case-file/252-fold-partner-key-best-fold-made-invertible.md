# Case 252 — The fold-partner key (S. Best's fold made invertible): exact census on 98-cell fold grids (cycle 269)

**Slot:** new family (diversity rule: 266 was the last new family; 267, 267b and 268 were corrections / tooling; pointer I-539). Idea **I-422** (tested here); new **I-541–I-545**.
Pre-registered as [PREREG269](../tools/cycle269/PREREG269.md) (local commit da39dee, 2026-12-10 04:36:52 MST). Base: origin/main **270da54**. One declared slip: K4's *totals* (`SUM` / `HIST` lines only) were seen twice in smoke runs before the commit (see Slips). Code: [`tools/cycle269/`](../tools/cycle269/) (`fold269.c`, `mk269.py`, `run269.py`, `recount269.py`, `cribpairs269.py`), data: [`data/cycle269/`](../data/cycle269/), CI: `ci/recipes/c269.sh`.
**Verdict: no solution.** Over **4,471,584** fold-partner configurations (4 grids × 6 paths × 98 null slots × 3 folds × 4 key sources × V / B / VB × 8 alphabet triples × d, deduplicated by pair list), **K4 has 0 strict and 0 one-wrong-letter fits** (best: 8 of 24 crib letters; 20 shuffled nulls reach 7–9). Plants 26 / 26, nulls 0 / 20, Python recount 9,000 / 9,000. `EXACT-EXCL` for the frozen model class in every source; S1 and S2 are in addition **not ciphers at all** (0 of 624 pair tables bijective). The heuristic step (best full-text quadgram over 3,978,000 decryptions) is `NO-SIGNAL`: K4 −6.9545, 14 of 20 nulls at or above it (p 0.71), far below the house T\* −4.60.

## Why this item
I-422 had been queued since case 232 A1, which showed Best's sum step ("top + bottom") is many-to-one (98 cells → ≤ 56 symbols) and so cannot be run as written. `grep -rniE "fold|Best"` over `case-file/`, `IDEAS.md` and the journal finds the grid only in case 232 (A2: the serpentine grid as a **transposition layer** with periodic keys on four tableaux, 0 / 319,680) and I-422 as *queued, never tested*. This is the invertible neighbour: the key of a cell is a letter of its fold partner. Chosen over I-403, I-336, I-418 / I-419, I-431 and I-444 because it is fully specified by an earlier case, needs no outside text and has a sharp exact test.

## Model (frozen in PREREG269)
- **Grid and fold.** 98 cells = 97 letters + 1 null slot. Shapes 14 × 7, 7 × 14, 2 × 49, 49 × 2 (97 is prime). Six paths (row-major; row-serpentine starting L→R or R→L; column-major; column-serpentine down-first or up-first). The null slot sits at **every** path position 0..97. Fold H (row r ↔ R−1−r), V (column c ↔ C−1−c) or HV (half turn). A cell's partner is the letter on the mirror cell; a null partner or a self-mirrored cell (middle row / column) gets key index 0. After removing duplicate pair lists: **791** unordered and **2,792** ordered units.
- **Cipher.** c = f(p, k): V `xp + xk + d`, B `xk − xp + d`, VB `xp − xk + d` (mod 26), each of the plain / key / cipher alphabets A–Z or KRYPTOS-keyed (8 triples), d = 0..25: 624 tables per source.
- **Key sources.** **S1** partner plaintext (both cells). **S2** partner ciphertext (both cells; decrypted as p = f⁻¹(c, partner's c)). **S3a** = I-422 as written (c_top = p_top + p_bottom, c_bottom = p_bottom + c_top). **S3b** the mirror (top keyed by the bottom's ciphertext, bottom by the top's plaintext). "Top" = lower text index or lower grid cell (two orientations).
- **Exact test.** The ciphertext is public, so for every pair the relation PRE[c₁][c₂] = {(p₁, p₂)} is a 26² table. An empty entry means no plaintext at all can produce that pair (**crib-free exclusion**). Otherwise a pair costs 0–2 crib mismatches. **Strict** = every pair feasible and 0 mismatches over the 24 crib letters (EASTNORTHEAST 21..33, BERLINCLOCK 63..73, 0-based); **one-wrong** = ≤ 1. When every pair has one preimage the configuration is **determined**, and the 97-letter text is scored (mean ln quadgram, house `qg.bin`).
- Unlike I-422 as first written ("exact on crib cells whose partner is also a crib cell"), this test needs **no crib partner**: the partner's letter comes from the ciphertext. [`crib_pairs269.txt`](../data/cycle269/crib_pairs269.txt) shows why that matters: of the 7,056 raw geometries, **1,176 (16.7 %) have 0 crib–crib pairs and 1,488 (21.1 %) fewer than 4**; the plaintext-key test of I-422 would have been NOT TESTABLE on them, and the ciphertext-side test is not.

## Results (K4, every configuration)
| source | configurations | feasible crib-free | determined | strict | one-wrong | bijective tables (of 624) | label |
|---|---|---|---|---|---|---|---|
| S1 partner plaintext | 493,584 | **0** | 0 | 0 | 0 | **0** | `EXACT-EXCL` (and not a cipher) |
| S2 partner ciphertext | 493,584 | 493,584 | 493,584 | **0** | 0 | **0** | `EXACT-EXCL` (not a cipher: decryption is not injective) |
| S3a (I-422 as written) | 1,742,208 | 1,742,208 | 1,742,208 | **0** | 0 | 624 | `EXACT-EXCL` |
| S3b | 1,742,208 | 1,742,208 | 1,742,208 | **0** | 0 | 624 | `EXACT-EXCL` |

Totals: 4,471,584 configurations, 3,978,000 feasible crib-free and determined, **0 strict, 0 one-wrong**.

[`census_K4_269.txt`](../data/cycle269/census_K4_269.txt) has the 48 cells (source × fold × grid). Twenty-two of them show 0 configurations because their unit has the same pair list as a unit already counted under another label (for example 7 × 14 under H equals 14 × 7 under V with the transposed path); they are **covered, not skipped**.
Why S1 and S2 fail structurally: with the partner's *plaintext* as key, the pair map (p₁, p₂) → (c₁, c₂) is symmetric under swapping the cells (Vigenère: c₁ = c₂), so no table is a bijection and most ciphertext pairs have no preimage at all; in all 493,584 S1 configurations at least one of K4's pairs has none. S2 is a function of the ciphertext, so it always "decrypts" but it cannot encrypt arbitrary text (0 of 624 tables injective). These two sources are reported for completeness; the finding that matters for I-422 is S3.

**Part H (heuristic, determined configurations: 3,978,000 decryptions per text).** Histogram of crib matches for K4: 0–8 matches (1,523,758 / 1,468,064 / 707,185 / 219,346 / 50,556 / 7,732 / 1,126 / 183 / 50). Best crib matches: K4 **8**; 20 nulls: nine at 7, ten at 8, one at 9 (11 of 20 ≥ 8; p = 12 / 21 = 0.57). Best full-text quadgram: K4 **−6.9545**; nulls −7.07 … −6.64 (14 of 20 ≥ K4; p = 0.71). T\* −4.60 is never approached. The eight best K4 texts are all S2 and are degenerate (repeated halves such as …HRMFOVECIBDKAJCIBDKAJHRMFOVE…, because S2 mirrors the two cells of a pair); they are not English. → `NO-SIGNAL`.

## Controls and gates
| gate | rule | result |
|---|---|---|
| **S** plants (seed 209951) | all 20 strict plants recovered, ≥ 5 / 6 one-wrong | **26 / 26** (20 / 20 strict, 6 / 6 one-wrong); hits per plant 1–115 (null slots that give the same crib pairs) |
| **F** nulls (209952–209971) | strict 0 in all 20 | **0 / 20** strict and 0 / 20 one-wrong |
| **T** recount | 3,000 random configurations (seed 209972) on K4, NULL1 and P00, pure Python, brute-force preimages | **0 mismatches in 9,000** ([`recount269.txt`](../data/cycle269/recount269.txt)) |

Plants: S1 ×7, S2 ×7 (built from ciphertext pairs consistent with the cribs, since S2 cannot encrypt English), S3a ×6, S3b ×6; P20–P25 carry one wrong crib letter. Plants **P00–P25 have random grid, path, fold, null slot, orientation, cipher, alphabet triple and d**; the planted configuration was among the hits every time, with the same pair list (the independent encryptor in `mk269.py` shares no code with `fold269.c`). Descriptive: for the ten strict S3 plants the best-quadgram determined configuration is a hit in 10 / 10 with scores −4.07 … −4.54 (≥ T\*), and one of the two one-wrong S3 plants reaches T\* (−4.47; the other −4.68). Against K4's −6.95 and the null maximum −6.64, the quadgram step would have seen a real S3 text.

## Crib and English checks
No K4 decryption has more than 8 of 24 crib letters correct, so the cribs are never both present. No coherent 97-letter English, no candidate.

## Slips and declarations
1. **K4 totals seen twice before the PREREG commit.** I passed K4's own letters as the "TEST" text to the new kernel (once directly, once through `run269.py` before it had a `SKIP_K4` switch) and read only the `SUM` / `HIST` lines: strict 0, one-wrong 0, max 8, bijective tables 0 / 0 / 624 / 624 (declared in PREREG269). The exact K4 result is therefore not blind. The per-cell table, the quadgram statistic and the nulls' comparison were first read after the commit. Lesson (again, as in case 249): smoke only on a plant or a random text, never on a variable that can hold K4.
2. **PREREG wording:** it says "7 S1, 6 S2, 6 S3a, 6 S3b" for the plants; the registered `pid mod 4` rule gives **7 / 7 / 6 / 6**. The code is the frozen rule; the sentence was miscounted.
3. **Kernel edits after the first K4 look:** the S2 bijectivity flag (it only changes the `bij_tables` field) and the plant generator (single cells inside a crib: found by the smoke plants, 25 / 26 → 26 / 26). No census count changed.
4. **After the data commit:** `fold269.c` gained a `#ifdef _OPENMP` stub so that the plain-gcc compile step of `ci/run_repro.py` works (census output identical, md5 equal for serial, OpenMP and the registered binary); `tools/test_verdicts_check.py` no longer hard-codes 936 rows / 252 cases (it broke when this case added its rows).
5. No `time` budget problem: one census ≈ 0.4 s, the whole registered run 88 s, the recount ≈ 2.5 min.

## What this excludes and what it doesn't
Excluded (exact, **given** K4 as carved, the cribs at the official positions, and the frozen class): a key that is the fold partner's plaintext or ciphertext (S1 / S2 / S3a / S3b), partner = mirror of the 98-cell grid under H, V or half-turn fold, grids 14 × 7, 7 × 14, 2 × 49, 49 × 2, six paths, the null slot anywhere, V / B / VB, A–Z or KRYPTOS-keyed alphabets in any of the three roles, any constant offset d; with or without one wrong crib letter. This includes Best's own pairing under the I-422 rule for every null slot.
Not tested: other grids (97 is prime; 98 only as above), diagonal or off-centre folds, several folds, partner letters combined with a *periodic* key or an offset schedule, three-alphabet mixes beyond A–Z / KA, two or more nulls, the fold applied after a transposition (case 232 covered the grid as a transposition layer with periodic keys, not this), and key = fold partner *with the key letter of a neighbouring cell* (I-542). Part H is a heuristic search, not a proof.

## Outside news and literature (2026-12-10)
- **Best / Zenodo:** no new record found beyond the v2 read in case 232 (not re-opened).
- **kryptosbot.com** still says 597 experiments, 721.7 B+ configurations, status 2026-09-29, K4 unsolved; Paradigm's verifier and the ten-puzzle CTF unchanged. **fmsg.ai hackathon** (AI agents, started 2026-11-28 09:00 UTC, US$5,003 prize, open until solved, submissions go to Paradigm's verifier) is live. **glthr.com** "Why the W matters" (2026-11-28, updated 2026-12-05): a W-based reading and a disclosure protocol; no solution claimed.
- Semantic Scholar (asta connector): two queries (autokey cryptanalysis; Kryptos K4) both timed out with an MCP error — **not a negative result**; see I-543 for a retry.
- **No solution has been published** as far as these pages show.

## Reproduce
`gcc -O2 -fopenmp -o fold269 tools/cycle269/fold269.c`; `python3 tools/cycle269/mk269.py nulls k4.txt 209952 20`; `python3 tools/cycle269/mk269.py plants k4.txt carter1.txt 209951` (carter1.txt: Gutenberg text, offset 30,000); `K4=k4.txt python3 tools/cycle269/run269.py ./fold269 qg.bin out`; `python3 tools/cycle269/recount269.py ./fold269 <text> 209972 3000`. CI: `ci/recipes/c269.sh` (reduced, ≈ 15 s).

## Addendum 2026-12-10 (cycle 271, CORRECTIONS row 38)
- **"unchanged" was wrong.** The docstring of `ci/check_c269.py` and the cycle 269 entry of `ci/reduced.yaml` call `fold269.c` "unchanged". It was amended after the data commit, in a8a6881 (the `#ifndef _OPENMP` stub of item 4 above; census output identical). The yaml entry now says so; the docstring is left as published because `data/cycle269/SHA256SUMS` hashes that file. No registered number changes.
- **Missing hashes.** `data/cycle269/SHA256SUMS.raw` listed `support/qg.bin` and `support/carter1.txt` as bare paths. Hashes added (qg.bin 4a02ba4e…9f69, the same table as cycles 226, 266 and 270; carter1.txt 05e90d80…2f46), each checked by reproduction: `fold269 run` on NULL1 with that qg.bin gives bestQ −6.9406, as in `run269.log`; `mk269.py plants` with that carter1.txt and seed 209951 rebuilds `tools/cycle269/plants269.tsv` byte for byte.
- **Test.** `tools/test_verdicts_check.py` now has a floor (≥ 947 rows, ≥ 254 cases) and no longer asserts exactly 259 rows in the external Voynich CSV (it grows).
