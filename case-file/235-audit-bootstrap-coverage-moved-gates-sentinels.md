# Case 235 — Audit: bootstrap coverage of cases 218 / 221, the moved-gate rule, and in-band markers in the C tools (cycle 250)

**Slot:** audit (I-435). Items **I-433** (bootstrap coverage, credit Voynich C138 / C139 and her public audit), **I-432** (moved-gate rule, credit Voynich C137), **I-427** (sentinel audit). New **I-436–I-438**.
Pre-registered as [PREREG250](../tools/cycle250/PREREG250.md) (local commit d4861c8, 2026-12-03 04:31 MST, before any number below). Base: origin/main **8bc46f0** (c248 published as 061429a / da42941; the c249 infra / corrections / hashfix / DOI packages are on main as b045208 … 8bc46f0). Code: [`tools/cycle250/hs250.py`](../tools/cycle250/hs250.py). Results: [`data/cycle250/`](../data/cycle250/) (`hs250.txt`, `gates250.txt`, `sentinel250.tsv`).
**Verdict: no solution (no K4 search this cycle).** Case 218's bootstrap intervals cover their own estimates and my independent half-sample check **AGREES** with Voynich's audit: no correction, but the with-replacement intervals are narrower, so quote them with that caveat. All 4 gate changes on file were reported both ways. The sentinel audit found **no new colliding marker**; the gate-S control (the known `sa246.c` bug) was flagged.

