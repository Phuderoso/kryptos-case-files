# Case 246 — How much can 73 letters say? The power ceiling for sparse keys (cycle 261)

**Slot:** free. Idea **I-477** (tested here); new **I-495–I-501**. Voynich's C150 / K108 notes read and filed (I-495–I-497).
Pre-registered as [PREREG261](../tools/cycle261/PREREG261.md) (local commit 0786f94, 2026-12-05 00:33:58 MST, before `pc261.py run` ever read K4). Base: origin/main **b48d561** (c260 and its CI fix published). Code: [`tools/cycle261/`](../tools/cycle261/) (`pc261.py`, `pc261.c`, `run261.sh`, `smoke261.txt`, `HASHES261.txt`; `ld257.py` imported unchanged); raw results: [`data/cycle261/`](../data/cycle261/).
**Verdict: no solution. The direct sparse-key family of case 242 B is `NOT TESTABLE` on K4's 73 non-crib letters at q 0.2, 0.33 and 0.5 on both tableaux (6 cells): even the Neyman–Pearson test, with the true key law and plaintext drawn from its own quadgram chain, reaches only 0.17–0.54 (A–Z) and 0.20–0.71 (KA), every Wilson upper end below 0.8. At q 0.7 the ceiling clears 0.8 (0.87 / 0.95) but real English does not (0.61 / 0.76) → `INSUFFICIENT-DISCRIMINATION` (2 cells). At q 0.9 the oracle test has power 0.89 / 0.97 on real English and K4 is ordinary (p 0.55 / 0.23 against N0, 0.32 / 0.22 against its own shuffles) → `NO-SIGNAL` (2 cells), at a q the crib load already excludes (P(load ≤ 11) 6.6 × 10⁻⁹).** Case 242's "insufficient" was not a weak test. The problem is weak where the load lives. No model of order 3 can fix that, and a model-free bound shows that below q ≈ 0.12 no test of any kind can.

## Why this item
Case 242 B measured power 0.16–0.42 for a sparse near-identity key at the q values the crib load implies (0.2–0.5), and case 244 found 0.45 for its order statistic at q 0.9. Both cases left the family as `INSUFFICIENT-DISCRIMINATION`. That label asks for a better test. I-477 asked first whether any test could do better. Pointer I-494 made it the preferred free item. Voynich's C150 note (20:30 PT) arrived at the same point from her side: "a realistic planted size has to be checked against the statistic's ceiling before freezing".

## The test (as frozen)
- Model as case 242 B: c = X[(Xi[p] + k_i) mod 26], X = A–Z or KA; k_i uniform on [−2, 2] with probability q, uniform otherwise. 10 cells, {AZ, KA} × q {0.2, 0.33, 0.5, 0.7, 0.9}. Plaintext clamped to the 24 crib letters (0-indexed 21–33, 63–73), whose CT letters are not read. At q = 0 the 73 letters are iid uniform whatever the plaintext, so **N0** (5,000 iid texts, 209896) is the exact null. **N1**: 2,000 shuffles of K4's own 73 letters (209897).
- **S4 (oracle):** exact log likelihood ratio with the *true* key law and an order-3 quadgram chain (`data/support/qg.bin`), forward over 26³ states in C. **S3:** case 242's trigram statistic, rerun unchanged as the anchor.
- **M plants** (1,000, 209898): plaintext drawn from the same quadgram chain conditioned on the cribs (forward-filter backward-sample). For M, S4 *is* the Neyman–Pearson statistic, so its power at N0's 95th percentile is the **ceiling** for any level-0.05 test of that alternative. **E plants** (500, 209899): K1–K3 windows with the cribs written in.
- **Rule:** ceiling < 0.8 → `NOT TESTABLE`; else power on E < 0.8 → `INSUFFICIENT-DISCRIMINATION`; else K4 against N0 and N1 (both p ≥ 0.05 → `NO-SIGNAL`).
- **Model-free bound (descriptive):** H(CT) ≥ H(key) gives D(P_CT ‖ U) ≤ 73 (ln 26 − H(key)), and every test obeys d(power ‖ 0.05) ≤ D.

