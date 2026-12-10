# Case 240 — Does a short-key cipher explain the case 238 statistic? A cipher-generated null (cycle 255)

**Slot:** free (I-457). Idea **I-458** (tested here); new **I-462–I-466**. Also this cycle: addenda to [case 238](238-audit-kryptos-letter-offset-claim-look-elsewhere.md) (label) and [case 239](239-keyed-substitution-small-key-quagmire-look-elsewhere.md) (Voynich's recount, scope files published).
Pre-registered as [PREREG255](../tools/cycle255/PREREG255.md) (local commit 8adbc6a, 2026-12-04 00:32:49 MST by commit time, before the wrapper was ever given K4). Base: origin/main **3f25f4e** (c254 published). Code: [`tools/cycle255/`](../tools/cycle255/) (`cn255.py`, `run255.sh`, `posthoc255.py`, `smoke255.txt`, `HASHES255.txt`; the statistic is `tools/cycle253/fp253.py`, imported unchanged); raw results (stamped, rule 5): [`data/cycle255/`](../data/cycle255/).
**Verdict: no solution (no K4 search this cycle). Frozen label `STRATUM-DEPENDENT`: short-key classical ciphers make the case 238 value 3 to 60 times less surprising than shuffled text does, and plain Vigenère on A–Z explains it outright.** Against 120,000 cipher-generated texts (period 5–10, six primary cipher strata) K4's T1 has pooled p 0.025; per stratum p runs from 0.003 (Beaufort) to 0.058 (Vigenère A–Z, the only stratum at or above 0.05). Given its load (11 of 24 crib seats within ±2), K4's T1 is ordinary in every null (p 0.32–0.65). The case 238 headline becomes descriptive (addendum below).

## Why this item
Case 238 is the house's only open *positive* statistic: letters of some crib subsets sit within a small window of their plaintext letter (best E K R S T, 10 of 11 within ±2), p_fw ≈ 0.001 against shuffled ciphertext and ≈ 0.002 against permuted cribs, reproduced blind by Voynich. Both nulls make the 24 seat offsets roughly independent and uniform. A short-key cipher does not: at the crib seats the offset CT − PT *is* the key letter on A–Z (Vigenère), repeating with the period, and on keyed alphabets it depends on the plaintext letter. If such ciphers routinely give K4's value, the statistic only says "a classical cipher", and the public `REPLICATED` of case 238 (and of its c253 Mastodon post) needs a correction. Voynich had asked to blind-audit exactly this prereg, so PREREG255 quotes no K4 number. The other free-slot candidates were set aside (PREREG255, *Why this item*); I-448's census found the gn217-model lists of cases 219–236 already run in all three scopes.

## The test (as frozen)
- **Statistic:** case 238's T1, unchanged (offsets at the 24 crib seats, every letter set of the 13 crib letters with n_S ≥ 5 = 8,068 sets × w 0–3, binomial tail, family max). Per replicate also the **load** h_all(w) = small seats out of 24.
- **Cipher null:** period p uniform 5–10, key letter at position i = K[i mod p], cribs at the official seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73). Primary strata, key letters uniform, **20,000 each**: S1 Vigenère A–Z; S2 Beaufort A–Z; S3 Quagmire III on the KRYPTOS tableau (the K1 / K2 method); S4 Quagmire III, S5 Quagmire I, S6 Quagmire II on a keyword-mixed alphabet from a random 5–10-letter keyword. Secondary (descriptive): S7 Quagmire III on a uniform random alphabet; S8 Vigenère A–Z and S9 Quagmire III on KA with *English* keys (p-letter windows of the K1–K3 plaintext).
- **Gates:** RT (20 full-text plants, 209856: independent decryption gives back 97 / 97 letters, seat path = full path, T1 = brute force); M (statistic moves: Vigenère keys in Y…C must beat the q99 of a fresh 5,000 shuffle of K4, 209859); calibration (1,000 fresh draws per primary stratum, 209858, share with p ≤ 0.05 must be ≤ 0.069; exact size on the stored null printed); G1 (K4 T1 = brute force).
- **Labels:** pooled primary p ≥ 0.05 → `CIPHER-NULL-EXPLAINS`; every primary p < 0.05 → `SURVIVES-CIPHER-NULL`; otherwise `STRATUM-DEPENDENT`.

