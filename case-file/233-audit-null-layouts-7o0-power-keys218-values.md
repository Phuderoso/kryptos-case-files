# Case 233 — Audit: are my 0/N null gates live? Cell 7:o0 power, case 232's routes vs bank / all.bin, keys218 values, Z26 twins, the S18 blind check (cycle 247)

**Slot:** audit (I-424). Items **Voynich C135** (null-layout check), **I-424** (more plants at 7:o0; case 232's read-offs vs bank / all.bin), **I-394** (keys218 part), **I-412**, the **S18 blind check** (logged). New **I-425–I-429**.
Pre-registered as [PREREG247](../tools/cycle247/PREREG247.md) (local commit 39b1cb7, 2026-12-01 10:37 MST, before any number below). Base: origin/main **b94885f** (c246 published by Firefly; tree c15d4cb4 = local c246). Code: [`tools/cycle247/`](../tools/cycle247/) (`null247.py`, `partb247.py`, `memb247.py`, `twin247.py`, `val218.py`, `run247.sh`, `sa247fix.c`, `HASHES247.txt`; `ser246.py`, `sa246.c`, `tri245.py` reused unchanged). Results: [`data/cycle247/`](../data/cycle247/) (`summary247.txt` first).
**Verdict: no solution.** The null machinery is live: case 232's 0/12 strict nulls is the expected outcome, and a one-crib version of the same gate gives null counts within 0.05 % of the analytic expectation. **One label changes:** cell 7:o0 of the two-cube Trifid search had 0 of 10 new plants recovered, so it is **NOT TESTABLE**, not NO-SIGNAL (addendum in case 232). A small bug in `sa246.c` (start-string sentinel) was found; it did not touch case 232. keys218's 7,719 key rows are **VERIFIED** by independent code.

## T1 — Voynich C135: an exact 0/N can be a bug
**The lesson (credit Voynich, C135, voynich-case-files 1c18e3a / 1143900 / a57720e, 2026-11-30).** Her first control draft drew the permutation layout once and got 0/200 false alarms in every test. Redrawing it per simulation gave FPR 0.005–0.055. In my design the crib layout (official positions) and the family are fixed on purpose. What must be redrawn per null is the **shuffle of the carved letters**. I checked that three ways.
- **T1a (analytic).** For case 232 Part A, a text with independent uniform letters is expected to give E = **0.0251** strict-crib hits over the 319,680 cells. That makes P(0 hits in 12 nulls) = **0.74**. The published 0/12 is what a working pipeline should show. The 24-seat filter is simply that sharp.
- **T1b (live gate).** Same scan, one crib only, so E ≫ 1. Inputs: K4, the 12 published nulls (209810) and 12 fresh ones (209816). The 24 null texts are distinct anagrams of K4, none equal to K4, with pairwise Hamming distance ≥ 87.

| gate | analytic E | null mean (old / fresh) | range | ratio | K4 (descriptive) |
|---|---|---|---|---|---|
| BERLINCLOCK only | 126,863.1 | 126,921.8 (126,870.6 / 126,973.0) | 126,387 – 127,655 | 1.0005 | 126,881 |
| EASTNORTHEAST only | 97,392.5 | 97,366.2 (97,398.8 / 97,333.7) | 97,039 – 97,711 | 0.9997 | 97,116 |

**PASS** against all registered criteria. The nulls vary and sit on the analytic value, so the scan is not degenerate. K4's one-crib counts are ordinary, but one crib is not a test.
- **T1c (sweep).** `data/` and `tools/` for cycles 2xx contain 1,062 distinct K4-anagram nulls. 49 of them appear in more than one cycle, and every one is a labelled reuse. 40 are case 201's cluster recount of the case 193 / 195 nulls. 8 are cycle 223 re-reading cycle 219's named nulls 2092xx (case 209 regenerating case 205 cells). 1 is case 230's gate T reproducing null 209771. **Unexplained duplicates: 0.** I also read every null generator of cycles 231–246 (`mknull*.py`, `tri245.gen`, `ser246.gen`, `gatet246`, `plant232`). Each null shuffles a fresh `list(K4)`, with its own seed or the next draw of one RNG stream inside the per-null loop. **No frozen-layout bug.**
Scope: this covers the shuffled-ciphertext nulls and case 232's strict gate. The bar-type gates (BSH 0/24, PH36, NC bars) were checked only for null distinctness, not for an analytic FPR (→ I-425).

## T2 — power at cell 7:o0 (I-424)
I added 10 new plants at (p 7, o0) (209817, the generator of case 232), and 12 fresh nulls (209819). `sa246.c` was unchanged: 4 × 40,000 moves, SA base 209818.

| plant | match /97 | | plant | match /97 |
|---|---|---|---|---|
| PC00 | 30 | | PC05 | 32 |
| PC01 | 31 | | PC06 | 40 |
| PC02 | 32 | | PC07 | 25 |
| PC03 | 37 | | PC08 | 29 |
| PC04 | NONE (bug, see below; post hoc 29) | | PC09 | 32 |

**Recovered 0 / 10** (Wilson 95 % [0, 0.28]); with case 232's single success, **1 / 11** [0.016, 0.38]. Case 232's recovered plant was luck. The registered rule (k = 0) applies: **cell 7:o0 → NOT TESTABLE (no power)**, which supersedes case 232's NO-SIGNAL. All 23 cells of case 231 are now open for want of a search. K4 re-run: −5.959 (case 232: −5.987). 9 fresh nulls are crib-consistent, and 4 of them score ≥ K4 (−5.664 … −6.229). Descriptive only.
**Bug (declared; sentinel audit of the other C tools → I-427).** `sa246.c` reads a start string beginning with `R` as its "random start" sentinel. A SAT model whose first symbol happens to be R (about 1 job in 27) is thrown away. That job then runs from random starts, which never reach a crib-exact state. PC04's model began with R and returned NONE. **Case 232 is unaffected:** none of its 36 job lines begins with R. Post hoc, with the sentinel set to the one-character string "R" (`sa247fix.c`), PC04 matched 29/97, not recovered, so k stays 0.

## T3 — case 232's routes vs bank / all.bin
The 555 serpentine-grid permutations of case 232 were compared with the rows of bank.bin (165,065) and all.bin (165,782), and with the inverses of those rows: **0 matches**. Case 232's EXACT-EXCL is new route coverage, not a repeat. Conversely, no family run behind bank / all.bin ever covered these 555 permutations.

## T4 — I-394, keys218 value audit
`val218.py` rebuilds every row from `keys218.tsv` with code written from the prose definition: Machin π, series e and ln 2, `isqrt` roots and φ, named strings and dates re-typed. It does not use `keys218.py` or mpmath. Result: **7,719 / 7,719 rows identical; planted wrong-term control 40/40 → VERIFIED.** One convention is worth printing: "first 900 digits" includes the integer part, so ln 2 reads `0693…`. All 400 ln 2 rows depend on that choice. A reader who drops the leading 0 gets different windows, so a blind re-implementation must be told. Hand windows (first 10 values, from prose): B `U:KRYPTOS` o0 → 23, 4, 11, 2, 6, 1, 5, 23, 4, 11; T3 π o0 → 2, 3, 5, 20, 17, 11, 14, 4, 0, 15; T3 dedication m-d-y o0 s −1 → 5, 6, 16, 24, 16, 10, 4, 1, 5, 6. keys234 / 236 / 239 remain (I-394).

## T5 — I-412, reflection twins in Z26
With the house forms (V: y = x + k, B: y = k − x, A: y = x − k), a reversed alphabet is another form with a mapped key. The seven identities hold on 7 × 10,000 random draws (209820), **0 mismatches**: (V, X, Y^R, k) = (B, X, Y, 25 − k); (B, X, Y^R, k) = (V, X, Y, 25 − k); (A, X, Y^R, k) = (B, X, Y, k − 1); (V, X^R, Y, k) = (B, X, Y, k − 1); (B, X^R, Y, k) = (V, X, Y, k + 1); (A, X^R, Y, k) = (B, X, Y, 25 − k); (V, X^R, Y^R, k) = (A, X, Y, k). alpha.bin has 86,731 alphabets, and 57,602 of them have their reverse listed (28,801 pairs).
**Consequence.** Wherever the key is free (crib-implied: periodic, Gromark, Quagmire over alpha.bin), configurations with a reversed alphabet duplicate another form. Hit and config counts there overstate distinct hypotheses by up to 2×. With a fixed key list they duplicate only if the list holds the mapped window. One example: keys218 T3 carries s ∈ {0, −1}, so (A, Y^R, s 0) ≡ (B, Y, s −1). No verdict changes, because twins duplicate exclusions and do not create them. Class counts for past cases → I-426.

## T6 — S18 blind check (logged)
Voynich's blind check of case 223 is public: freeze c9944df, result 58a9a65 (voynich-case-files, 2026-11-25). **AGREE on every item.** Conway's published 92-element table passes the decay identity 92/92. A005341 matches 3,000/3,000. Her 960 windows match mine (0 differ). Her printed shas equal mine: keys237.bin b43e35db…e414f (HASHES237 line 13) and b005341.txt 8000706b… (`data/cycle237/`). Her method lesson, to publish hand windows from the prose, was applied in T4.

## Labels
| item | label |
|---|---|
| Case 232 strict null gate (0/12) | **expected** (P 0.74); live-null gate PASS → no frozen-layout bug |
| Shuffled-ciphertext null generators, cycles 231–246 / published nulls 2xx | **no BUG** (0 unexplained duplicates) |
| Two-cube Trifid English search, cell 7:o0 | **NOT TESTABLE** (0/10 plants; replaces NO-SIGNAL) |
| `sa246.c` start sentinel | **BUG**, declared; case 232 unaffected; fix in `sa247fix.c` |
| Case 232 routes in bank / all.bin | 0 / 555 (new coverage) |
| keys218 values | **VERIFIED** (7,719 / 7,719; control 40/40) |
| Z26 reflection identities | 7 / 7 hold (descriptive) |
| S18 (case 223) | **blind-checked, AGREE** (Voynich) |

**Not done (deferred, as PREREG247 states):** I-395, I-396, the I-413 census for other one-error families, I-417, and the keys234 / 236 / 239 parts of I-394. **Seeds:** 209816–209821; next free **209822**. **Compute:** 31 s (`run247.sh`) + 5 s post hoc.

## News check (2026-12-01)
Nothing cracks K4. Paradigm's page and the $1 verifier are unchanged, and K5 is unreleased. kryptosbot.com still reports 597 experiments and 0 solutions. Its findings page lists Trifid and two-keyed-alphabet repeating keys as "only partly tested", and cases 231–233 bear on the first of those. glthr revised the W-rectangle article on 28 Nov (text and figures only; same geometry, already case 192). New to this file: **Barneyjm/kryptos-k4** (GitHub, Oct 2026), a hypothesis-testing notes repo with planted-solution validation and a coverage matrix of "ranked gaps" → I-428. On Zenodo, Best's record still has the insult in place of an abstract, and no new preprints turned up. Nothing was submitted anywhere.
