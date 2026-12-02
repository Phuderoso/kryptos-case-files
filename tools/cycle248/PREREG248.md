# PREREG248 — Cycle 248 (NEW FAMILY slot): order-defined grid transpositions (magic squares, space-filling curves, knight's tours, bit-reversal / Gray orders) under periodic tableau keys and simple substitution

Filed 2026-12-02 (MST/PT, UTC−7; the commit timestamp is the filing time), **before** any K4, null or plant number below was computed. Base: origin/main **580bdfc** (c247 published; tree 72c09823 = local c247 be82b22). Case file **234**.
Slots (I-429): 247 audit done, **248 new family**, 249 free, 250 audit. Seeds: plants **209822** (20), nulls **209823** (24 shuffles of the 97 carved letters), gate T **209824**. **Next free seed after this cycle: 209825.**

## Why this family (new: I-430)
- Pointer candidates I-375 / I-336 / I-387 / I-418 / I-419 are all widenings of families already in the case files (compass streams case 222, keyboards 210/213, audioactive 223/225, Trifid 20/231). The slot asks for a family **not yet in the case files**.
- Coverage grep (README + `case-file/` + IDEAS, 2026-12-02): `magic` 0 files, `Hilbert` 0, `Z-order` / `Morton` 0, `Peano` 0, `space-filling` 0, `knight's tour` / `Warnsdorff` 0, `Gray` 0, `bit-revers` 1 (case 207, as a bit-stream regrouping of key digits, not as a transposition). Routes tested so far (bank, all.bin, cases 17, 59, 62, 232) are row / column / boustrophedon / spiral / diagonal / serpentine read-offs. **No case has ordered the cells of a grid by a magic square, a space-filling curve, or a tour.**
- Rationale (`[speculation]`, low prior): K3 is a grid transposition; a sculptor building a "layer of something simple" could take the cell order from a classical object (a magic square — e.g. the Dürer *Melencolia I* tradition — a knight's tour, or a curve) instead of a keyword. These orders are deterministic once the grid and the object are chosen, so the family is small and exactly testable by the 24 crib letters.

## §0 Disclosed before filing
1. Read: README (status + coverage table), IDEAS (I-375, I-336, I-387, I-418, I-419, I-425–I-429), case 232 / PREREG246 (exact scan design reused), case 233, journal 247; Voynich notes C137 / C138 (`/workspace/voynich/kryptos-notes/`).
2. `perms248.py build` was run (no K4, no seed): **154,320 configs → 150,599 distinct permutations** (identity not among them). Self-checks passed: Strachey 10 × 10, Siamese 11 × 11, doubly-even 12 × 12 and Dürer 4 × 4 are magic; gilbert2d visits every cell (0 non-unit steps on 11 shapes, exactly 1 diagonal step on 6 odd/even shapes, the known gilbert2d behaviour); every knight tour step is a knight move.
3. Support: `qg.bin` sha256 4a02ba4e…, `texts243.txt` 28b9e852… (plant English, line `K123pt`), `all.bin` 8a9e1b32…, `bank.bin` 004ffc24…

## The family (`perms248.py`)
- **Grids** (N ≥ 97 cells): 7×14, 14×7, 9×11, 11×9, 10×10, 5×20, 20×5, 4×25, 25×4, 8×13, 13×8, 6×17, 17×6, 11×11, 12×12, 3×33, 33×3.
- **Orders:** (a) generalized Hilbert curve (gilbert2d), (b) Morton Z-order, (c) Gray-coded Morton; each under the 4 (rectangle) or 8 (square) grid symmetries and reversed. (d) **Magic squares** (cell order = value order): Strachey 10 × 10, Siamese (de la Loubère) 11 × 11, doubly-even 12 × 12, × 8 symmetries × reversed. (e) **Knight's tours**: Warnsdorff from every start cell, 8 cyclic move-order tie-breaks (only complete tours kept; 9,116 tours). (f) **1-D**: pruned bit-reversal, Gray, inverse Gray, bit-reversed Gray of 0..127 / 0..255 restricted to < 97.
- **Transposition:** plaintext written along the order, ciphertext read along a standard order (row-major, column-major, row-boustrophedon, column-boustrophedon), or the reverse roles (σ and σ⁻¹). Occupied cells (N > 97): the first 97 of the standard order (occ S, pads at the end as in K3) or the first 97 of the order (occ C, e.g. magic values 1–97).
- **Substitution layers (both sides of the transposition):** periodic key p 1–24, forms V / B / A, alphabets AZ/AZ, KA/KA, AZ/KA, KA/AZ, key index by ct position (T) or pt position (S) = 576 per permutation; plus **M = any simple substitution** (crib pairs must form a partial bijection).
- **Test:** exact 24/24 (EASTNORTHEAST 22–34, BERLINCLOCK 64–74, 1-indexed), `sc248.c`. One-error variants are out of scope (strict model; no one-error claim, so the C130 / I-413 gate is N/A).

## Controls
- **Gate P:** 20 plants (209822): random permutation from the list, random substitution layer (incl. M), random key, 73 English letters from K123pt + cribs. Pass = the true (perm, layer) is among the plant's hits, **20/20 required**.
- **Nulls:** 24 shuffles of the carved letters (209823), same scan. Per layer (M, and periodic by p-band 1–8 / 9–16 / 17–24), the mean null hits per text is printed beside the K4 count as the expected false-positive count (I-425 practice).
- **Gate T (209824):** 1,000 configs: Python reference `consistent()` true on all 500 true plant configs; C vs Python full layer scan identical on 300 (perm, text) pairs (half plants, half shuffles), 0 mismatches required.
- Descriptive: overlap of the 150,599 permutations (and inverses) with bank.bin / all.bin rows.

## Labels (per layer)
- K4 0 hits and nulls' expected hits per text < 0.5 → **EXACT-EXCL** within the list.
- K4 hits with null expectation ≥ 0.5 per text → **NOT TESTABLE by cribs** in that band; hits read by English (below), no tail claim from 24 nulls.
- K4 hits where nulls rarely hit → each K4 hit decrypted with its implied key (undetermined key residues shown as `?`); mean log10 quadgram over fully determined quadgrams (qg.bin) printed; anything ≥ −5.0 is read by eye. A solution needs a coherent 97-letter English decryption; otherwise **NO-SIGNAL**.
- **Budget:** ≤ 8 min wall (`setsid timeout 480`), only my own process group is killed.