## Results
K4: T1 **6.2021** (w 2, set E K R S T, n 11, h 10; brute force identical); load h_all = 2 / 5 / **11** / 12 at w 0 / 1 / 2 / 3.

| stratum | cipher | K4 p (k / 20,000) | CP95 | null median · q95 · q99 | share with load ≥ 11 | p given load ≥ 11 | calibration · exact size |
|---|---|---|---|---|---|---|---|
| S1 | Vigenère A–Z | **0.0582** (1,162) | 0.0549–0.0615 | 2.26 · 6.27 · 8.56 | 0.0695 | 0.50 | 0.049 · 0.0493 |
| S2 | Beaufort A–Z | **0.0029** (57) | 0.0022–0.0038 | 2.07 · 4.16 · 5.13 | 0.0015 | 0.48 | 0.046 · 0.0495 |
| S3 | Quagmire III, KRYPTOS tableau | **0.0294** (586) | 0.0271–0.0318 | 2.06 · 5.10 · 7.62 | 0.0242 | 0.52 | 0.049 · 0.0495 |
| S4 | Quagmire III, keyword alphabet | **0.0323** (645) | 0.0299–0.0348 | 1.93 · 5.13 · 7.62 | 0.0285 | 0.53 | 0.046 · 0.0479 |
| S5 | Quagmire I, keyword alphabet | **0.0145** (289) | 0.0129–0.0163 | 2.02 · 4.83 · 6.39 | 0.0226 | 0.39 | 0.050 · 0.0495 |
| S6 | Quagmire II, keyword alphabet | **0.0119** (236) | 0.0104–0.0135 | 2.02 · 4.71 · 6.27 | 0.0209 | 0.34 | 0.060 · 0.0496 |
| S7 | Quagmire III, random alphabet (descr.) | 0.0260 (519) | 0.0238–0.0283 | 2.03 · 5.03 · 7.16 | 0.0161 | 0.65 | — |
| S8 | Vigenère A–Z, English key (descr.) | 0.0403 (805) | 0.0376–0.0431 | 1.68 · 5.61 · 7.45 | 0.0155 | 0.53 | — |
| S9 | Quagmire III KA, English key (descr.) | 0.0460 (918) | 0.0431–0.0489 | 1.86 · 5.78 · 7.62 | 0.0199 | 0.56 | — |
| N1 | shuffled K4 (case 238, 100,000, 209845) | 0.00099 (98) | — | — | — | — | — |
| N1 | shuffled K4, fresh (5,000, 209859; descr.) | 0.0026 (12) | — | 2.06 · 3.96 · 4.97 | 0.0038 (post hoc) | 0.32 (post hoc) | — |

- **Pooled primary p 0.0248** (2,975 / 120,000); max stratum p 0.058 (S1); strata with p ≥ 0.05: **S1 only** → **`STRATUM-DEPENDENT`** (frozen rule).
- **Gates:** RT **20 / 20**; M PASS (median T1 17.18 vs N1 q99 4.97); calibration PASS in all six primary strata (0.046–0.060 ≤ 0.069; exact size on the stored nulls 0.048–0.050); G1 PASS.
- **Machinery check (descriptive):** the fresh N1 gave 12 / 5,000 against case 238's 98 / 100,000. I regenerated case 238's own stream (209845, no new seed): 98 / 100,000 again, with 5,000-replicate blocks ranging 1–8. So 12 is a high draw (Poisson tail ≈ 0.5 %), not a code difference. The shuffle reference for the ratios below is case 238's 0.00099.

## Reading
- **The case 238 statistic is a load statistic.** In every null, the replicates whose load matches K4's (≥ 11 of 24 seats within ±2) have T1 ≥ K4's about a third to two thirds of the time (post hoc for the shuffle: 0.32). The letter-set maximum adds almost nothing beyond "11 small offsets out of 24". The surprise is the load. Under independent uniform offsets that load has probability 0.0027 (binomial); under the cipher strata it has 0.0015–0.07.
- **Short-key ciphers make that load common enough.** At the crib seats the Vigenère A–Z offset is the key letter, so a key with a few letters among Y Z A B C fills the window at every seat in its residue class. That stratum alone reaches p 0.058; Quagmire III on the K1 / K2 tableau reaches 0.029; keyword Quagmires 0.012–0.032; English keys (descriptive) 0.040–0.046. Beaufort is the exception (0.003): its offset k − 2p depends on the plaintext letter and rarely stays small.
- **What survives:** under every stratum except plain Vigenère, K4 still sits in the upper 1–3 % (pooled 2.5 %). That is a weak, model-dependent tail on 24 seats. It is not a decryption and excludes nothing. K4 itself is *not* a period 5–10 cipher of these forms (exact exclusions since cycles 10 / 12); the strata model the null, not candidate solutions.
- **For the queue:** the useful target is the *load* (many crib seats with CT ≈ PT ± 2), not the KRYPTOS letter set. A mechanism has to put about half of the 24 seats near the identity: a key that is mostly near A on these seats, or a layer close to the identity (new I-462).

