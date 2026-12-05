# Case 249 — Running keys that keep their word spaces, through the 27-cell groups (cycle 264)

**Slot:** free (pointer I-515). Idea **I-406** (tested here, the scope gap of case 229); new **I-516–I-520**.
Pre-registered as [PREREG264](../tools/cycle264/PREREG264.md) (local commit d7c3c07, 2026-12-05 12:35:46 MST, before `run264.sh` ran; one disclosed K4 smoke, below). Base: origin/main **6557036** (cycles 262 and 263 published). Code: [`tools/cycle264/`](../tools/cycle264/) (`rk264.c`, `rktexts264.py`, `qg27_264.py`, `plant264.py`, `mknull264.py`, `run264.sh`, `check264.py`, `analyze264.py`, `HASHES264.txt`); raw results (stamped): [`data/cycle264/`](../data/cycle264/) (`SHA256SUMS`).
**Verdict: no solution.** Part E (18 spaced texts): K4 **0** strict and **0** one-error survivors → `EXACT-EXCL` within the model. Part H27 (unknown spaced-English key): K4 sits inside the shuffled-null range (rank p 0.20, z +0.69) → `NO-SIGNAL`, with a wide plant/null margin (+0.82).

## Why this item
[Case 229](229-running-keys-27-cell-groups.md) ran running keys through case 228's two 27-cell groups (g0 Z3³ carry-free, g1 Z27) with **letter-only** keys. A letter cannot be the 27th cell, so 59 % of its configurations (those that need key cell 26 at a crib seat) were impossible and skipped. In a 27-symbol alphabet the most natural 27th key symbol is the **word space**: a key text copied with its spaces fills every cell. I-406 asked for exactly that. The other free-slot items were weighed in the PREREG (I-393, I-509, I-503 are method items; I-400 is 7.5 × 10⁹ pairs; I-498 refines a power ceiling); I-406 is a cipher hypothesis with a cheap exact half.

## Model (frozen; as case 229 except the key alphabet)
Plain alphabet X, cipher alphabet Y, cell = index 0–25; forms V c = p ⊕ k, R c = p ⊖ k, B c = k ⊖ p; scopes S1 (X = Y ∈ 86,731), S2 (themed 144 × 144), S3a (X ∈ 86,731, Y ∈ {AZ, KA}), S3b (X ∈ {AZ, KA}, Y ∈ 86,731); 24 crib seats EASTNORTHEAST 22–34, BERLINCLOCK 64–74 (1-indexed; K4 reads FLRVQQPRNGKSS and NYPVTTMZFPK there). The key is a **27-symbol stream** (A–Z and `_`). A symbol becomes a cell through map M (index in X, in Y or in A–Z) and a numbering: **n0** letter → 0–25, space → 26; **n1** space → 0, letter → 1–26. 13,230,504 config-map-numberings per text (4 scopes); 63 % have a space at ≥ 1 crib seat.
- **Texts (18):** K0 Morse, K1, K2 as carved (…ID BY ROWS) and corrected (…X LAYER TWO), K3, K1+K2+K3, K0+K1+K2+K3 with the published word splits (each asserted letter-for-letter equal to case 229's letters-only text), and Carter & Mace vol. I / Elliot Smith with every run of non-letters turned into one space (letters-only projection asserted equal to case 229's: 284,914 and 102,028 letters); forward and reversed; cyclic with one space at the wrap. 950,502 symbols, 18.0 % spaces.
- **Part E:** every offset, two 4-symbol anchors (seats 0–3, 13–16) → complete for ≤ 1 wrong crib letter. Chance expectation (Σf² = 0.077 per seat): ≈ 2 × 10⁻¹⁴ strict, ≈ 7 × 10⁻¹² one-error.
- **Part H27:** mean log10 27-symbol quadgram (trained on the two spaced books, 471,813 quadgrams, floor −7.67) of the 24 implied key symbols (fragments 13 + 11); Hmax over all config-maps-numberings and scopes; K4 against 24 fresh shuffles.