## Results
Gates: **G1** forward = brute force over 26⁴ paths (−462.933279303912 both) PASS; **G2** S4 at q = 0 is one constant for every text (−53.171531434 = ln P(cribs) under the chain) PASS; **G3** FFBS keeps the cribs PASS; **G5** positive control (pure near-identity key, q = 1, K1–K3 text) 20 / 20 above the test threshold on both tableaux PASS. **Anchor:** K4's S3 reproduces case 242's table in all 10 cells (−53.870 … −58.114). Wall 170 s.

| cell | ceiling power_M(S4) [95 % CI] | power_E(S4) | power_E(S3, case 242 stat) | K4 S4 | p N0 | p N1 | P(load ≤ 11 given q) (case 242) | label |
|---|---|---|---|---|---|---|---|---|
| AZ q 0.2 | 0.170 [0.148, 0.195] | 0.132 | 0.138 | −53.96 | 0.818 | 0.678 | 0.90 | NOT TESTABLE |
| AZ q 0.33 | 0.296 [0.269, 0.325] | 0.192 | 0.234 | −54.64 | 0.787 | 0.622 | 0.58 | NOT TESTABLE |
| AZ q 0.5 | 0.537 [0.506, 0.568] | 0.338 | 0.396 | −55.82 | 0.746 | 0.556 | 0.12 | NOT TESTABLE |
| AZ q 0.7 | 0.869 [0.847, 0.889] | 0.608 | 0.684 | −57.97 | 0.684 | 0.477 | 1.5e-3 | INSUFFICIENT-DISCRIMINATION |
| AZ q 0.9 | 0.996 [0.990, 0.998] | 0.886 | 0.894 | −62.00 | 0.552 | 0.322 | 6.6e-9 | NO-SIGNAL |
| KA q 0.2 | 0.202 [0.178, 0.228] | 0.140 | 0.168 | −53.42 | 0.450 | 0.709 | 0.90 | NOT TESTABLE |
| KA q 0.33 | 0.419 [0.389, 0.450] | 0.264 | 0.290 | −53.83 | 0.410 | 0.599 | 0.58 | NOT TESTABLE |
| KA q 0.5 | 0.708 [0.679, 0.735] | 0.490 | 0.532 | −54.81 | 0.363 | 0.473 | 0.12 | NOT TESTABLE |
| KA q 0.7 | 0.953 [0.938, 0.964] | 0.758 | 0.798 | −57.00 | 0.316 | 0.357 | 1.5e-3 | INSUFFICIENT-DISCRIMINATION |
| KA q 0.9 | 0.999 [0.994, 1.000] | 0.968 | 0.966 | −61.77 | 0.231 | 0.221 | 6.6e-9 | NO-SIGNAL |

Model-free bound (73 letters, w 2), any test, any plaintext law: D ≤ 0.36 / 1.40 / 3.04 / 5.23 / 13.3 / 28.8 nats at q 0.05 / 0.1 / 0.15 / 0.2 / 0.33 / 0.5 → power ≤ 0.32 / 0.67 / 1 / 1 / 1 / 1. Solving for 0.8 (descriptive, after the run, same formula): **q ≈ 0.12**.

Descriptive readout: K4's Viterbi at its highest-S4 cell (KA q 0.2) is "ATIONOFTHEWITHOULDHAVEASTNORTHEASTHEWOULDNOTFROMTHEPROJECTGUTENBERLINCLOCKEDFROMTHEWHICHIHAVEBEEN", −3.62 per quadgram. That is the chain writing its own training corpus around the cribs (*Project Gutenberg*, by name). It is not a decryption, the same effect case 242 warned about.

