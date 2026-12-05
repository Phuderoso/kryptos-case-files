# PREREG262 — Audit: exact vs Monte Carlo for case 240's cipher strata (I-489, Voynich C149); case 238 against the post-filter null (I-490 / I-496, Voynich K107 / K108); positive probes for the wire (I-487) (cycle 262, audit slot)

Written and committed **before** `au262.py run` is ever executed. The tool has only been run in `smoke` mode (seed 209907): a Vigenère A–Z draw stands in for K4, and K4 is never scored (`smoke262.txt`). The K4 numbers cited below (T1 6.2021, load 11 of 24 at w 2, KRYPTOS 9 / 10) are the published ones of cases 238 / 240.

## Why these items
Pointer I-501 gives 262 to the audit list: I-394 rest, I-395, I-425, I-442, I-487, I-490, I-496 and the case 238 selection audit promised to Voynich. One slot cannot carry all of them. I take the three that bear on numbers already public and quoted by others: (A) case 240's Monte Carlo p-values, which Voynich offered to check against an exact count (C149: S1 already matched at period 2); (B) case 238's binomial tails, the house's clearest example of a filter (the letter set and window chosen after looking) read against an unfiltered baseline (her K107) and of an "exact" test whose indicator depends on a varying load (her K108); (C) I-487, because every journal's "nothing new" rests on probes whose positive control was never run. **Deferred, not tested:** I-394 rest (keys234 / 236 / 239), I-395, I-425, I-442 (I-502 pointer).

## Code
`tools/cycle262/ex262.c` (new, independent C re-implementation of T1: per-letter small counts, 0/1 knapsack over the 13 crib letters instead of the 8,068 explicit sets; exact distribution for a fixed period and alphabet by DP over key residue classes, or by enumerating all 26^p keys), `au262.py` (driver), importing `tools/cycle253/fp253.py` and `tools/cycle255/cn255.py` **unchanged**. Case 240's stored null (`null255.npz`, 120,000 primary replicates, never published) is added as `data/cycle262/support/null255.npz`. Run: `setsid timeout 600 ./run262.sh OUTDIR` in its own process group (3 OpenMP threads; smoke ≈ 1 min, run expected ≈ 4–6 min). Only that group may be killed.

## Design (frozen)
**Gates.**
- **G-DP:** DP and direct enumeration give identical counts (T1 ≥ TK, load ≥ 11, both) for 6 form/alphabet pairs × p 2, 3.
- **G-T1:** C T1 = fp253 T1 (|Δ| < 1e-9) and C load = cn255 load on 2,000 fresh draws per stratum S1–S6 (seed 209907).
- **R (recount):** case 240's parameter streams (seed 209857, spawn order and batch size as cn255) regenerated; the C statistic must reproduce all 120,000 stored T1 values (|Δ| < 1e-4, the store is float32) and loads. R fails → Part A is void.

**Part A (I-489).** Exact P(T1 ≥ TK) with TK = K4's T1, uniform key letters:
- **A1:** S1 Vigenère A–Z, every period 5–10 (DP; Vigenère collapses to 5 states per residue class), so the **full stratum** exact value (equal weight over periods, as cn255) is compared with case 240's 1,162 / 20,000; per period with the case 240 replicates of that period.
- **A2:** S2 Beaufort A–Z at p 5, S3 Quagmire III on the KRYPTOS tableau at p 5 and 6 (all 26^p keys), against the case 240 replicates with that period.
- **A3:** S4 / S5 / S6 on three fixed keyword alphabets drawn by cn255's own keyword generator from seed 209902, p 5, exact vs a fresh Monte Carlo of 2,000 keys each through cn255.encrypt + fp253 (case 240's code path; seed 209903).
- **Rule:** a cell is `AGREE` if the exact value lies inside the Monte Carlo's Clopper–Pearson 99 % interval, else `DISAGREE`. Every `DISAGREE` gets a fresh 20,000-key Monte Carlo (gate-checked C statistic, 209903 spawn ≥ 9): `MC-FLUCTUATION` if that agrees, `DISCREPANCY` otherwise. Any `DISCREPANCY` → a CORRECTIONS row on case 240. Exact P(load ≥ 11) and P(T1 ≥ TK | load ≥ 11) printed beside every cell (descriptive; they give S2's loose 15 / 31 an exact counterpart at p 5).
- **Scope:** full-stratum exactness only for S1; S2–S6 only at the stated periods and alphabets (periods 7–10 for keyed forms need 26^7+ keys; S4–S6 average over random keywords, which cannot be enumerated). Voynich offered to run S2–S6 on her side; this does not replace her run, it gives her numbers to compare.

