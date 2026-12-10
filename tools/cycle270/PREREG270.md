# PREREG270 — Rerun of the 2,064 corrected K2 word-length windows (cycle 270, free slot, I-521)

Written and committed **before** any K4 statistic of this cycle. No K4 run of any kind has been made with `keys270.bin`; the driver refuses the K4 stage
without the explicit flag `--k4` (I-545), and the K4 stage runs only after the plants, quadgram plants and nulls. Frozen code in this commit:
`mk270.py`, `run270.py`, `qg270.c`; reused unchanged: `tools/cycle217/gn217.c` (sha256 97bae55f…ed793), `tools/cycle237/check237.py` (sha256 42e8ad28…5a48).

## Smoke (declared, not K4)
- `mk270.py` was run once to build the list, plants and nulls (outputs as below). Timing smoke on a uniform random 97-letter text (`random.Random(1)`, not a
  registered seed): gn217 direct 2 s, bank at row stride 10 9 s, qg270 7.5 s (8 threads).
- Quadgram plant **Q0** was run once through `qg270` while writing the code: its top-1 decrypt was the planted plaintext, score −4.578 (1 configuration ≥ T\*).
  This is why gate Q below is "top-1 equals the planted text" rather than "score ≥ T\*": planted K1–K3 English with the 24 crib letters written over it scores
  close to T\* (the crib overwrite breaks quadgrams). No other plant, no null and no K4 statistic was looked at.

## Why this item
Case 250 (cycle 265) found that `keys233.py` types "SEVEN SEVEN DEGREES" where K2 reads "SEVENTY SEVEN DEGREES". 2,064 windows of cases 219 / 220 (keys233 W2 150 +
W4 194, keys234 W2 750 + W4 970) tested a stream with one wrong term, and their claim about K2's word rhythm was withdrawn until a rerun (I-521). I-540 gives the
free slot 270 to I-521.

## List (frozen)
- Input `data/cycle265/corrected_W.tsv` (2,064 rows). `mk270.py` re-derives every row with its own code from the word splits of
  `case-file/02-solved-sections.md` (K2 letters asserted equal to `analysis/k1_k3_decryptions.txt`; the typed-text source is case 02, not the generator, I-528):
  k_i = a · ((L[(o + i) mod n] + c) mod 26) mod 26, L = word lengths of K2 (n = 75) or K1 + K2 + K3 (n = 163), a = 1 (keys233) or 3, 5, 7, 9, 11 (keys234),
  c ∈ {0, 1}, forward only (as filed). Result of the build: **0 derivation mismatches, every row passes over the SEVENTY term (word 63 of K2, word 76 of K1–K3),
  0 duplicates, 0 rows equal to any window of the published lists** keys217 / 218 / 221 / 221a / 222b / 233 / 234 / 236 / 237 / 239, 0 rows constant on the 24 crib seats.
  `keys270.bin` = 2,064 windows, sha256 `9c2d6a208eea45e06794ed5b13d3e19bcf951c205f1772a76f662984354b2d74`.

## Search (as cases 219 / 220 / 223)
- `gn217` model Q: the layer letter at plaintext position i is carved at S[i] (S = permutation row or its inverse; identity in direct), forms Vigenère / variant /
  Beaufort over two keyed alphabets X (plain side) and Y (cipher side), key index ix 0 (plaintext index) or 1 (carved index).
  **Direct:** X, Y ∈ `alpha.bin` (86,731 alphabets; sha256 2b4ffb69…c84b). **Bank:** `bank.bin` (165,065 rows; 004ffc24…e862), **all.bin** (165,782 rows;
  8a9e1b32…9e857), X, Y ∈ `themed144.bin` (144; e0c1b627…a790), both directions.
- **Hit** = ≥ 23 of the 24 crib letters (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73) agree (exact = 24; one wrong crib letter tolerated).
- **Part Q (English score, I-521's quadgram step):** `qg270` decrypts K4 under every X, Y ∈ themed144 × themed144, every window and form, **direct scope only**
  (128,397,312 decrypts per text), score = mean log10 quadgram over the 94 quadgrams (house table `data/support/qg.bin`, sha256 4a02ba4e…9f69). Statistics:
  per-text maximum score, number of decrypts ≥ T\* = −4.60 (house value), best crib agreement among all decrypts.

## Gates and controls
- **Gate P (sensitivity, seed 209979):** 24 plants drawn from `keys270.bin` (8 direct, 8 bank, 8 all.bin; odd ids carry one wrong crib letter), run on the planted
  slice (direct Y stride 1000, families row stride 2000), every H line re-derived by `check237.py`. Need **24 / 24** recovered with the planted
  (perm, dir, ix, X, Y, form, window) and agreement mismatches 0 (**gate T**). A miss in a scope → that scope is `INSUFFICIENT-DISCRIMINATION`.
- **Gate Q (seed 209980):** 6 quadgram plants (direct, themed X / Y, English with cribs). Need ≥ 5 / 6 with the planted text as top-1 decrypt; else Part Q is
  `INSUFFICIENT-DISCRIMINATION`.
- **Nulls (gate F):** 6 fresh shuffled K4 texts, seeds **209973–209978** (`random.Random(seed).shuffle`). gn217 direct at full scale, bank and all.bin at row stride 10
  (precedent: cases 220 / 222 / 223; full-scale nulls would not fit the ~8 min budget), and full Part Q. Any null hit (≥ 23 / 24) → `INSUFFICIENT-DISCRIMINATION` for that scope.
- **K4** (only after the above, `--k4`): gn217 direct, bank, all.bin at full scale; Part Q.

## Labels (frozen)
- gn217 scope with gates P, T, F passing and K4 0 hits → **`EXACT-EXCL`** for K4 within the 2,064 corrected windows, model Q, that scope's alphabets and permutations.
- K4 hit (≥ 23 / 24) → read every H line (check237 decrypt, quadgram); "solution" only for full coherent 97-letter English with both cribs at the official positions.
- Part Q: K4 max ≥ T\* or rank p = (1 + #nulls ≥ K4) / 7 ≤ 1/7 with K4 above every null → read the top 5 (descriptive, no claim). Otherwise **`NO-SIGNAL`**.
  With 6 nulls the smallest possible p is 1/7 ≈ 0.14: Part Q cannot reach significance by rank; its role is the T\* check and the reading of the top decrypts.
- Seeds: 209973–209980. Next free seed **209981**. Case number **253**.

## Blind spots (to be stated in the case file)
Reverse-direction word streams (not in the original lists either); multipliers outside {1, 3, 5, 7, 9, 11} and constants outside {0, 1}; other spellings of K2
(e.g. with the "X" separators as words, or "WW" / undeciphered letters treated differently: the stream is the case 02 split); Part Q only in direct scope with
themed alphabets (not with the 86,731 direct alphabets, not behind the bank / all.bin permutations); nulls in bank / all.bin sampled at row stride 10;
two or more wrong crib letters.
