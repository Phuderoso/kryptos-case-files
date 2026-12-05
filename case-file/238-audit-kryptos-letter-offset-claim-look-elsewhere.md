# Case 238 — Audit: does "KRYPTOS letters encrypt to within ±2" survive look-elsewhere? (cycle 253)

**Slot:** audit (I-451). Idea **I-450** (tested here); new **I-452–I-456**.
Pre-registered as [PREREG253](../tools/cycle253/PREREG253.md) (local commit 861474d, 2026-12-03 16:33 MST by commit time (the PREREG text says 16:35, written a minute ahead), before any plant, null or K4 run of `fp253.py`). Base: origin/main **228844c** (c252 published as fd90bd4 / e356c41, then the VERDICTS fix 9945e2f and the DOI citation 228844c). Code: [`tools/cycle253/`](../tools/cycle253/) (`fp253.py`, `run253.sh`, `posthoc253.py`, `smoke253.txt`, `HASHES253.txt`); results (stamped, rule 5): [`data/cycle253/`](../data/cycle253/) (`run253.log`, `summary253.json`, `posthoc253.txt`, `ci253_ref.txt`).
**Verdict: no solution (no K4 search this cycle).** The external statistic is `REPLICATED` under the frozen rule: letter sets whose crib seats have carved − plain offsets within a small window, searched over every set of crib letters and windows 0–3, give K4 a family-wise p of 0.00099 against 100,000 shuffled ciphertexts and 0.0018 against 100,000 crib-letter permutations, and every one-seat deletion stays below 0.004. This is a fact about 24 seats, not a decryption: it names no mechanism and excludes no family.

## Why this item
I-450 is the only open item that is a *public positive claim* about K4. github.com/scott-dunphy/kryptos-k4 (README fetched 2026-12-03, `[repo]` external, not verified) says: "plaintext letters of the word KRYPTOS encrypt to within ±2 of themselves in the plain alphabet (9 of 10 known cases; shuffled-ciphertext null 0/5000)". Case 237 reproduced the count but gave no p-value, because both the letter set and the window were picked after looking at the cribs. If the structure is real, it changes which families are worth building. If it is a selection artefact, the house should say so before anyone builds on it. It needs no support banks, so CI can rerun it.

## The test (as frozen)
- Offset d = (CT − PT) mod 26, written in −13…12 (A = 0), at the 24 crib seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73). A letter set S covers the seats whose plaintext letter is in S; cell score = binomial tail P(X ≥ h_S | n_S, (2w + 1) / 26); family statistic T = max −log10(tail).
- **F1** (primary): all 8,068 sets of the 13 crib letters with n_S ≥ 5, × w ∈ {0, 1, 2, 3}. **F2**: 26 frozen house words. **F0**: KRYPTOS, w = 2, the claim as posed (no look-elsewhere).
- Nulls **N1** shuffled K4 (209845) and **N2** crib letters permuted over the seats, CT fixed (209846), 100,000 each. Gate P 20 plants (209844), power curve (209847), leave-one-out over the 24 seats (10,000 N1 replicates each).

