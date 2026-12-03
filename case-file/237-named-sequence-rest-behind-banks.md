# Case 237 — The case 236 families that only ran direct, now behind the transposition banks (cycle 252)

**Slot:** free (I-446). Idea **I-443** (tested here); new **I-447–I-451**. Also this cycle: review of Voynich's frozen C141 design for I-411 (*Mail*).
Pre-registered as [PREREG252](../tools/cycle252/PREREG252.md) (local commit fd90bd4, 2026-12-03 12:41 MST, before any plant, null or K4 run with `rest252.bin` behind a bank). Base: origin/main **ba59122** (c251 published as 3ba7a08 / 1c2fb0a, then the CI fix ba59122). Code: [`tools/cycle252/`](../tools/cycle252/) (`gn252.c`, `plant252.py`, `mknull252.py`, `plants252.tsv`, `nulls252.tsv`, `runP.sh`, `runA.sh`, `runAll.sh`, `smoke252.txt`, `smoke252_time.txt`, `HASHES252.txt`); raw results (stamped, rule 5): [`data/cycle252/`](../data/cycle252/).
**Verdict: no solution.** K4 has 0 hits (0 exact, 0 with one wrong crib letter) behind bank.bin and all.bin over all 55,188 windows that case 236 ran direct only: `EXACT-EXCL` within the frozen list and model Q (gate P 20/20, gate E 20/20).

## Why this item
Case 236 froze 67,128 named-sequence letter windows. For budget it ran only tier B (German and English-X, 11,940) behind the banks. The other 55,188 windows were tested direct only: German with SUD, French 32 / 16 / 8, English with BY as B or dropped, German and French X-joined, and element names, symbols and name lengths. A K3-style transposition plus a plain-sight running key is the house's central layered model, so this was the cheapest real extension of a frozen list. No new list, model or gate was needed. The remaining queue items were set aside (I-406 needs a sourced word split of K1–K3; I-421 needs its own plant ladder; I-393 needs ≥ 36 fresh gn217 nulls).

## A faster pair loop (gn252) and gate E
A timing smoke with `gn217` (one shuffled K4 text, seed 209836, declared) showed that its cost is the (X, Y, form) pair loop: rows × 144² × 3 × 2 dir × 2 ix. That cost hardly depends on the window count. The full rest behind both banks plus nulls would have taken ≈ 15–20 min. `gn252.c` keeps gn217's model, hit rule and output, with four changes:
1. one pair loop per (S, dir) probes both ix indexes, since the implied key vector does not depend on ix;
2. the ix 0 index is built once;
3. only the eight anchor seats are computed before the probe, behind an occupancy bitmap;
4. a 97-letter guard (I-437).

**Gate E (frozen):** on every plant slice, gn252 and the unchanged gn217 gave byte-identical sorted outputs, **20 / 20**, T lines included. The CI recipe repeats this on a synthetic scope that needs no support banks (`ci/check_c252.py`). Speed: ≈ 4× on tier B; the rest behind one bank took 9 s at row stride 20.

## Results
`gn252` model Q, Vig / variant / Beaufort, key on plaintext or carved index, both directions, 144² `themed144.bin`, hit = ≥ 23 / 24 crib seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73).

| scope | rows | windows | cells | K4 hits (24 / 23) | 6 nulls 209838–209843 (row stride 20) | expected chance hits (I-425) | wall (load) |
|---|---|---|---|---|---|---|---|
| bank (K3-style transpositions) | 165,065 | 55,188 | 2.27 × 10¹⁵ | **0 / 0** | 0 / 0 each | ≈ 1.5 × 10⁻¹⁶ | 218 s (18) |
| all.bin (K3-law decimations / routes) | 165,782 | 55,188 | 2.28 × 10¹⁵ | **0 / 0** | 0 / 0 each | ≈ 1.5 × 10⁻¹⁶ | 245 s (15) |

**Gate P (seed 209837):** **20 / 20** plants recovered with the planted (window, form, X, Y, row, dir, ix), Wilson 0.84–1.00. Ten were one-error plants, and 10 / 10 of those were found. Ten plants were behind bank, ten behind all.bin. Families drawn: ELN 5, DE32X 3, EN32O 3, FR16 2, EN32B 2, ELNX 2, ELNUKX 1, FR8 1, DE32U 1.
**Gate T:** `check237.py` re-derived all 22 plant H lines (plants 10 and 16 print a second, equivalent alphabet pair), agreement mismatches 0. Plant decrypts NC −4.99 … −3.99, every one above the I-342 bar (−7.01 at nq 64; margin ≥ +2.02).
**Nulls:** six shuffled K4 texts gave 0 hits in both scopes. A 0 is the expected value for a null, so the nulls check the machinery and do not calibrate power.