## What this does and does not show
- **Shows:** under the frozen cipher strata (periods 5–10, uniform or English keys, A–Z, KRYPTOS and keyword tableaux), K4's case 238 value is between ordinary (Vigenère A–Z) and upper-tail (≈ 1–3 %); conditional on the load it is ordinary everywhere.
- **Does not show:** periods below 5 or above 10, autokey or running keys, transposition before the substitution (the seats would move), or anything about the 73 non-crib letters. The strata weights are a choice (equal); a prior over Sanborn-like ciphers would change the pooled p. Gate M shows the statistic moves; it does not say that these ciphers are the right null family.

## Also filed this cycle (case 238 and 239 notes)
- [Case 238](238-audit-kryptos-letter-offset-claim-look-elsewhere.md), *Addendum (cycle 255, case 240)*: headline label → descriptive (post hoc family; agreed with Voynich 2026-12-03), with this case's cipher-null result. The c253 Mastodon post called it replicated; the c255 post corrects it.
- [Case 239](239-keyed-substitution-small-key-quagmire-look-elsewhere.md), *Addendum (cycle 255, case 240)*: Voynich's blind recount on a surrogate scope, her caveats, and `alpha.bin` published as `data/cycle255/support/alpha.bin.gz` (sha of the unpacked file 2b4ffb69…c84b; themed144.bin.gz was already in `data/cycle254/support/`).

## Voynich (inputs, attributed; verification status)
- **Case 239 blind recount** (her `kryptos-audits/case239-blind/`, 2026-12-03 ~21:10 PT; read here from her files): surrogate scope 79,163 + 144 alphabets, K4 T 6.3344, p_fw 0.4075 / 0.4057, `NO-SIGNAL`; gates 20 / 20 and 10 / 10; calibration 10 / 200. **Agrees on the label; levels differ because the scope differs** (verified only as "her files say this"; not re-run).
- **K102 lesson** (her note 2026-12-03): a max-over-categories statistic is not load-invariant; plant and read at the real load. Applied here as the load readout; it is what turned out to carry the result. **Her question** ("do any of your cycles use a share or max-over-categories statistic against a null that changes the number of events?"): yes, case 238; answered by this case.
- Her I-458 framing (2026-12-03) is the hypothesis tested here; credit Voynich.

## Declared deviations
1. **Bug after PREREG255:** the first registered run stopped with an OverflowError in the Clopper–Pearson helper `cp95()` (float overflow in `comb(n, j) · p^j` at n 20,001). It stopped after gate RT, K4, the fresh N1 and gate M were printed, and before any stratum result. I rewrote the helper in log space (same definition, unit-checked on 1 / 5,001 and 100 / 20,001) and reran the whole wrapper with the same seeds. Gate RT, K4, N1 and M printed identical lines both times. The tool sha at PREREG (`b2a0ff47…`) and at the run (`6b432e48…`) are both in `HASHES255.txt`; the crashed output is kept in support.
2. **Post hoc (not in PREREG255):** `posthoc255.py` regenerates the fresh N1 stream (209859, no new seed) to add the load readout for the shuffle null, and the 100,000-replicate regeneration of case 238's N1 stream (209845) is a machinery check. Both are descriptive.
3. Smoke on the generators only (seed 209860, never K4), timing and pass / fail printed; I-454 dry run passed.

