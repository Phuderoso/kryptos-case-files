# Case 254 — An alphabet-free bound for a periodic key plus a near-identity tremor, behind any two mixed alphabets (cycle 272)

**Slot:** new family (I-550: 272 must be a new family). Idea **I-508** (tested here); new **I-554–I-555**. Pointer I-550 assigned 272 to a new family.
Pre-registered as [PREREG272](../tools/cycle272/PREREG272.md) (local commit a214706, 2026-12-11 00:19 MST, before `afb272.py run --k4` ever read K4; tests and a smoke run on random texts only; K4 only by explicit `--k4` flag, I-545). Base: origin/main **5a5f8b2**. Code: [`tools/cycle272/`](../tools/cycle272/) (`afb272.c`, `afb272.py`, `run272.sh`, `HASHES272.txt`); raw results: [`data/cycle272/`](../data/cycle272/).

**Verdict: no solution.** Case 248 closed a periodic key with a ±w tremor behind four keyword alphabets. This case drops the alphabets: for **any** two permutations of the alphabet (26!² pairs, either sign, either key order), every key class's crib seats form a bipartite graph in which each letter has at most 2w + 1 distinct partners among the seats that fit; the best such sub-graph (a max-weight b-matching) upper-bounds the load. K4's best relaxed load M over all 330,131 frames excludes every configuration with e ≤ 23 − M exceptions on the 24 crib seats. The bound is only informative in two (p, w) cells: **p 1, w 0: M = 18, so any monoalphabetic-with-shift configuration needs ≥ 6 exceptions (e ≤ 5 excluded); p 2, w 0: M = 23, so no exception-free two-letter key (e = 0 excluded)** → `EXACT-EXCL` in those two cells within the model. In the other 102 of 104 (p, w) cells (every p ≥ 3 at w 0, every p at w ≥ 1) the relaxed load reaches 24 for K4 and for shuffled texts alike → `INSUFFICIENT-DISCRIMINATION`: this case does **not** exclude longer periods or wider windows for arbitrary alphabets. The direct-frame statistic is `NO-SIGNAL` (min-p 0.0275 over 208 cells, family p 0.109).

## Why this item
Cases 245 and 248 enumerated alphabets (A–Z, KRYPTOS, PALIMPSEST, ABSCISSA). An outside reader can fairly say that other keyword alphabets remain; there are 26! per side. I-508 asks whether the crib seats alone can bound the load without choosing alphabets. The answer is yes in a simple form (below), with a cost the PREREG declared in advance: the relaxation forgets that the letters of different classes share the same alphabet maps, so it is exact only for p = 1, w = 0 and loose beyond. Chosen over I-387 (extended already by cases 225 / 251), I-403 / I-336 (need a primary-source read this cycle did not have) and Trifid (case 231).

## The test (as frozen)
In class r the seats (c, pt) need Ci[c] − Pi[pt] (V) or Ci[c] + Pi[pt] (B) in a window of 2w + 1 residues. Pi and Ci are injective, so a cipher letter that appears with k distinct plain letters in one class needs k distinct Pi values inside that window: k ≤ 2w + 1; same for a plain letter. Relaxed load of a class = the largest number of seats (a repeated (c, pt) pair counts every seat) whose distinct-pair sub-graph has degree ≤ b = 2w + 1 on both sides: a max-weight b-matching, exact by min-cost flow. Cell load = Σ over classes; order PT (class i mod p) or carved (S[i] mod p); frames = identity + 165,065 bank rows + inverses. The sign and the alphabets do not enter, so the relaxed load is ≥ the true load for every alphabet pair and both signs. For p = 1, w = 0 it is also attained (any partial bijection extends to alphabets), so that cell is exact for all alphabets.

