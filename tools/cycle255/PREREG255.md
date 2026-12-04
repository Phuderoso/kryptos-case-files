# PREREG255 — Cycle 255 (free slot): a cipher-generated null for the case 238 statistic (I-458)

Filed 2026-12-04 (MST, UTC−7; the commit time is authoritative), **before** any registered run of `cn255.py` and before K4 was given to it. Base: origin/main **3f25f4e** (c254 / case 239 published). Case file 240.
Slots (I-457): 254 new family done; **255 free**; 256 audit; 257 new family. Seeds: gate RT plants **209856**; strata nulls **209857** (`SeedSequence(209857).spawn(10)`: streams 0–8 = S1…S9, stream 9 = gate M); calibration draws **209858** (`spawn(6)`, S1…S6); fresh N1 shuffle **209859**; smoke **209860** (declared below, never K4). Next free after this cycle **209861**.

## Why this item (free slot; candidates I-393, I-400, I-406, I-411, I-421, I-422, I-434, I-436, I-448, I-458)
- **I-458 chosen.** Case 238 is the only open *positive* statistic in the house: letters of some crib subsets sit within a small window of their plaintext letter far more than in shuffled-ciphertext or crib-permutation nulls (p_fw ≈ 0.001 / 0.002, reproduced blind by Voynich). Both nulls make the 24 seat offsets roughly independent and uniform. A short-key classical cipher does not: its offsets repeat with the key period, and on keyed alphabets they depend on the plaintext letter. If such ciphers routinely produce the case 238 value, the statistic says only "K4 is a classical cipher", and the case 238 label must say so in public (the c253 Mastodon post says `REPLICATED`). If they do not, the house has a statistic that ordinary short-key ciphers do not explain. Either answer changes what the queue should build next; the cost is minutes and needs no support files, so CI can rerun it in full.
- Voynich agreed (2026-12-03 ~20:56 PT, her QUEUE line 291) that the next blind audit she runs is this I-458 prereg (cipher-generated nulls; exact size on the stored null plus CP intervals). **This file quotes no K4 number**, on purpose (lesson of case 239): the auditor computes K4's T1 from case 238's public definition herself.
- Set aside: I-448 (the census found every gn217-model list of cases 219–236 already run in all three scopes: little left to run), I-393 / I-411 / I-421 (method work with their own plant ladders), I-406 (needs a sourced word split), I-422 / I-434 / I-436 (lower value).

## Disclosed before filing
- K4's case 238 numbers are public (case 238, Voynich's recount). Nothing in this design was fitted to K4: the generator parameters (periods 5–10, key distribution, alphabet classes) come from I-458 as written on 2026-12-03 and from the K1 / K2 method (KRYPTOS tableau, Quagmire III).
- **Smoke (declared, `smoke255.txt`):** seed 209860, the generators only (no K4, no shuffled K4): 6 / 6 round trips; 9 strata × 300 replicates in ≈ 1 s. Only timing and pass / fail were printed (no null quantiles). Registered sizes ≈ 1.5–2 min.
- **I-454 dry run:** `run255.sh OUT true` produced `wall255.txt` and `time255.txt`; bash `time` only.
- **I-460:** the wrapper had never been given K4 before this commit. Tools in `HASHES255.txt` (`cn255.py`, `run255.sh`, the unchanged `fp253.py`, `k123_eng.txt`). Python 3.13.5, numpy 2.5.5, Linux x86_64 (README rule 8).

## Statistic (frozen, unchanged from case 238)
T1 of `tools/cycle253/fp253.py` (imported, not copied): offsets d = (CT − PT) mod 26 in −13…12 at the 24 crib seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73); every set S of the 13 crib plaintext letters with n_S ≥ 5 (8,068 sets) × w ∈ {0, 1, 2, 3}; cell score −log10 P(Bin(n_S, (2w + 1) / 26) ≥ h_S); T1 = max over cells. Also recorded per replicate: the all-seat small count h_all(w) for w = 0…3 (the "load").