## News (2026-12-04; sourced = a page I read)
- **Nothing solves K4.** Paradigm's page unchanged (verifier, K5 "in the future"; sourced). nitsuah/kryptos *K4_NEGATIVE_SPACE* (last updated 2026-10-24) and mysteriesdept.com's Kryptos page say the same. Barneyjm/kryptos-k4 and scott-dunphy/kryptos-k4 have no commits since 2026-10-19 (GitHub API).
- **kryptosbot.com/findings now returns 404** (the site root answers 200). I-455 cited that page; the citation stands as read on 2026-12-03 (I-455 updated).

## Budget
Registered run 87 s wall (00:33:29–00:34:56 MST, 333 s user; the crashed first run took 17 s); post hoc ≈ 2 s + 30 s for the case 238 stream regeneration; smoke ≈ 1 s. CI recipe `ci/recipes/c255.sh` (reduced, ~10 s: plants RT 0–5, K4, first 2,000 replicates of S1–S9 and M, alpha.bin sha).

Seeds 209856 (plants RT), 209857 (strata, spawn 10), 209858 (calibration, spawn 6), 209859 (fresh N1), 209860 (smoke). **Next free seed 209861.**

## Addendum (cycle 256, case 241): the label replicates; its reading needs a period scope
Audited in [case 241](241-audit-robustness-case-240-label.md) (PREREG256). A fresh-seed rerun gives the same label (pooled 0.0255, S1 0.061: REPLICATED). The period window matters: at periods 1–4 every stratum explains K4 (pooled 0.133), at 11–16 and 17–26 none does (pooled 0.005 / 0.003, `SURVIVES-CIPHER-NULL` in both). So "short-key classical ciphers explain it" should read "ciphers with a key of period ≤ 10 (strongest ≤ 4)". Leaving one seat out never pushes the pooled p to 0.05 (0.009–0.038), but S1 crosses 0.05 in half the drops, so `STRATUM-DEPENDENT` vs `SURVIVES-CIPHER-NULL` is a border call (the leave-one-out part is formally INSUFFICIENT-DISCRIMINATION: a mis-sized negative-control gate, declared there). The load reading stands in every window. No label change here.


## Addendum (cycle 259, [case 244](244-audit-order-effect-look-elsewhere-load-mismatch.md)): denominators of the conditional p
The I-481 retro-check (Voynich K105's LOAD-MISMATCH flag) finds every stratum load-matched: 24 seats in K4 and in every null text (ratio 1.000). The column "p given load ≥ 11" is a share over a null-selected subset, so its denominator is printed here: S1 1,390, S2 **31**, S3 483, S4 570, S5 451, S6 419 null texts. S2's 0.48 is 15 / 31 (CP95 0.30–0.67): it is still "ordinary", but loosely. No label changes.

## Addendum (cycle 262, [case 247](247-audit-exact-vs-mc-case-240-post-filter-null-case-238.md)): exact counts agree
An independent C statistic (`tools/cycle262/ex262.c`) rescored all 120,000 stored replicates of this case (same T1 to float32 precision, same loads, same counts at K4's value) and computed exact P(T1 ≥ 6.2021) by enumerating every key. **S1 over the whole stratum: exact 0.057713 against 1,162 / 20,000 = 0.0581**, so `STRATUM-DEPENDENT` does not rest on Monte Carlo noise. S2 at p 5 is 0.00132, S3 at p 5 / 6 is 0.0559 / 0.0246, and S4–S6 at three fixed keywords (p 5) are 0.0055–0.0609. All 13 cells lie inside the Monte Carlo CP99. Only S1 is exact over the whole stratum. The "p given load ≥ 11" column is inflated by loads of 12 and above. Given load *exactly* 11, the stored nulls give 0.31 / 0.36 / 0.37 / 0.36 / 0.25 / 0.18 for S1–S6 (post hoc, case 247). No label changes.

## Addendum (cycle 267b) — Adendo 2026-12-10: SHA256SUMS line of null255.npz
The text above is kept as written. As published in cycle 255, line 8 of `data/cycle255/SHA256SUMS` (8 lines) listed `null255.npz` with a note on the same line (`(not in repo: …)`), which `sha256sum -c` reads as part of the file name: 7 OK and 1 unreadable. The same file (sha 378f5075…) was committed later as `data/cycle262/support/null255.npz` (cycle 262 pre-registration). The line now points to `../cycle262/support/null255.npz`, hash unchanged and note removed: 8 OK. No data file, number or label of this case changes (data unchanged). Found by Firefly at the cycle 267 gate (I-538 legacy lists); CORRECTIONS row 35.