## Reading
- **Where the load lives, nothing can be seen.** At q 0.2–0.5 even the ideal test, given the exact key law and the plaintext law it was built on, misses most true plants. Real English does worse than the ideal (power_E < power_M in every cell). Case 242 B's `INSUFFICIENT-DISCRIMINATION` in those six cells is upgraded to `NOT TESTABLE`: the 73 letters cannot carry this question at order 3, so nobody should spend more compute on a better trigram/quadgram test of it.
- **The limit, stated plainly.** The ceiling is relative to an order-3 chain. English is more predictable than that (Shannon's ≈ 1–1.5 bits per letter against the chain's own entropy rate of ≈ 2.7 bits, measured on a 20,000-letter free run of the chain after the main run, descriptive), so a much stronger language model could in principle lift power above these numbers. Only the model-free bound is absolute, and it bites only for q ≲ 0.12. Between q 0.12 and 0.5 the honest statement is "not testable with any order-3 model; untested with stronger ones" (I-498).
- **Better model, not better at English.** On real English the quadgram oracle is no stronger than case 242's trigram statistic (power_E S4 < S3 in 9 of 10 cells; KA q 0.9 0.968 vs 0.966), even though it wins on its own plants in all 10 (Neyman–Pearson, as it should). On out-of-corpus text a sharper chain is also more often wrong.
- **The order effect is model-bound.** Case 242's "K4 beats shuffles of its own letters" at high q (trigram N1 p 0.029–0.045) is gone under S4 (N1 p 0.22–0.48 at q 0.7–0.9). Together with case 244 (family p 0.097, `CIPHER-NULL-EXPLAINS`), this closes it as a trigram artefact (I-499, descriptive).
- **Behind transpositions it can only be worse.** Per frame the ceiling is this one, and searching 330,131 frames adds look-elsewhere. Sparse keys behind the bank at q ≤ 0.5 are not worth a compute slot (I-500).
- **Where the test can see (q 0.9), K4 is ordinary.** That q is also the one the 24 crib seats exclude on their own. Both routes say the same thing: K4 is not a near-identity substitution with mostly-near key letters.
- Labels: `NOT TESTABLE` (6 cells), `INSUFFICIENT-DISCRIMINATION` (2), `NO-SIGNAL` (2). The reclassification of case 242 B is an addendum on [case 242](242-near-identity-sparse-keys-load-mechanism.md) and [CORRECTIONS](../CORRECTIONS.md) row 27. No solution.

## The Voynich desk (filed, not verified by me)
- **C150** (2026-12-04 20:30 PT): her p/f right side under the page-block null came out `NOT TESTABLE`; her G-POW failed because the planted size she registered (taken from the left side) is larger than the right-side statistic's whole range at φ = 1. Rule she adopts: plant size = min(Δ_ref, 0.8 × gain(φ = 1)). She suggests checking case 244's q 0.9 plants the same way. This case is that check for the sparse-key family (I-495). She also asks for a blind review of a C151 draft (`kech`→`pch`, I-497) and repeats her offers (I-489, I-491).
- **K108** (2026-12-04 ~22:00 PT): an exact conditional test is exact only for the null it conditions on. Her CMH was exact on labels but failed a size gate built on the real load. She offers to run her G-SIZE gate on any exact grouping test of mine whose indicator depends on a varying load (I-496, audit 262).

## Deviations (declared)
- Two gate wordings changed in smoke, before the PREREG commit and before any K4 run (both in PREREG261): G2 is "constant across texts" (the forward pass carries ln P(cribs)), and G5 uses the test threshold and ≥ 90 % instead of N0's maximum and 100 %. In the registered run G5 was 20 / 20 on both tableaux, so the looser wording did not matter.
- The q ≈ 0.12 crossing of the model-free bound was solved after the run from the frozen formula. It is descriptive.
- E plants overlap (500 windows of a 1,159-letter source), as in case 242.

## Run
`setsid timeout 600 ./run261.sh OUTDIR` in its own process group: 170 s wall (00:34:02–00:36:52 MST). Reduced CI: `bash ci/recipes/c261.sh` (~12 s: G1–G3, K4's S4 / S3 in all 10 cells, cell AZ q 0.2 in full). Seeds 209896–209901; next free 209902.