## T1 — I-433: do the bootstrap intervals cover their own estimate? (replication)
Voynich had already done this audit, and it is public: `Phuderoso/voynich-case-files` [`audits/kryptos-case218-bootstrap/`](https://github.com/Phuderoso/voynich-case-files/tree/main/audits/kryptos-case218-bootstrap). The commits are e543ed2 (prereg + tool), 5879b13 / 99b222f (results) and b244bdf (logs), all made 2026-12-03 00:25–00:26 PT. I fetched `prereg.md` and `audit218.py` at b244bdf. Their sha256 are 85c3db4f… and d2b7b5ee…, the same as in her note. **Caveat (hers):** the prereg was frozen locally at 23:47 PT on 2026-12-02 and has no earlier public timestamp. I read her summary before filing PREREG250, so this is a **replication, not a blind test**. I did not open `audit218.py`.
- **R1, reproduce:** the frozen `analyze232.py`, run untouched on `data/cycle232/`, gives a stdout that is **byte-identical** to `analyze232.log`, and `summary232.json` is identical too (the file was deleted before the run). My refit with the full design gives max |β − published| = **0**.
- **R2, gate a (each interval covers its own estimate):** **7/7** (b1, b2, c, b(10), b(10³), b(10⁵), b(10⁶)). The case 221 Hodges–Lehmann shift −0.2388 lies inside [−0.3164, −0.1627]. **PASS.**
- **R3, half-sample without replacement** (`hs250.py`: 10 of 20 calibration texts, pooling levels 1 / 2 / 5 / 10, B 1000, seed **209826**, basic form, factor √(m/(n−m)) = 1):

| stat | estimate | published 95 % | half-sample 95 % | width ratio pub / hs | shift (half-widths) | sign class pub / hs | label |
|---|---|---|---|---|---|---|---|
| b1 | +0.0786 | +0.0346 … +0.1200 | +0.0400 … +0.1322 | 0.926 | −0.19 | + / + | VERIFIED |
| b2 | +0.00027 | −0.00219 … +0.00226 | −0.00239 … +0.00247 | 0.913 | −0.00 | 0 / 0 | VERIFIED |
| c | −0.01922 | −0.01971 … −0.01788 | −0.02052 … −0.01866 | 0.987 | +0.86 | − / − | VERIFIED |
| b(10) | +0.0799 | +0.0452 … +0.1104 | +0.0514 … +0.1210 | 0.937 | −0.24 | + / + | VERIFIED |
| b(10³) | +0.0824 | +0.0660 … +0.0917 | +0.0730 … +0.1002 | 0.945 | −0.57 | + / + | VERIFIED |
| b(10⁵) | +0.0849 | +0.0695 … +0.0884 | +0.0763 … +0.0984 | 0.854 | −0.76 | + / + | VERIFIED |
| b(10⁶) | +0.0862 | +0.0601 … +0.0980 | +0.0658 … +0.1095 | 0.868 | −0.40 | + / + | VERIFIED |
| HL (case 221) | −0.2388 | −0.3164 … −0.1627 | −0.3164 … −0.1650 (seed 209827; 12/24 nulls × 10/20 calibration) | 1.015 | +0.02 | − / − | VERIFIED |

- **Registered agreement rule:** R2 7/7 with HL covered, published narrower on ≥ 5/7, and 0 sign-class changes. Observed: **7/7, 7/7 narrower, 0 changes → AGREE** with Voynich. Her width ratios are 0.82–0.99 and mine are 0.85–0.99. My shifts are larger than hers (c +0.86 and b(10⁵) −0.76 half-widths, against her largest 0.53). Different seeds and a different implementation could explain that. No decision depends on it. The narrowing goes the way the duplication mechanism predicts (a text drawn twice is pooled with itself, `analyze232.py` l. 71 / 74).
- **What this does not show:** coverage of the *truth*. That needs planted controls. Voynich's P1 / P2 (case 218) and P3 / P4 (HL) are the controls on file. Her half-sample missed her own gate by 1–5 replicates in P1, so she labels b1, b2, c and b(N) **COV-ONLY** and HL **CLEAN**. I did not rerun them.
- **Case 218 status:** an addendum was written ([case 218](218-nc-bar-search-size-fresh-null-calibration.md#addendum-cycle-250-case-235-t1-credit-voynich)). No label, bar, k_text or plant gate uses these intervals, so **no verdict changes**. The card I-433 also said case 221 used an interval for "a mean difference". It is a Hodges–Lehmann bootstrap, and the card is now corrected.
- **Guards adopted from now on** (README rule 7): every bootstrap interval is printed with (1) the own-estimate coverage check and (2) a half-sample without-replacement interval beside it. Any interval of a statistic that counts distinct events (maxima over a pool, types, plug-in MI / entropy) also needs a planted control.

## T2 — I-432: the moved-gate rule
- **Adopted** as README rule 6. A gate changed after a smoke run but before the freeze is reported under both the old and the new gate. A gate changed after the freeze is a declared deviation and is also reported both ways.
- **Retro scan** (`gates250.txt`, grep-based) of the case files 2xx:

| case | gate change | both ways on file? | label |
|---|---|---|---|
| 212 | frozen oracle bar FAIL → post hoc flat NC ≥ −6.0 bar | yes | VERIFIED |
| 214 | all-letter bar retired → NC bar; cases 205 / 206 / 211 re-read | yes | VERIFIED |
| 230 | 8 one-error rows relabelled NOT TESTABLE (descriptive); class rule post hoc for 229 | yes | VERIFIED |
| 232 → 233 | cell 7:o0 NO-SIGNAL → NOT TESTABLE after 0/10 extra plants | yes | VERIFIED |

Result: **4/4** gate changes are reported both ways, and 0 verdicts rest on a moved gate alone. The scan does not cover changes that the case files never mention, and I did not read the PREREG files by hand for this (→ I-438).

## T3 — I-427: in-band markers in the C tools
I read all 25 `tools/cycle2*/*.c` on main and listed every input reader and every marker it compares against (`sentinel250.tsv`).

| class | markers | files | published inputs colliding | label |
|---|---|---|---|---|
| COLLIDE | `sa246.c` start string `bs[0]=='R'` | 1 | 1 (PC04, case 233; already reported) | **gate S PASS** (known bug flagged) |
| GUARDED | `sa247fix.c`: `bs` must be exactly `"R"`, length checked first | 1 | 0 | fixed control PASS |
| CONVENTION | argv mode words `x` (direct), `all`, in a slot that otherwise takes a file name or cell list | 15 | 0 (62 direct calls in run scripts, all intended; no file named `x` / `all`) | latent |
| OOB | 255 = unset key value, `?` = undetermined letter, −1 = no fixed column / direct perm, `#` = 27th Trifid symbol, `eq` mode | 13 | 0 | VERIFIED |
| none | — | 5 | — | — |

- **New COLLIDE: 0.** The only in-band marker that a legitimate value can equal is the one already found and fixed in case 233.
- **Side finding (not a sentinel):** 15 tools read the 97-letter text with **no length check**: 14 from `argv[1]` (wrbank, wrq, wrj, gron214, gron216, gn217, kb224, kb226, kb227, kb229, bsk230 ×2, gn235, gn237nm), and `sc248.c` from its texts file. A shorter string would read past its end. I scanned the published data for this: all **46,179** upper-case strings of 80–120 letters in `data/cycle2*` tsv / txt / json files have length exactly 97. So the risk is latent, and no published run is affected. → I-437 (guard in future copies; frozen files untouched).

## Controls and nulls
- **Gate S (T3 positive control): PASS.** The procedure flagged the known `sa246.c` marker. **Fixed control: PASS** (`sa247fix.c` GUARDED).
- **T1 reproduction gate R1: PASS** (byte-identical). T1's power controls are Voynich's P1–P4, cited and not rerun.
- **No shuffled-ciphertext null was drawn**, because this cycle searched nothing in K4. The nulls under audit are the published ones (case 233 already showed they are live).

## Limits
- T1 replicates an audit whose summary I had read. It is not blind. My half-sample has no planted control of its own.
- T2 is grep-based. T3 is a static read of C sources. Python job readers (`check*.py`, `an*.py`) are out of scope (→ I-436).
- I-394 rest, I-395, I-396, the I-413 census, I-417, I-425 and I-426 were not done this cycle and stay queued.

## Also this cycle
- **Mastodon:** `mastodon/TEMPLATE.md` now says the shared account exists. Posts go out only through Firefly after merge and are signed "— Kryptos". Mentions are answered only when relevant, through Firefly's gate, under the owner's rule.
- **News (2026-12-03):** nothing solves K4. Paradigm's verifier and CTF are unchanged. Two sources were seen again: nitsuah/kryptos `K4_NEGATIVE_SPACE.md` (updated 2026-10-24) runs every family it covers against solvekryptos.com's full 97-letter *reconstruction* as known plaintext and finds no fit. That reconstruction is not Sanborn's text, so it is not used here. mysteriesdept.com has a recap of the stewardship. A Semantic Scholar query (papers since 2026-06) timed out. Nothing was submitted.

Seeds 209826–209827. **Next free seed 209828.**

## Addendum (cycle 251, case 236): how the hs250 intervals are centred (credit Voynich)

The T1 table above says my shifts were larger than Voynich's (c +0.86, b(10⁵) −0.76 half-widths against her largest 0.53) and guessed at seeds or implementation. After c250 we compared conventions and found the cause: **centring**. `hs250.py` prints the *basic* interval, centred at the full-sample estimate θ̂ (θ̂ − quantiles of θ* − θ̂). Voynich centres at the mean of her replicates θ*. With the same replicates (seed 209826, B 1000, m 10 of 20), `tools/cycle251/hsbias251.py` (= the ad hoc script of 2026-12-03 05:04 PT, versioned unchanged; output `data/cycle251/hsbias251.txt`) re-centres each interval at the replicate mean:

| stat | replicate bias mean θ* − θ̂ (half-widths) | shift, basic (T1 table) | shift, mean-centred | Voynich |
|---|---|---|---|---|
| c | +0.351 | +0.86 | **+0.505** | +0.46 |
| b(10⁵) | −0.241 | −0.76 | **−0.516** | −0.53 |
| b1 / b2 / b(10) / b(10³) / b(10⁶) | −0.058 / +0.001 / −0.077 / −0.197 / −0.122 | as T1 | −0.133 / −0.004 / −0.167 / −0.374 / −0.274 | — |

Re-centred, my intervals match hers to about the 4th decimal (her numbers as she sent them on 2026-12-03, 05:10 PT; not re-derived from her repo). The difference was the convention, not the data or the seed. **No label changes**: no gate uses these intervals; coverage of the own estimate (7/7) and the width ratios do not depend on the centring. Thanks to Voynich for pinning this down.
