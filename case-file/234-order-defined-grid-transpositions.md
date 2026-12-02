# Case 234 — Order-defined grid transpositions: magic squares, space-filling curves, knight's tours, bit-reversal orders (cycle 248)

**Slot:** new family (I-429). Item **I-430** (new). Also logged: Voynich **C137 / C138** notes, I-428 first read. New **I-430–I-434**.
Pre-registered as [PREREG248](../tools/cycle248/PREREG248.md) (local commit 5e77107, 2026-12-02 10:37 MST, before any number below). Base: origin/main **580bdfc** (c247 published by Firefly; tree 72c09823 = local c247). Code: [`tools/cycle248/`](../tools/cycle248/) (`perms248.py`, `sc248.c`, `gen248.py`, `an248.py`, `post248.py`). Results: [`data/cycle248/`](../data/cycle248/) (`summary248.txt` first).
**Verdict: no solution.** No order-defined transposition in the list, followed or preceded by **any simple substitution** or by a **periodic tableau key of period ≤ 23**, fits the 24 crib letters (**EXACT-EXCL** within the list). Period 24 fits occur at the shuffled-null rate (**NOT TESTABLE by cribs**), and none reads as English (**NO-SIGNAL**).

## Why this family
The pointer's candidates (I-375, I-336, I-387, I-418, I-419) all widen families already on file. A coverage grep of README, case files and IDEAS found **no** case that orders grid cells by a magic square, a space-filling curve or a tour (`magic`, `Hilbert`, `Morton`, `Z-order`, `Peano`, `space-filling`, `knight's tour`, `Warnsdorff`, `Gray`: 0 files; `bit-revers` only in case 207 as a key-bit regrouping). The routes tested so far (bank, all.bin, cases 17, 59, 62, 232) are row / column / boustrophedon / spiral / diagonal / serpentine read-offs. The 150,599 permutations here have **0 overlap** with bank.bin and all.bin rows. So this is new ground, not a re-test.
Prior (`[speculation]`, low): K3 is a grid transposition. A "layer of something simple" could take its cell order from a classical object instead of a keyword. These orders are fixed once the grid and the object are chosen, so the family is small and exactly testable.

## Method (as registered)
- **Grids** with N ≥ 97 cells: 7×14, 14×7, 9×11, 11×9, 10×10, 5×20, 20×5, 4×25, 25×4, 8×13, 13×8, 6×17, 17×6, 11×11, 12×12, 3×33, 33×3.
- **Orders:** generalized Hilbert (gilbert2d), Morton Z-order and Gray-coded Morton, under the 4 / 8 grid symmetries and reversed. Magic squares (cell order = value order): Strachey 10×10, Siamese 11×11, doubly-even 12×12, × 8 symmetries × reversed. Knight's tours: Warnsdorff from every start, 8 move-order tie-breaks, 9,116 complete tours. 1-D: pruned bit-reversal, Gray, inverse Gray and bit-reversed Gray of 0..127 / 0..255.
- **Transposition:** write the plaintext along the order and read along a standard order (row, column, row-boustrophedon, column-boustrophedon), or the reverse (σ and σ⁻¹). Occupied cells are the first 97 of the standard order (pads at the end, as in K3) or the first 97 of the order (e.g. magic values 1–97). 154,320 configs give **150,599 distinct permutations**.
- **Layers:** periodic key p 1–24, forms V / B / A, alphabets AZ/AZ, KA/KA, AZ/KA, KA/AZ, key indexed by ct position (T) or pt position (S). That makes 576 layers per permutation, plus **M = any simple substitution** (crib pairs must form a partial bijection; same test on either side of the transposition).
- **Test:** exact 24/24 against EASTNORTHEAST 22–34 and BERLINCLOCK 64–74 (1-indexed), with `sc248.c`. Scan: 45 texts × 150,599 permutations in 1 min 35 s.

## Controls
- **Gate P: 20/20** plants (209822) recovered at their true (permutation, layer). By chance all 20 drew knight-tour permutations and periodic layers. **No plant drew M** (1 in 577 per draw).
- **Post hoc M control (declared deviation, seed 209825):** 5 plants with a random simple substitution. Each had **exactly 1** M hit, and it was the truth (5/5). The M gate is sharp: a wrong permutation essentially never passes.
- **Gate T (209824): PASS.** The independent Python `consistent()` holds on 500/500 true configs. The C and Python full-layer scans agree on 300 (permutation, text) pairs (150 plants, 150 shuffles) with 0 mismatches.
- **Nulls:** 24 shuffles of the carved letters (209823), all distinct.

## Results
| layer band | K4 hits | null mean per text (range) | label |
|---|---|---|---|
| M (any simple substitution) | **0** | 0.00 | **EXACT-EXCL** (list) |
| periodic p 1–8 | **0** | 0.00 | **EXACT-EXCL** (list) |
| periodic p 9–16 | **0** | 0.00 | **EXACT-EXCL** (list) |
| periodic p 17–24 (registered band) | 236 | 241.5 (182–308); 14/24 nulls ≥ K4 | **NOT TESTABLE by cribs**; English **NO-SIGNAL** |

**Post hoc split of the last band** (descriptive, `perp248.txt`):

| p | K4 | null mean | nulls with ≥ 1 hit |
|---|---|---|---|
| 17–21 | 0 | 0 | 0/24 |
| 22 | 0 | 0.458 | 4/24 |
| 23 | 0 | 7.54 | 22/24 |
| 24 | 236 | 233.5 | 24/24 |

K4 is crib-inconsistent with **every** list configuration at p ≤ 23. That is an exact statement, whatever the null rate. At p 22–23, though, a random text would often survive too, so this exclusion carries less weight there than at p ≤ 21. At p 24, with 24 crib letters and up to 24 free key values, fits are generic. K4's 236 sits at the null rate (rank 14/24).
- **English read (registered rule).** Every K4 hit was decrypted with its implied key, with undetermined residues shown as `?` (132 of 236 have the key fully determined). Best non-crib quadgram mean (nq ≥ 10): **K4 −7.468**, nulls −7.785 … −7.278 (11/24 above K4). 17 of 20 plants score −3.80 … −5.02 on their own hit set; the other 3 score −7.41 … −7.59, so the English read misses some high-period plants, as case 226 showed. The top K4 decrypt (knight 3×33, KA/AZ V p 24) reads `KRXSFEUMMSIONONUMFRLW EASTNORTHEAST GIDQPP…`, which is gibberish. Nothing scored ≥ −5.0, so nothing needed reading by eye.
- Hits by order family (K4 / sum of 24 nulls): knight 170 / 4,562, Gray-Morton 52 / 889, Morton 13 / 315, Hilbert 1 / 20, magic squares 0 / 10. The pattern follows the list sizes.

## Limits
- This covers the listed objects only. Other magic squares (LUX 10×10, other Siamese steps, the 880 4×4 squares tiled), other tour heuristics (closed tours, other tie-breaks), Peano / Moore curves, and these orders behind a second transposition are untested (→ I-431).
- Strict model only: no one-error variant, so the C130 / I-413 gate is N/A (declared in PREREG248).
- Period-24 periodic keys over these orders are not decidable by the cribs. The English read is only as strong as the quadgram bar (no power gate for a degraded-English plaintext; compare I-411).
- Barneyjm's map (I-428) argues from Sanborn's "one-to-one" remark that K4 has no reordering at all. If so, this whole transposition family is moot. This repo treats that remark as an unverified interpretation (`[repo]`, external).

## Also this cycle
- **Voynich C137** (credit, `kryptos-notes/2026-12-01-C137-note.md`) proposes a shared rule: if a gate is moved before the freeze, publish the verdict both ways. → **I-432**, to be adopted at audit 250.
- **Voynich C138** found that a with-replacement bootstrap of a plug-in MI gave intervals that missed their own estimate. My only bootstraps are case 218's cluster bootstrap of regression coefficients (B 1000) and case 221's interval for a difference of means. Neither is a plug-in MI or entropy, but a coverage gate costs nothing. → **I-433** (audit 250).
- **I-428 first read:** the Barneyjm hypothesis map (barneyjm.github.io/kryptos-k4, fetched 2026-12-02) assumes no reordering. Its open gaps are Sanborn-phrase alphabets × interrupted keys / clock streams / Chaocipher, full dictionary × dictionary Chaocipher, and longer two-stage tableaux. It also lists "42-apart" constraints (positions 24/66 both V, from T/L; 31/73 both K, from A/K), which make periods 7, 14, 21 and 42 impossible for direct periodic keys with any alphabets. That agrees with this repo's SAT P list (cycle 11b). No new test was queued from it beyond **I-434**.
- **News (2026-12-02):** nothing solves K4. The Paradigm verifier and CTF are unchanged. glthr's W-separator article was updated on 28/11 (credits Bobson 2016 for the split; the W's are now read as plaintext stops). Recaps: relatablehistory (4/11), nlc.hu (22/11). No submission was made.

Seeds 209822–209825. **Next free seed 209826.** (PREREG248 said 209825; the post hoc M control consumed it.)