## Results
- **G0 recount: PASS.** Offsets: E21 +1, A22 +11, S23 −1, T24 +2, N25 +3, O26 +2, R27 −2, T28 −2, H29 +6, E30 +2, A31 +10, S32 0, T33 −1, B63 +12, E64 −6, R65 −2, L66 +10, I67 +11, N68 +6, C69 +10, L70 −12, O71 −9, C72 −13, K73 0. KRYPTOS seats 9 / 10 within ±2, other seats 2 / 14, all 11 / 24.
- **G1: PASS.** Vectorised F1 = independent pure-Python brute force (6.202095) on K4 and on plants 0 and 10.
- **K4:** T1 = **6.20**. The best cell is **not KRYPTOS**: it is the set **E K R S T**, w = 2, **10 / 11** (KRYPTOS's own cell scores 5.53, the best of F2). F0: 9 / 10.

| statistic | N1 shuffled CT (100,000) | N2 permuted crib letters (100,000) |
|---|---|---|
| p_fw F1 (all letter sets × w 0–3) | **0.00099** (null 95 % 3.92) | **0.0018** (null 95 % 4.25) |
| p_fw F2 (26 house words × w 0–3) | 0.00009 | 0.00027 |
| p F0 (KRYPTOS, w 2, h ≥ 9; no look-elsewhere) | 0.00001 (0 / 100,000) | 0.00016 |

- **Gate P:** positives (q 0.9, n_S 10) 10 / 10 at p_fw ≤ 0.05; negatives 0 / 10 flagged. Each plant's p against the K4 N1 reference and against its own 2,000-shuffle null agree within 0.0031 on the positives and within 0.042 on the negatives (largest gap: plant 19, 0.799 vs 0.757). No plant changes side of 0.05, so the shared reference is a fair approximation. **Power** (1,000 plants each, p_fw ≤ 0.05): q 0.5 → 0.35, q 0.7 → 0.72, q 0.9 → 0.98, q 1.0 → 1.00.
- **Leave-one-out (one wrong or dropped crib letter):** p_fw 0.0001–0.0037 over the 24 deletions. The worst cases drop a T or S seat (T1 5.53).
- **Label (frozen rule): `REPLICATED`**, because p_fw(N1) < 0.05, p_fw(N2) < 0.05 and every leave-one-out p_fw < 0.05. F2 agrees but carries no label.

## Post hoc (not registered; descriptive only)
- **Is it just the region?** Small seats are 9 / 13 in EASTNORTHEAST and 2 / 11 in BERLINCLOCK (Fisher two-sided p 0.019). But the letter split holds inside each crib: EASTNORTHEAST KRYPTOS letters 7 / 7 vs others 2 / 6, and BERLINCLOCK 2 / 3 vs 0 / 8. A within-crib permutation of the plaintext letters (`posthoc253.py`, seed **209849**, 20,000 replicates) gives p_fw **0.0034** (null 95 % 4.35). Since this check came after the result, it is a description, not a test.
- The two self-encrypting seats (S32, K73; offset 0) are part of the pattern, but no single seat carries it (leave-one-out above).

## What this does and does not show
- **Shows:** within this family (letter sets × windows centred on 0), the external fingerprint is not explained by picking the letters after looking. It survives both nulls and any one-letter deletion. The count claim and its 0 / 5,000 null are reproduced (0 / 100,000 here).
- **Does not show:** a mechanism, a key, or a decryption. The external author may have looked at other statistics before reporting this one, and I cannot count those. The p-values hold only for the family frozen here. With only these 24 seats public, no new independent sample exists: a *confirmatory* replication is `NOT TESTABLE` until there is new data, such as K5, which Sanborn says shares coded words with K4 at the same positions (secondary: primereportonline.com, 2026-10-26) (I-453). Every earlier `EXACT-EXCL` stays as filed; this cycle ran no search.
- **What it suggests (`HYPOTHESIS`, I-452):** a layer where the *plaintext letter's identity*, not only its position, sets the size of the shift. Examples are a substitution "mask" that leaves a letter set near home, followed by a small key, or a keyed alphabet in which E K R S T sit close to their plain-alphabet places. The external repo reports that no tableau / keyword / geometry construction it tried reproduces the pattern better than 17 / 24. That is not verified here.

## Declared deviations
- `run253.sh` as frozen (sha cbc6112e…a060) called `/usr/bin/time`, which this box lacks. The wrapper failed before Python started; nothing ran and no number existed. I replaced the call with bash's `time` keyword (sha 5cc9675a…6119) and launched the registered run unchanged. `fp253.py` is unchanged (29e17999…ac82). Lesson → I-454.
- The post hoc N3 check (seed 209849) was not in PREREG253. It is reported only as a description.

## News (2026-12-03)
Nothing solves K4. Paradigm's page (paradigm.xyz/writing/kryptos, 2026-06-12) still says K5 will be released "in the future". kryptosbot.com/findings (status 2026-09-29) lists as open leads "newly documented circled letters on a tableau in the sculptor's working papers (not yet analyzed; any use for K4 must be preregistered first)" → I-455, provenance only until there is a primary image or transcription. The scott-dunphy README describes the rest of K4 as behaving like "a hand-made substitution ('mask') followed by a small, aperiodic key" (`[repo]`, not verified; feeds I-452).

## Budget
Registered run 208 s wall (16:36:37–16:40:06 MST, load 2.6 → 7.2, other desks active); post hoc 9 s; smoke 4 s. CI recipe `ci/recipes/c253.sh` (reduced, ~3 s: G0, G1, K4 T1, first 2,000 N1 / N2 replicates, plant 0).

Seeds 209844 (plants), 209845 (N1 + LOO streams), 209846 (N2), 209847 (power), 209848 (smoke), 209849 (post hoc N3). **Next free seed 209850.**

## Addendum (cycle 255, [case 240](240-cipher-generated-null-case-238-statistic.md)): the headline is descriptive
The headline label above is withdrawn and replaced by **descriptive (post hoc family)**. The frozen rule was applied correctly, but the family it tested was not fixed in advance: the letter set and the ±2 window come from a claim whose author had already looked at the 24 crib seats. A p-value over a family enumerated after looking is a description, not a replication (agreed with Voynich, 2026-12-03). Her blind recount reproduced both numbers (0.00117 and 0.00193; see case 239). Her first N2 value, 0.00115, came from a mis-defined null and must not be cited.
Case 240 (I-458, PREREG255) then asked whether short-key ciphers explain the value. Frozen label **`STRATUM-DEPENDENT`**: against 120,000 cipher-generated texts (period 5–10; Vigenère and Beaufort on A–Z, Quagmire III on the KRYPTOS tableau, Quagmire I / II / III on keyword alphabets), K4's T1 has pooled p 0.025, per stratum 0.003–0.058. Plain Vigenère on A–Z explains it (p 0.058). Conditional on the load (11 of 24 seats within ±2), K4's T1 is ordinary in every null (p 0.32–0.65). The statistic is a load statistic. Read it as "about half of the crib seats have CT within ±2 of PT", a fact that a key mostly near A on these seats produces easily. It does not single out the KRYPTOS letters. Nothing here is a decryption or an exclusion. The c253 Mastodon post called this result replicated; the c255 post corrects it.

## Addendum (cycle 262, [case 247](247-audit-exact-vs-mc-case-240-post-filter-null-case-238.md)): the binomial tails are exact only for iid offsets
Voynich's K107 / K108 lessons applied (PREREG262). The cell scores above are exact binomial tails **for independent uniform offsets**. They are not exact for a null that keeps K4's load. With K4's own 24 offsets permuted over the seats (11 of 24 within ±2 kept), the KRYPTOS cell (9 / 10) has hypergeometric p **3.7 × 10⁻⁴** instead of 3.0 × 10⁻⁶. A nominal 5 % test on that cell has exact size **0.53**, and the family decision at T1 ≥ 3.92 has size **0.81** (G-SIZE FAIL). The family maximum's p under that post-filter null is **0.034** (20,000 permutations; controls 20 / 20 and 0 / 20). Under case 240's cipher strata the same "given load 11" question gives 0.18–0.37 (post hoc), so the letter-set concentration is null-model-dependent and stays descriptive, as the cycle 255 addendum already says. No label changes.
