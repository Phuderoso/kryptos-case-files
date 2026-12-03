# PREREG253 — Cycle 253 (audit slot): look-elsewhere test of the "KRYPTOS letters encrypt to within ±2" claim (I-450)

Filed 2026-12-03 16:35 MST (UTC−7), **before** any plant, null or K4 run of `fp253.py`. Base: origin/main **228844c** (c252 published as fd90bd4 / e356c41, then the VERDICTS fix 9945e2f and the DOI citation 228844c). Case file 238.
Slots (I-451): **253 audit**, 254 new family, 255 free. Seeds: plants **209844**, null N1 **209845** (also the parent of the 24 leave-one-out streams, `SeedSequence(209845).spawn(24)`), null N2 **209846**, power curve **209847**, timing smoke **209848** (declared below, a random text, never K4, never a null). Next free after this cycle **209849**.

## Why this item (audit; choice among I-394 rest / I-395 / I-396 / I-413 / I-417 / I-425 / I-426 / I-438 / I-442 / I-450)
- **I-450 chosen.** It is the only open item that is a *public positive claim* about K4 (github.com/scott-dunphy/kryptos-k4, README: "plaintext letters of the word KRYPTOS encrypt to within ±2 of themselves in the plain alphabet (9 of 10 known cases; shuffled-ciphertext null 0/5000)"; external `[repo]`, not verified). Case 237 reproduced the raw count (9 / 10; 2 / 14 for the other seats) but gave no p-value, because the letter set and the window ±2 were picked after looking at the 24 crib seats. If the structure is real it changes which families are worth building (a mask / small-key model); if it is a selection artefact, the house should say so before anyone builds on it. Cost is minutes and needs no support banks, so CI can rerun it in full.
- The others stay queued: I-442 needs the case 218 / 232 calibration texts re-split (a design of its own); I-413 census and I-394 rest are bookkeeping; I-395 / I-396 / I-417 / I-425 / I-426 / I-438 are lower value this cycle.

## Disclosed before filing
- The K4 offsets at the crib seats are public (case 237 *News*): 9 / 10 KRYPTOS-letter seats and 2 / 14 others within ±2. No p-value, null or family maximum for K4 has been computed.
- **Smoke (declared, `smoke253.txt`):** seed 209848, one uniform random 97-letter text (not K4, not shuffled K4): vectorised F1 equals an independent pure-Python brute force (1.746799 both); N1 / N2 timing 4,000 replicates ≈ 2.0 s each → registered sizes ≈ 4–5 min in total.
- Tool `fp253.py` sha **29e17999…ac82**, `run253.sh` sha cbc6112e…a060. Python 3.13.5, numpy 2.5.5, Linux x86_64 (README rule 8).

## Statistic (frozen)
- Seat offset d = (CT − PT) mod 26 written in −13…12 (A = 0); seat "small" at window w if |d| ≤ w. Seats: EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73 (24 seats, 13 distinct plaintext letters A B C E H I K L N O R S T).
- A letter set S covers every seat whose plaintext letter is in S (n_S seats, h_S small). Cell score = exact binomial upper tail P(X ≥ h_S | n_S, (2w + 1) / 26); family statistic T = max −log10(tail).
- **F1 (primary, look-elsewhere):** every subset of the 13 letters with n_S ≥ 5 (8,068 sets) × w ∈ {0, 1, 2, 3}.
- **F2 (secondary):** 26 frozen house / sculpture words (KRYPTOS, PALIMPSEST, ABSCISSA, BERLIN, CLOCK, BERLINCLOCK, EASTNORTHEAST, NORTHEAST, SHADOW, LUCID, MEMORY, IQLUSION, UNDERGRUUND, DESPARATLY, LANGLEY, SANBORN, SCHEIDT, WEBSTER, VIRGINIA, CARTER, TUTANKHAMUN, EGYPT, MAGNETIC, INVISIBLE, LAYER, WHATSTHEPOINT), S = word letters ∩ crib letters, n_S ≥ 5, × w ∈ {0…3}.
- **F0 (the claim as posed, descriptive):** S = KRYPTOS, w = 2, statistic h; p = share of null replicates with h ≥ K4's h. No look-elsewhere; reported only to compare with the external 0 / 5000.

## Nulls and controls (frozen)
- **N1:** shuffled K4 ciphertext (all 97 letters permuted), 100,000 replicates (209845). **N2:** crib plaintext letters permuted over the 24 seats, CT fixed, 100,000 replicates (209846). p_fw = (1 + #{null T ≥ K4 T}) / (N + 1).
- **G0 recount:** 9 / 10 and 2 / 14 must reproduce exactly. **G1:** K4 F1 from the vectorised code equals the pure-Python brute force (and on plants 0 and 10).
- **Gate P (209844), 20 plants:** K4 with its 24 crib-seat letters replaced. 10 positives: a random letter set L* with n_S = 10 (the claim's size), its seats get an offset uniform in [−2, 2] with probability q = 0.9 (else uniform over the 21 other offsets), other seats uniform; 10 negatives: the 24 crib-seat letters uniform. Each plant gets p_fw against the K4 N1 distribution and against its own 2,000-replicate shuffle (to check that approximation).
- **Power curve (209847):** 1,000 positive plants per q ∈ {0.5, 0.7, 0.9, 1.0}, share with p_fw (vs N1) ≤ 0.05.
- **Leave-one-out (one wrong crib letter):** drop each of the 24 seats, recompute K4 T1 and an N1 null of 10,000 (stream j of the 209845 spawn); report the p_fw range.

## Labels (F1, frozen)
- **`REPLICATED`:** p_fw(N1) < 0.05 **and** p_fw(N2) < 0.05 **and** every leave-one-out p_fw < 0.05.
- **`NOT REPLICATED`:** p_fw(N1) ≥ 0.05 and power at q = 0.9 ≥ 0.5 (the test could have seen an effect of the claimed size).
- **`LOW-POWER`:** p_fw(N1) ≥ 0.05 and power at q = 0.9 < 0.5.
- **`PROVISIONAL`:** p_fw(N1) < 0.05 but N2 or leave-one-out fails.
- Gate P is descriptive for power; the run is **not trusted** (`INSUFFICIENT-DISCRIMINATION`, no label) if G0 or G1 fails, or if more than 2 / 10 negatives are flagged at 0.05.
- F2 is reported with the same numbers but carries no label of its own. Whatever the label, this is a statement about a 24-seat statistic, not a decryption: **no solution can come out of this cycle**, and no family is excluded by it.

## Run
`setsid timeout 600 ./run253.sh OUTDIR` in its own process group (expected ≈ 4–5 min). Only that group may be killed. Outputs: `run253.log` (stamped, rule 5), `summary253.json`, `null253_N1.npy`, `null253_N2.npy`, `wall253.txt`, `time253.txt`.