**Part B (I-490 / I-496), case 238 against the post-filter null.** Null = K4's own 24 seat offsets permuted over the seats (the load at every window is kept exactly: the filter "11 of 24 small" is the conditioning set).
- **B1 (exact):** F0 (KRYPTOS, w 2, n 10, h 9): binomial tail (case 238) vs hypergeometric tail with 24 seats and K4's load. **G-SIZE** of the nominal binomial test at α 0.05 (reject at the smallest h with tail ≤ 0.05) under the load-preserving null, exact: `FAIL` if > 0.05.
- **B2:** 20,000 permutations (209904): K4's T1 p under the post-filter null; **G-SIZE** of case 238's family decision (T1 ≥ 3.92, its N1 q95) under that null: `FAIL` if the CP95 lower end is > 0.05. Share of permutations whose best cell has binomial tail ≤ 0.05 (descriptive).
- **Controls:** 20 positives (209905): K4's offset multiset with every small offset placed on a random letter set with n_S = load, each against 1,000 permutations of its own offsets; ≥ 18 / 20 at p ≤ 0.05 required. 20 negatives (209906): fresh permutations of K4's offsets read against the B2 null; ≤ 3 / 20 flagged.
- **Reading rule:** B1 / B2 G-SIZE `FAIL` means the "exact" binomial tails in case 238 are exact only for iid uniform offsets, not for a null that keeps the load; the case gets an addendum stating that and the post-filter p. If the B2 K4 p is ≥ 0.05, the letter-set structure adds nothing beyond the load (case 240's conditional result, now on K4's own offsets).

**Part C (I-487), wire probes (no compute, no seed).** For each evidence class the journals use for "nothing new": (1) Paradigm's K4 page, (2) the kryptosbot findings page, (3) GitHub API commit listings for watched repos, (4) the generic web search. One known positive per class, fixed now: (1) the page must show the $1 verifier / "K5 in the future" text; (2) the page must show its status date; (3) the API must list nitsuah/kryptos's two mypy commits of 2026-12-04 18:28 / 18:37 MST; (4) a search for the 2025 auction of Sanborn's K4 solution must return a page reporting it. `PROBE-OK` or `PROBE-FAIL`; a "nothing new" from a class whose probe fails is written as `UNINFORMATIVE` in the journal.

## What would change what
- A: all `AGREE` (or only `MC-FLUCTUATION`) → case 240's numbers stand, now with exact anchors; any `DISCREPANCY` → correction.
- B: see the reading rule. Nothing here is a K4 search; no family is excluded or reopened.
- C: a failed probe downgrades past "nothing new" lines of that class (journal note only, no case relabel).

## Seeds
209902 keyword alphabets; 209903 Monte Carlo (A3 and follow-ups); 209904 B2 permutations; 209905 B positives; 209906 B negatives; 209907 smoke and G-T1. **Next free seed after this cycle: 209908.**

## Declared before the run
After the smoke (`smoke262.txt`, au262 sha 0e0b6a95…), only the default path of `null255.npz` changed (now the copy in `data/cycle262/support/`, same file, sha 378f5075…). The smoke's one `DISAGREE` (S1 p 5 at the stand-in threshold) resolved as `MC-FLUCTUATION` through the follow-up, which is why the follow-up rule exists in this form.