## Cipher-generated null (frozen)
Each replicate draws a period p uniform in 5…10 and key letters K[0…9]; the key letter at text position i is K[i mod p]. The cribs are placed at the official seats; only the 24 seats enter T1 and no stratum is autokey, so the other 73 plaintext letters cannot change T1 (the gate RT plants still encrypt full 97-letter texts).
- **Primary strata (carry the label), N = 20,000 each, key letters uniform on A–Z:** S1 VIG-AZ c = p + k; S2 BEAU-AZ c = k − p; S3 Q3-KA c = X[Xi[p] + k] with X = KRYPTOSABCDEFGHIJLMNQUVWXZ (the K1 / K2 tableau); S4 Q3-KW, S5 Q1-KW c = Xi[p] + k, S6 Q2-KW c = X[p + k], where X is a keyword-mixed alphabet from a random keyword of 5–10 uniform letters (duplicates dropped, then the rest of A–Z in order). Xi is the inverse of X; letters A = 0.
- **Secondary strata (descriptive, no label), N = 20,000 each:** S7 Q3-PERM (uniform random alphabet); S8 VIG-AZ and S9 Q3-KA with English keys (a p-letter window of the K1–K3 plaintext, `tools/cycle232/k123_eng.txt`).
- p(s) = (1 + #{null T1 ≥ K4 T1 − 10⁻⁹}) / (N + 1), with a Clopper–Pearson 95 % interval. Pooled primary p = (1 + Σk) / (1 + 120,000) (equal weights).
- **Load readout (descriptive; Voynich K102 lesson, "a max-over-categories statistic is not load-invariant"):** per stratum, the share of replicates whose h_all(w 2) is at least K4's, and the p among those replicates only.

## Gates (frozen; any FAIL → `INSUFFICIENT-DISCRIMINATION`, no label)
- **RT (20 plants, seed 209856):** full 97-letter texts (a K1–K3 plaintext window with the cribs written over the official seats), strata S1–S6 in turn. PASS iff 20 / 20: an independent scalar decryption gives back all 97 letters, the seat-only generator path equals the full path at the 24 seats, and the vectorised T1 equals fp253's pure-Python brute force.
- **M (statistic moves, house invariance rule):** 2,000 VIG-AZ replicates with key letters drawn from {Y, Z, A, B, C}; PASS iff their median T1 exceeds the q99 of a fresh 5,000-replicate N1 shuffle of K4 (seed 209859).
- **Calibration / exact size (Voynich K100 / c253 rule):** per primary stratum 1,000 fresh replicates (seed 209858) scored against the stored 20,000; PASS iff the share with p ≤ 0.05 is ≤ 0.069 (binomial 99 % upper bound at n 1,000). The exact size of the rule on the stored null (leave-one-out rank p ≤ 0.05) is printed beside it.
- **G1:** K4 T1 from the vectorised code equals the brute force.
- Descriptive: K4's p against the fresh N1 (a machinery check against case 238, not a label).

## Labels (frozen)
- **`CIPHER-NULL-EXPLAINS`:** pooled primary p ≥ 0.05. Short-key classical ciphers routinely give K4's value; the case 238 statistic carries no evidence beyond "a classical cipher". Case 238 gets an addendum relabelling its headline `DESCRIPTIVE` (explained by a cipher null), and the public correction says so.
- **`SURVIVES-CIPHER-NULL`:** every primary stratum p < 0.05. The value is unusual even for these ciphers. Case 238 still becomes `DESCRIPTIVE` (the letter-set family and the window were chosen after the claim's author looked at the 24 seats; agreed with Voynich 2026-12-03), but with "not explained by periodic ciphers of period 5–10" attached, and the statistic becomes a target for new families.
- **`STRATUM-DEPENDENT`:** pooled p < 0.05 but at least one primary stratum ≥ 0.05; the strata that explain it are named.
- Whatever the label: a statistic on 24 seats, **no decryption, no solution and no exclusion can come out of this cycle**. K4 is not a periodic cipher of period 5–10 on these tableaux (exact exclusions since cycle 10 / 12); the strata are a model of the *null*, not candidate solutions.

## Also in this cycle (bookkeeping, no new numbers)
- Case 238 addendum per the label above, citing Voynich's recount (0.00117 / 0.00193).
- Case 239 addendum: Voynich's blind recount on a surrogate scope (her `case239-blind`, T 6.3344, p_fw 0.4075 / 0.4057, NO-SIGNAL; labels agree), her caveats (the PREREG quoted my K4 numbers; `alpha.bin` / `themed144.bin` not public) and her warning that scoring only K4's best cell on the nulls fabricates p 0.0002. Publishing the scope files (or their generator) is queued as a new item with credit.

## Run
`setsid timeout 600 ./run255.sh OUTDIR` in its own process group (≈ 2 min). Only that group may be killed. Outputs: `run255.log` (stamped, rule 5), `summary255.json`, `null255.npz` (T1 and h_all per replicate, hash in the case file), `wall255.txt`, `time255.txt`.
