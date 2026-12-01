# PREREG247 — Cycle 247 (AUDIT slot): Voynich C135 null-layout check, cell 7:o0 power, case 232 read-offs vs bank / all.bin, keys218 value audit, Z26 reflection twins, S18 blind check logged

Filed 2026-12-01 (MST, UTC−7; commit timestamp is the filing time), **before** any number below was computed. Base: origin/main **b94885f** (c246 published by Firefly; tree c15d4cb4 = local c246 adda812, so no `git am` was needed). Case file 233.
Slots (I-424): 246 free done, **247 audit**, 248 new family, 249 free. Seeds: T1 fresh nulls **209816** (12), T2 plants **209817** (10), T2 SA base **209818** (job seed = 209818·1000 + job index), T2 nulls **209819** (12), T5 identity draws **209820**, T4 planted wrong-term control **209821**. **Next free seed after this cycle: 209822.**

## Why these items
The audit list (I-424) is I-394, I-395, I-396, the S18 blind check, I-412, the I-413 census, I-417, ≥ 5 more plants at 7:o0 and case 232's read-offs against bank / all.bin. Voynich's C135 note (2026-11-30, voynich-case-files 1c18e3a / 1143900 / a57720e) adds one: her first draft drew the control layout once, and its false-positive rate came out at exactly 0/200. Redrawing the layout every simulation gave 0.005–0.055. **An exact 0/N in a permutation gate can be a bug signal, not rigour**, so my 0/N null gates get checked first (T1). I picked the items that are exact or cheap and can change a label: T1, T2, T3, T4, T5, T6. **Deferred (stated, not tested):** I-395 (tracing on partly right decrypts), I-396 (degeneracy weights table), the I-413 census for other one-error families, I-417 (position-keeping nulls for the two-cube deficit), and the I-394 parts for keys234 / 236 / 239.

## §0 Disclosed before filing
Read: README, IDEAS (I-394–I-396, I-411–I-424), case 232 + PREREG246, case 230, case 223, journal 246, Voynich's public notes C135 / C136 and her S18 audit `audits/kryptos/c237-case223-s18/` (voynich-case-files c9944df / 58a9a65). Tools were written and smoke-tested for imports only (null247.py `perms()` count = 555; a timing call on a dummy 97-letter string `ABC…Z` repeated, not K4, not a null). No K4, null, plant or audit number was computed. Files verified by sha256: sa246.c 4cef65a6… (the post-fix tool of case 232), tri245.py 4f750da2…, qg.bin 4a02ba4e…, texts243.txt 28b9e852…, kryptos_text.py d77cf89a…, bank.bin 004ffc24…, all.bin 8a9e1b32…, alpha.bin 2b4ffb69…, keys218.bin (sha printed by the run).

## T1 — Voynich C135 check of my 0/N null gates (`null247.py`)
In the house design the crib layout (official positions) and the family (transpositions, alphabets) are fixed by design. The element that must be redrawn for every null is the **shuffle of the 97 carved letters**.
- **T1a (analytic).** Expected strict-crib hits of case 232 Part A's scan on a text with independent uniform letters: E = Σ over 555 permutations × order T/S × p 1–24 × 12 (alphabet, form) cells of 26^−(24 − d), d = distinct key classes hit by the 24 crib seats. If P(0 hits in 12 nulls) = exp(−12E) ≥ 0.05, the published 0/12 is **expected**, not suspicious.
- **T1b (live-null gate).** The same scan with one crib only (R-B: BERLINCLOCK; R-E: EASTNORTHEAST), where E ≫ 1, on K4, the 12 published nulls (209810) and 12 fresh nulls (209816). **Pass** if the 24 null texts are pairwise distinct anagrams of K4 (none = K4), the null counts are not all equal, and mean null count / analytic E lies in [0.5, 2] for both gates. **Any failure = BUG flag** for the case 232 null pipeline, traced in the case file. K4's relaxed counts are descriptive only (a single crib is not a test).
- **T1c (sweep).** Every 97-letter token in `data/cycle2*/` and `tools/cycle2*/` that is an anagram of K4 (and not K4): distinct count per cycle, duplicates inside a cycle, and tokens shared across cycles. A duplicate must be explained by a declared seed reuse (e.g. case 232 Part B reused the Part A nulls); otherwise **BUG flag**. Plus a code reading of the null generators of cycles 231–246 (is the shuffle inside the per-null loop with one RNG stream?), recorded in the case file.

## T2 — power at cell 7:o0 (`partb247.py`, `sa246.c` unchanged)
10 new plants at (p 7, o0) (209817, generator of partb246), 12 fresh nulls (209819; UNSAT at the cell are skipped), K4 re-run with SA base 209818; R 4 × 40,000, LAM = MU = 20, as case 232. Recovered = ≥ 87/97. **Rule:** k = recovered plants of 10. k ≥ 8 → 7:o0 is powered and the case 232 label stands if K4 is not above every crib-consistent null (pooling case 232's 5 and the new ones); 1 ≤ k ≤ 7 → label kept as `NO-SIGNAL (under-powered)` with the found rate and Wilson 95 % interval; **k = 0 → relabel 7:o0 NOT TESTABLE** (addendum to case 232). K4 above every null **and** readable English → candidate, must reproduce; a coherent 97-letter English decrypt with both cribs = solution.

## T3 — case 232 read-offs vs bank / all.bin (`memb247.py`)
Count case 232's 555 permutations that equal a row (or the inverse of a row) of bank.bin (165,065 rows) and all.bin (165,782 rows). Descriptive (overlap); no label changes because case 232's substitution families differ from those run behind bank / all.bin.

## T4 — I-394, keys218 value audit (`val218.py`)
Rebuild every keys218.bin row from keys218.tsv with code written from the prose definition, not importing keys218.py or mpmath (Machin π, series e and ln 2, isqrt roots and φ; named strings and dates re-typed). **0 mismatches and 40/40 planted wrong-term rows flagged → keys218 values VERIFIED.** Any mismatch is traced; a real value error = addendum to case 204 and re-run owed. Hand windows (first 10 values) printed for readers (lesson of Voynich's S18 audit). keys234 / 236 / 239 stay queued.

## T5 — I-412 reflection twins in Z26 (`twin247.py`)
Seven identities between reversed-alphabet configurations and other forms (house conventions), 10,000 random draws each (209820); expect 0 mismatches. Census of alpha.bin alphabets whose reverse is listed. Descriptive.

## T6 — S18 blind check
Voynich's blind check of case 223 is public (freeze c9944df, result 58a9a65): AGREE. I record it and compare her printed shas with my published ones (keys237.bin b43e35db…e414f in HASHES237; b005341.txt 8000706b…). No compute.

## Labels
EXACT-EXCL / NO-SIGNAL / NOT TESTABLE as before; audits report VERIFIED / BUG / label change. **Budget:** ≤ 8 min wall total (`setsid timeout 480`), kill only my own process group.
