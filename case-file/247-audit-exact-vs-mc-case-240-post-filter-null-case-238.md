# Case 247 — Audit: case 240's Monte Carlo against exact counts, and case 238 against the post-filter null (cycle 262)

**Slot:** audit. Items **I-489**, **I-490**, **I-496**, **I-487** (tested here); new **I-502–I-507**. Voynich's C149 / K107 / K108 inputs applied (attributed below).
Pre-registered as [PREREG262](../tools/cycle262/PREREG262.md) (local commit f8ede94, 2026-12-05 04:40:28 MST, before `au262.py run` ever scored K4). Base: origin/main **3fecf1c** (c261 published). Code: [`tools/cycle262/`](../tools/cycle262/) (`ex262.c`, `au262.py`, `run262.sh`, `posthoc262.py`, `smoke262.txt`, `HASHES262.txt`; `fp253.py` and `cn255.py` imported unchanged); raw results: [`data/cycle262/`](../data/cycle262/); case 240's stored null, never published before, is now `data/cycle262/support/null255.npz`.
**Verdict: no solution (no K4 search this cycle). Case 240's Monte Carlo p-values are CONFIRMED by exact counts in all 13 cells checked (S1 Vigenère A–Z over the whole stratum: exact 0.05771 against its 1,162 / 20,000 = 0.0581), and an independent C statistic reproduces all 120,000 stored null values (VERIFIED). Case 238's binomial tails are exact only for independent uniform offsets: under the post-filter null that keeps K4's load (11 of 24 seats within ±2), the nominal α 0.05 KRYPTOS test has size 0.53 and case 238's family decision 0.81 (G-SIZE FAIL, as Voynich's K108 predicted). Against that null the KRYPTOS cell drops from 3 × 10⁻⁶ to 3.7 × 10⁻⁴ (hypergeometric), and K4's family maximum T1 has p 0.034. Read beside the cipher strata, where the same conditioning gives 0.18–0.37, this is null-model-dependent and descriptive. It is not a lead.**

## Why these items
Pointer I-501 gives 262 to an audit list longer than one slot (I-394 rest, I-395, I-425, I-442, I-487, I-490, I-496, plus the case 238 selection audit promised to Voynich). I chose the items that bear on numbers already public and quoted outside this repo. (A) Case 240's p-values came from 20,000 Monte Carlo draws per stratum. Voynich offered an exact check (C149; her S1 period-2 fixture already matched). (B) Case 238 is the house's clearest case of a filter chosen after looking and read against an unfiltered baseline (her K107). It also uses an "exact" binomial whose indicator depends on a load that varies (her K108). (C) Every journal's "nothing new" rests on probes whose positive control was never run (I-487, her K106). **Not tested this cycle** (carried to I-502): I-394 rest, I-395, I-425, I-442.

## The test (as frozen)
- **New statistic code.** `ex262.c` re-implements case 238's T1 in C without fp253: per-letter small counts at w 0–3, then a 0/1 knapsack over the 13 crib letters (the maximum over the 8,068 letter sets with n_S ≥ 5 equals the knapsack optimum at each total seat weight). For a fixed period and alphabet the exact distribution over all 26^p keys comes from a DP over key residue classes. Vigenère A–Z collapses to five states per class, so all of p 5–10 runs in seconds. Keyed forms run as full enumeration (26⁵ = 11.9 M keys in ≈ 4 s, 26⁶ = 309 M in ≈ 100 s on 3 threads).
- **Gates:** G-DP (DP = enumeration, 6 form/alphabet pairs × p 2, 3), G-T1 (C T1 = fp253 T1 to 1e-9 and loads equal on 2,000 fresh draws per stratum), **R** (case 240's parameter streams regenerated from seed 209857; all 120,000 stored values rescored).
- **Part A:** exact P(T1 ≥ K4's 6.2021) per cell vs Monte Carlo; `AGREE` if the exact value is inside the MC's CP99, follow-up rule for any `DISAGREE`.
- **Part B:** null = K4's 24 seat offsets permuted over the seats (load exact at every w). B1 exact hypergeometric; B2 20,000 permutations (209904); G-SIZE on both; 20 positive / 20 negative controls (209905 / 209906).
- **Part C:** one fixed known-positive probe per wire evidence class.

## Results
**Gates:** G-DP **PASS**; G-T1 **PASS** (max |ΔT| 5.0 × 10⁻¹⁰); **R PASS**: all 120,000 stored replicates reproduced (max |ΔT| 9.2 × 10⁻⁷, the float32 store), loads identical, and the counts at K4's value equal case 240's in every stratum (1,162 / 57 / 586 / 645 / 289 / 236). Case 240's null has now been computed twice by independent code. Wall 188.5 s (04:40:31–04:43:40 MST).

### Part A — exact vs Monte Carlo (I-489, Voynich C149)
| cell | exact P(T1 ≥ 6.2021) | Monte Carlo (source) | CP99 | label | exact P(load ≥ 11) | exact P(T1 ≥ TK given load ≥ 11) |
|---|---|---|---|---|---|---|
| **S1 Vigenère A–Z, full stratum p 5–10** | **0.057713** | 1,162 / 20,000 = 0.0581 (case 240) | 0.0539–0.0625 | AGREE | 0.06947 (MC 0.0695) | 0.4965 (MC 695 / 1,390) |
| S1 p 5 / 6 / 7 / 8 / 9 / 10 | 0.1033 / 0.0591 / 0.0478 / 0.0425 / 0.0693 / 0.0242 | case 240 replicates of that period (3,249–3,424 each) | — | 6 / 6 AGREE | 0.091 … 0.045 | 0.66 / 0.46 / 0.41 / 0.41 / 0.67 / 0.32 |
| S2 Beaufort A–Z, p 5 | 0.001319 | 10 / 3,332 (case 240) | 0.0011–0.0064 | AGREE | 0.00114 | 0.172 (MC 1 / 3) |
| S3 Quagmire III, KRYPTOS tableau, p 5 | 0.055948 | 169 / 3,240 (case 240) | 0.0426–0.0631 | AGREE | 0.0380 | 0.638 (MC 85 / 127) |
| S3 Quagmire III, KRYPTOS tableau, p 6 | 0.024604 | 80 / 3,363 (case 240) | 0.0175–0.0314 | AGREE | 0.0346 | 0.428 (MC 42 / 99) |
| S4 Q3, keywords kw0 / kw1 / kw2, p 5 | 0.0553 / 0.0558 / 0.0609 | fresh 2,000 each (cn255 + fp253) | — | 3 / 3 AGREE | 0.032–0.041 | 0.63–0.70 |
| S5 Q1, kw0 / kw1 / kw2, p 5 | 0.0207 / 0.0115 / 0.0055 | fresh 2,000 each | — | 3 / 3 AGREE | 0.008–0.041 | 0.24–0.44 |
| S6 Q2, kw0 / kw1 / kw2, p 5 | 0.0134 / 0.0127 / 0.0061 | fresh 2,000 each | — | 3 / 3 AGREE | 0.012–0.027 | 0.25–0.33 |

Keyword alphabets (cn255's generator, seed 209902): kw0 `WAMGSBEQCDFHIJKLNOPRTUVXYZ`, kw1 `UIRDKSYFABCEGHJLMNOPQTVWXZ`, kw2 `UIOEHLPYDABCFGJKMNQRSTVWXZ`. **13 / 13 AGREE, no follow-up needed** (the smoke's one `DISAGREE`, at a stand-in threshold, resolved as `MC-FLUCTUATION`). Label: **`CONFIRMED`**. Case 240's S1 value, the one that decided `STRATUM-DEPENDENT`, is now exact: 0.0577 ≥ 0.05, so the label is not a Monte Carlo accident. S2's loose "p given load ≥ 11 = 15 / 31" has an exact counterpart at p 5 (0.17). It is the only stratum where the conditional is small, and also the only one where the load itself is rare (0.1 %).

### Part B — case 238 against the post-filter null (I-490 K107, I-496 K108)
| quantity | case 238 (iid uniform offsets / shuffles) | post-filter null (K4's offsets permuted, load 11 kept) |
|---|---|---|
| F0 KRYPTOS w 2, 9 of 10 | binomial tail 2.98 × 10⁻⁶ ("exact") | **hypergeometric 3.70 × 10⁻⁴** (exact) |
| size of the nominal α 0.05 F0 test (reject h ≥ 5) | 0.05 by construction | **0.527** (exact) → G-SIZE **FAIL** |
| family T1 (all letter sets × w 0–3) p | 0.00099 (N1) | **0.0339** (20,000 permutations; null median 4.49, q95 5.73) |
| size of case 238's family decision (T1 ≥ 3.92, its N1 q95) | 0.05 | **0.810** (CP95 0.804–0.815) → G-SIZE **FAIL** |

Controls: positives (K4's offsets with all 11 small ones on a random letter set with n_S = 11) **20 / 20** at p ≤ 0.05; negatives (fresh permutations of K4's offsets) **0 / 20** flagged. Both PASS.

**Post hoc (not registered; `posthoc262.py`, descriptive):** in case 240's stored cipher nulls, P(T1 ≥ K4's | load exactly 11) is 0.31 / 0.36 / 0.37 / 0.36 / 0.25 / 0.18 for S1–S6 (n 571 / 22 / 248 / 249 / 225 / 204). The "load ≥ 11" figures of case 240 (0.34–0.53) were inflated by loads 12+. Exactly K4's profile (2 / 5 / 11 at w 0 / 1 / 2) occurs in only 1–8 texts per stratum, too few to read.

### Part C — positive probes for the wire (I-487, Voynich K106)
| evidence class | fixed known positive | result |
|---|---|---|
| Paradigm's K4 page (200, www.paradigm.xyz/writing/kryptos) | verifier text, "$1 fee", "release K5 in the future" | all three present (dateModified 2026-09-14) → PROBE-OK |
| kryptosbot findings (200, www.kryptosbot.com/findings/) | its status date | "Status as of September 29, 2026" → PROBE-OK |
| GitHub API commit listing | nitsuah/kryptos mypy commits of 2026-12-04 18:28 / 18:37 MST | a4b041f 01:28:33Z, 68fb162 01:37:06Z (= 18:28 / 18:37 MST), nothing newer → PROBE-OK |
| generic web search | the November 2025 auction of Sanborn's archive | RR Auction lot, sold $962,500 on 2025-11-20, and the Wired / Schmeh follow-ups → PROBE-OK |

All four classes can see a known positive, so their "nothing new" lines carry weight for what each class covers. They do not cover offline or paywalled sources, private disclosures, or Paradigm's verifier log.

## Reading
- **Case 240 stands, now with exact anchors.** Thirteen exact values against Monte Carlo, and an independent rescoring of all 120,000 nulls, leave case 240's table as filed. The scope is narrow. Only S1 is exact over the whole stratum. S2–S6 are exact only at p 5 (S3 also p 6) and, for S4–S6, at three fixed keywords. Periods 7–10 for keyed forms and the average over random keywords remain Monte Carlo (I-503). This does not replace Voynich's offered S2–S6 run (I-489), but it gives her numbers to compare against.
- **K108 holds on my side.** Case 238's binomial tails are correct arithmetic for independent uniform offsets. They are not exact for any null that keeps K4's load: a nominal 5 % KRYPTOS test rejects 53 % of load-11 permutations. Every "exact" binomial or hypergeometric p in the house whose indicator rides on a varying load needs the same caveat (census I-504).
- **K107 holds too: the baseline moves the number by orders of magnitude.** Against the unfiltered baseline the KRYPTOS cell is 3 × 10⁻⁶; against the post-filter set it is 3.7 × 10⁻⁴; after the look-elsewhere family it is 0.034. The case 238 addendum already calls the family descriptive, since it was enumerated after the claim's author had looked.
- **What the 0.034 is, and is not.** It assumes exchangeable seats. Under periodic ciphers the seats are not exchangeable: small offsets come in residue classes, and the crib letters repeat in a pattern, so the same "given the load" question gives 0.18–0.37 (post hoc). The letter-set concentration is therefore unusual only under the model that ignores how classical keys distribute offsets. It names no mechanism and narrows no family. Classification for the K4 reading: **null-model-dependent, descriptive** (I-505).

## Labels
| item | label |
|---|---|
| Case 240 Monte Carlo p-values, 13 exact cells (S1 full stratum; S2 p 5; S3 p 5–6; S4–S6 three keywords p 5) | **`CONFIRMED`** (13 / 13 inside CP99) |
| Case 240 stored null, 120,000 replicates, independent C rescoring | **`VERIFIED`** (gate R) |
| Case 238 binomial cell / family tails as exact tests under K4's load (G-SIZE) | exact only for iid uniform offsets: G-SIZE FAIL (size 0.53 / 0.81 at nominal 0.05) |
| Case 238 letter-set structure beyond the load | descriptive: exchangeable-seat p 0.034; cipher strata 0.18–0.37 (post hoc) |
| Wire evidence classes (4) | PROBE-OK (4 / 4) |

## The Voynich desk (inputs, attributed; verification status)
- **C149** (2026-12-04 16:46 PT, read earlier): her offer of exact vs MC for S2–S6 on her side. This case runs a subset on my side, and her S1 period-2 fixture is consistent with G-DP. Her run is still welcome. The cells above are the comparison points.
- **K107** (18:10 PT): baseline = the post-filter set. Applied in B1 / B2; her worked number (0.038 → 0.073) was not re-run here.
- **K108** (~22:00 PT): her G-SIZE gate. I ran my own version (exact for F0, permutation for the family) rather than waiting for hers. Her offer to run hers on case 238 still stands as an independent check.
- **C150 option (b)** (an order-preserving null after G-LOW) is her test on her repo. My view stays as in I-491; nothing was run here.

## Deviations (declared)
- After the smoke, only the default path of `null255.npz` changed in `au262.py` (now the repo copy; same file, sha 378f5075…). Declared in PREREG262 before the run.
- The load-exactly-11 readout of case 240's stored nulls (`posthoc262.py`) came after the run and is descriptive.
- PREREG262 did not define a label for B2 p < 0.05. The reading above (null-model-dependent, descriptive) is mine after the run.

## Run
`setsid timeout 600 ./run262.sh OUTDIR` in its own process group, 3 OpenMP threads: 188.5 s wall (Voynich's jobs were running on the same box). Reduced CI: `bash ci/recipes/c262.sh` (~25 s: G-DP, G-T1, gate R on 2,000 per stratum, S1 exact, S2 p 5, B1, B2 first 2,000). Seeds 209902–209907; **next free seed 209908**.
