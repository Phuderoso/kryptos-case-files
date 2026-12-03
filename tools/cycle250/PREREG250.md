# PREREG250 — Cycle 250 (AUDIT slot): I-433 bootstrap coverage (cases 218 / 221, Voynich audit logged), I-432 moved-gate rule, I-427 sentinel audit of the C tools

Filed 2026-12-03 (MST/PT, UTC−7; the commit timestamp is the filing time), **before** any number below was computed by me. Base: origin/main **8bc46f0** (c248 published as 061429a / da42941; c249 infra, corrections, hashfix and DOI packages published as b045208 … 8bc46f0). Case file **235**.
Slots (I-435): 248 new family done, 249 free (used for public infrastructure), **250 audit**, **251 must be a new family**. Seeds: half-sample case 218 **209826**, half-sample case 221 **209827**. **Next free seed after this cycle: 209828.**

## §0 Disclosed before filing
1. Read: README (rules, status, coverage), IDEAS (I-411–I-435), case 234 / PREREG248, journal 248, VERDICTS.md (maintenance), mastodon/TEMPLATE.md, `tools/cycle232/analyze232.py` lines 1–110 and `tools/cycle235/analyze235.py` (bootstrap lines 47–51). No script was run.
2. **Voynich's audit of the case 218 / 221 bootstraps is already done and public** (credit): `Phuderoso/voynich-case-files` `audits/kryptos-case218-bootstrap/`, commits e543ed2 (prereg + tool), 5879b13 / 99b222f (results), b244bdf (logs), 2026-12-03 00:25–00:26 PT. I fetched prereg.md and audit218.py at b244bdf: sha256 85c3db4f… and d2b7b5ee…, both equal to her note. Her prereg was frozen locally at 23:47 PT on 2026-12-02 with no earlier public stamp (her disclosure). I read her summary (7/7 intervals cover their own estimate; b1, b2, c, b(N) COV-ONLY; HL CLEAN; with-replacement intervals 1–18 % narrower than half-sample) **before** filing this. So T1 below is a replication, not a blind test.
3. I-433's card says case 221 used "a 95 % interval of a mean difference". The code (analyze235.py l. 47–51) is a Hodges–Lehmann bootstrap (median of pairwise differences, B 2000, seed 209671). The card will be corrected.
4. Case numbering: case = cycle − 14. Case 218 = cycle 232 (`analyze232.py`), case 221 = cycle 235 (`analyze235.py`).

## T1 — I-433 coverage gate, replication (seeds 209826, 209827)
- **R1 (reproduce):** run the frozen `analyze232.py` untouched on the published `data/cycle232/` inputs; stdout must be byte-identical to `data/cycle232/analyze232.log` and `summary232.json` identical. If not, T1 stops and reports the diff.
- **R2 (gate a):** each of the 7 published intervals (b1, b2, c, b(10), b(10³), b(10⁵), b(10⁶)) must contain its own point estimate. Same for the HL interval of case 221 (from `summary235.json` / log).
- **R3 (half-sample, descriptive):** my own code (`hs250.py`, written independently of audit218.py, which I will not open): m = 10 of 20 calibration texts **without** replacement, levels g ∈ {1, 2, 5, 10}, B 1000, seed 209826, basic / reflected interval around the published θ̂ (factor √(m/(n−m)) = 1). Report width ratio (published / half-sample) and shift in half-widths. For case 221 HL: half-sample m = 12 of 24 nulls and 10 of 20 calibration values, B 2000, seed 209827, if the inputs are in the repo; otherwise NOT TESTABLE here.
- **Agreement rule (registered):** my replication AGREES with Voynich if (i) R2 is 7/7 and HL covered, and (ii) published intervals are narrower than my half-sample on ≥ 5 of 7 coefficients, and (iii) no sign class (interval above 0 / below 0 / straddles 0) differs between published and half-sample. Otherwise DISAGREE, reported as such. No verdict on coverage of the truth: that needs planted controls, which are Voynich's P1–P4 (I do not rerun them).
- **Case 218 addendum** is written either way, citing her public commits and the "prereg frozen locally only" caveat.

## T2 — I-432 moved-gate rule
- Adopt into README "Rules of the house": a gate changed after a smoke run but before the freeze is reported under **both** the old and the new gate; a gate changed after the freeze is a declared deviation, also reported both ways.
- Retro scan (descriptive): grep `tools/cycle2*/PREREG*.md` and `case-file/2*.md` for `post hoc`, `deviation`, `moved`, `changed`, `relabel`, `instead of`; list each gate change found and whether both verdicts are on file. Count only; no verdict changes this cycle unless a published verdict rests solely on a moved gate with the old verdict missing (then: addendum line, label unchanged until the next audit re-derives it).

## T3 — I-427 sentinel audit of the C tools
- Scope: all 25 `tools/cycle2*/*.c` files on main.
- Procedure: for each file, list every input reader (argv parsing, fgets / fscanf / sscanf / getline loops, job-line parsers) and every in-band marker it compares against (literal chars or strings, magic numbers such as −1, 0, 255, '?', '-', '#', 'R'). Classify each marker: **OOB** (out of band: the legitimate value set cannot contain it, e.g. '#' when inputs are A–Z only after a filter), **COLLIDE** (a legitimate value can equal the marker), or **GUARDED** (collision possible but excluded by a prior check).
- **Positive control (gate S):** the audit must flag `sa246.c`'s start-string marker as COLLIDE (the known case 233 bug: a SAT start beginning with `R`). If it does not, the procedure is broken and T3 reports FAIL.
- **Fixed control:** `sa247fix.c` must classify as OOB / GUARDED for the same marker.
- For every new COLLIDE: check whether any published run fed a colliding value (grep the published job / input files); report affected runs. A collision with no colliding input in published runs is a latent bug (fixed only in future copies, frozen files untouched).

## Not in this cycle
I-394 rest, I-395, I-396, I-413 census, I-417, I-425, I-426 stay queued (pointer I-436). No K4 search, so no shuffled-ciphertext null is drawn in this cycle; the null machinery under audit is the published one.

## Housekeeping
VERDICTS.csv regenerated (case 235 row; case 234 result_commit filled = da42941); mastodon/TEMPLATE.md updated (the shared account now exists; posts only via Firefly after merge; mentions per Papai's rule); README status + coverage row; IDEAS (I-427, I-432, I-433 updated, new ideas from I-436); journal.