## Results
Gates: **R** 40 / 40 (scipy MILP, a different algorithm, against the C kernel in all 208 cells); **P** 2,000 / 2,000 plants with random-permutation alphabets (relaxed ≥ true ≥ 24 − e; relaxed = true in 776, so the relaxation is loose in 61 %: reported, not hidden); **D** 40,320 / 40,320 (relaxed ≥ case 248's exact load for all 12 keyword pairs). Wall 3 min 34 s.

**Part A exact** (K4's M, larger of the two orders; all frames):

| p, w | M | excluded exceptions | frame | null bite (20 shuffles, all frames) |
|---|---|---|---|---|
| 1, 0 | 18 | e ≤ 5 | 98,589 | 20 / 20 below 24, nulls 17–18 (CI 0.83–1.00) |
| 2, 0 | 23 | e = 0 | 103,065 | 20 / 20, nulls 22–23 (CI 0.83–1.00) |
| ≥ 3, 0 and every p at w ≥ 1 | 24 | none | — | 0 / 20 (CI 0.00–0.17) |

First p with M = 24: **3 / 1 / 1 / 1** for w 0 / 1 / 2 / 3. Cells with M = 24: 102 of 104. For comparison, case 248 (four fixed alphabets) reached e ≤ 14 at p 1, w 0 and e ≤ 7 at p 7, w 0; the price of dropping the alphabets is that everything beyond p 2 is lost.
- Size gate: the "bite probability" (shuffled texts with maximum < 24) has a 95 % Clopper–Pearson interval above 0.5 only for (1, 0) and (2, 0); the other 102 cells have its interval entirely below 0.17, so they are labelled `INSUFFICIENT-DISCRIMINATION` whatever K4 does. n = 20 is small: no tail claim from it.
- K4 ties the top of the null range in both informative cells (18 against 17–18; 23 against 22–23). That is not a signal.

**Part D (identity frame, K4 vs 10,000 shuffles, 208 cells):** K4 loads 13 at (p 1, w 0) (null mean 12.95, p 0.74) and 18 at (p 2, w 0) (null mean 17.79, p 0.60). Smallest per-cell p 0.0275; family p **0.109** → `NO-SIGNAL`.

**Part E:** not applicable (declared in the PREREG): the relaxation has no alphabet, so there is no decryption to score with quadgrams; the 24 known plaintext letters are the test itself.

## Reading
- Any simple substitution with a shift key (p 1, w 0) cannot sit behind K4 on any of 330,131 frames unless at least 6 of the 24 crib seats are wrong, for every possible alphabet. A two-letter key (p 2, w 0) with no exception is excluded for every alphabet pair.
- Beyond that the crib has too few seats: p ≥ 3 classes of ~8 seats each admit a matching that uses all 24 seats even for shuffled text. This is the crib-testability limit again (case 245 / 248), harder here because nothing ties the classes together.
- Where the limit sits, the natural fix is to couple the classes (a potential-consistency bound over the shared alphabets): I-554.

## Scope (what is not covered)
Anything with p ≥ 3 at w 0 or any p at w ≥ 1 (empty bound). Frames outside the 165,065-row bank and inverses. Exceptions off the cribs (invisible by construction). Non-additive keys (Gromark, Trifid, autokey). The literature was not searched this cycle (the connector is read-only and the question here was an own-construction bound); no claim about prior work is made.

## Deviations (declared)
- **Post-registration code change** (HASHES272): the family-p tail count was a nested Python loop too slow for 10,000 × 208; replaced with `searchsorted` (same values; the smoke run gave family p 0.104 before and after). The first K4 launch was killed in that step before it wrote results; the run reported here is the second launch. The default bank path in the source was also changed to a home-relative default (no house path in the source).
- The PREREG reserves seed 209984 for a subset that was not needed (all frames used); next free seed is **209987**.
- OpenRouter connector unavailable this cycle (its server failed to start): no free-model questions were used; the news check used web search (no new solution claims; Paradigm / glthr / Cabal Watch items already known).

## Run
`setsid timeout 600 ./run272.sh OUTDIR` in its own process group: 3 min 34 s wall. Reduced CI: `bash ci/recipes/c272.sh` (~12 s, no support bank: fast controls and K4's 208 identity-frame relaxed loads, identical to `data/cycle272/ci272_ref.txt`).