## Results
| text | Part E strict | Part E one-error | anchor depth max | Hmax (Part H27) |
|---|---|---|---|---|
| **K4** | **0** | **0** | 12 | **−5.3287** (S3a) |
| 24 nulls (209913–209936) | 0 each | 0 each | 12–13 | −5.6612 … −5.1393 (mean −5.418, sd 0.130) |
| exact plants 0–9 | planted line found 10/10 | — | 24 | — |
| English-key plants 10–19 (Wells) | — | — | — | −4.3234 … −3.2811 |
- **K4 Part E:** 0 / 0 in every scope (45.2 × 10⁶ anchor-reached offsets checked in full) → **`EXACT-EXCL`**. Anchor depth 12 of 24 vs nulls 12–13: chance.
- **K4 Part H27:** Hmax −5.3287; 4 of 24 nulls higher → rank p **0.20** (z +0.69) → **`NO-SIGNAL`**. Top K4 fragments (S3a, g1 V, M1, n0): `PE_MINEXTTUTY` / `CQEIR_AMEND` — not English. Next: `OOSICE_MAN_PL` / `MC_WINTKSEX` (−5.535).

## Gates
- **Gate E 10/10 (PASS, ≥ 9).** Every exact plant (each with ≥ 1 crib seat keyed by a space; odd ids with one wrong carved letter in anchor A, anchor B, the rest of each crib and at a random seat) came back with its planted line, strict or at viol 1 on the planted seat.
- **Gate H 10/10 (PASS, ≥ 8).** Every Wells plant's planted class was the top of its own list and above the null maximum; weakest −4.3234 (`_PORCELAIN_TOR_UNDERSTAN`), margin **+0.816** over the null max (case 229's letter-only Part H margin was +0.094: the spaces make the key fragments far more legible to the model).
- **Gate T PASS:** `check264.py` (pure Python) re-derived 27 S lines and 859 top H lines of all 45 texts × 4 scopes: **0 mismatches**; negative control (K4's files checked against plant 0's ciphertext) 18 / 18 mismatches.
- Controls passed: 4 / 4 (E, H, T, T-negative). Invariance pre-check: the statistic moves (plants −4.32 … −3.28 vs nulls ≤ −5.14).

## What this rules out (and what it does not)
**Out:** a direct Z3³ or Z27 running-key encipherment of K4 (forms V / R / B, case 228 scopes) whose key is any of the 18 spaced texts (K0–K3 plaintexts with word spaces, the two Tutankhamun-era books) at any offset, the space as cell 26 or cell 0, even with one wrong crib letter. **Heuristic:** a running key of ordinary spaced English prose from some other text gives K4 nothing above its shuffles, and this part has real power (margin +0.82).
**Not covered:** the space at other cells (25 more placements, I-517); punctuation symbols; keys with spaces behind a transposition (I-409); other texts (I-516); X ≠ Y both free (I-400); a qg27 model trained on a larger corpus (I-518).

## Deviations (declared)
- **K4 smoke before the PREREG commit:** timing the new kernel, I ran `rk264` once on K4 in scope S3b and saw only its totals line (strict 0, one 0) and the two lowest-ranked histogram bins; no H line. The registered run reproduces the same totals (cand 18,079,952). Logged as a protocol slip; nothing in the frozen rules was changed after it.
- `analyze264.py` had its S3a / S3b plant-scope selector simplified before any run (pre-commit, in the committed version).

## Labels
Part E `EXACT-EXCL` (within the stated model). Part H27 `NO-SIGNAL` (powered 10/10, margin +0.82). Anchor depth: descriptive, chance. Compute: 48 s wall for 45 texts × 4 scopes (setsid, timeout 480, 7 threads).

## Run
`setsid timeout 480 ./run264.sh` then `python3 analyze264.py` and `python3 check264.py out`. Seeds 209913–209936 (nulls), 209937 (plants). Next free seed **209938**. Support (not in the repo): the two books, `texts264.txt` (sha 8b58334e…) and `qg27.bin`; CI reduced recipe `ci/recipes/c264.sh` reruns Part E on the carved texts.