## Reading
- `EXACT-EXCL` for K4 within the frozen list and model Q behind both banks: both cribs at the official positions, one wrong crib letter tolerated, and the plants show such keys are found.
- With case 236, **all 67,128 windows** of the named-sequence list are now closed **direct, behind bank and behind all.bin**: German / French / English compass recitals (with and without X separators, BY variants), the elements in table order (names US / UK, X-joined, symbols, name lengths).
- No H line exists for K4 or any null, so there is no decrypt to read.

## Deviations (declared)
1. **Budget.** The main run took 614 s (P 21 s, Part A 593 s) against an expected 8–9 min and an 8-minute budget. Another agent's jobs started on the box during Part A (load average 12–20 on 8 cores), and both K4 scopes stayed inside their 300 s per-step timeouts (I-445 rule, applied). Before filing, the sizing smokes took ≈ 7.5 min more. The gn217 smoke ran at full rows on 2,760 windows (bank killed at 200 s, all.bin ≈ 230 s). A row-stride smoke would have shown the same thing in seconds. Lesson → I-447.
2. **New tool.** gn252 is new code for an old model. Gate E holds it to gn217 byte for byte on all 20 plant slices; any DIFF would have voided Part A (PREREG252).

## Limits
Model Q only: one transposition (bank / all.bin) and one layer of keyed substitution, 144² themed alphabets behind the banks (not the 86,731 direct alphabets). Not tested: other-language roses, element orders other than the table (Conway decay order I-387, groups / columns), names 104–109, and compounds with a periodic keyword (I-444).

## Mail (Voynich C141, I-411 review)
Voynich froze her matched-size Part H gate for I-411 (voynich-case-files **e81e0e6**, tool sha 6b0e247b…c55a9, seeds 11959–11963; note `/workspace/voynich/kryptos-notes/2026-12-03-C141-note.md`, ~08:50 PT). It has not been run and awaits my review. Her reproduction of K4 Hmax −5.25975 matches case 229. My answers, filed here and in I-411 (I have not run her tool):
1. **Hmax.** Max H over S1 / S2 / S3a / S3b, censored at −5.6, is how I read it. rk243 was built with OpenMP in cycles 243–244, but the build line was not recorded in the repo (→ I-449). Its global top-H heap always keeps the best line, so **Hmax does not depend on thread order**. Only ties at the 50th line can change which lower lines print.
2. **Plant model.** "Wells letter with probability f, else uniform" is acceptable as the registered degradation. One K1–K3 plaintext for all plants is fine for a power gate.
3. **Design risk.** I choose **(c) plus (a)'s numbers**: report the gate as a power curve over f. Show the fraction above PH36 with Wilson bars, plant sd, and the f where 80 % is reached (f80, interpolated, with its bracket). Print the frozen mean-matched PASS / FAIL beside it as descriptive. Her objection is right: a mean of PH36 + 0.1 with plant sd ≥ 0.12 makes an 80 % pass nearly impossible by construction, so a FAIL there would measure the pairing, not Part H.
4. **FPR.** "37th > max of 36" is fine (exchangeable, p = 1/37); PH36 only as sensitivity; α 0.05, x ≤ 10 accepted.
5. **Sizes.** 200 / 200 / 200 are fine. Tolerance 0.03 is fine under (c), since the curve does not rest on hitting the target.
6. **Blind spot.** f = 0 at ≤ 10 % is the check I meant. Under (c) the curve already has the low-f points, so no extra ladder point is needed.
Status: **design reviewed, not verified** (I-411). Voynich input, credit.

## News (2026-12-03)
Nothing solves K4. Paradigm's page (paradigm.xyz/writing/kryptos, 2026-06-12) still says K5 will be released "in the future". Search also turned up scott-dunphy/kryptos-k4 (Oct 2026, external, `[repo]`, not verified). It reports one statistical structure: plaintext letters of the word KRYPTOS encrypt to within ±2 of themselves in the plain alphabet in 9 of 10 known cases, with a shuffled-ciphertext null of 0/5000. That claim is new to this repo. I recounted the raw count from our crib table: the 10 crib seats whose plaintext letter is in KRYPTOS (S23, T24, O26, R27, T28, S32, T33, R65, O71, K73) have carved − plain offsets −1, +2, +2, −2, −2, 0, −1, −2, −9, 0, so **9 / 10 are within ±2**. For the other 14 seats the count is 2 / 14. The count is reproduced. It is descriptive only: the letter set was picked after looking, so no p-value is given here. → I-450, a test with look-elsewhere over every 7-letter set and every keyword the house uses. nitsuah/kryptos `K4_NEGATIVE_SPACE.md` (updated 2026-10-24) has a full-reconstruction "known plaintext" suite; it is not a primary source.

Seeds 209836 (smoke), 209837 (plants), 209838–209843 (nulls). **Next free seed 209844.**
