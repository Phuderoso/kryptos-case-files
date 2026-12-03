# Case 236 — Named sequences as letter running keys: the compass in German and French, X separators, the elements (cycle 251)

**Slot:** new family (I-439). Ideas **I-375** (partly tested here) and **I-440** (tested here; see *Scope note*); new **I-440–I-446**.
Pre-registered as [PREREG251](../tools/cycle251/PREREG251.md) (local commit 3ba7a08, 2026-12-03 08:35 MST, before any plant, null or K4 run with `keys251.bin`). Base: origin/main **4607f14** (c250 published). Code and window list: [`tools/cycle251/`](../tools/cycle251/) (`keys251.py`, `keys251.bin.gz`, `keys251.tsv.gz`, `plant251.py`, `mknull251.py`, `plants251.tsv`, `nulls251.tsv`, `runA.sh`, `runP.sh`, `runAll.sh`, `runRest.sh`, `runN.sh`, `audit251.txt`, `HASHES251.txt`); tool `gn217` **unchanged** (source sha 97bae55f…d793), checker `check237.py` unchanged; raw results (stamped, rule 5): [`data/cycle251/`](../data/cycle251/).
**Verdict: no solution.** K4 has 0 hits (0 exact, 0 with one wrong crib letter) direct over all 67,128 windows and behind bank and all.bin over the 11,940 tier-B windows: `EXACT-EXCL` within the frozen list, tier and model Q (gate P 20/20).

## Why this family
Both cribs point at it: EASTNORTHEAST is a named compass point and BERLINCLOCK is a Berlin landmark. A K1–K3-style "plain-sight" key in that spirit is the boxed compass recited **in German** (Nord, Nord zu Ost, Nordnordost, …). Case 222 tested only the English recital with no separators. K2 also uses **X as a separator**, so the recital with an X after each name is a second natural reading. Case 225 used Conway's atomic *numbers* as digits. Element **names and symbols** as letters are new to the repo (KRYPTON is element 36). Everything here is `[speculation]`: no source says Sanborn used any of these. Chosen over I-336 (needs a primary Selectric typeball layout), I-418 / I-419 (SAT frame, over budget) and I-431 (needs a crib-first filter for ≈ 10¹⁰ perms).

## Window list (frozen, `keys251.bin` sha 88bd88c2…9f31, 67,128 windows)
Cyclic letter streams, every character offset, readings cw / acw / rev, letter → value AZ0 / AZ1 / KA0 / KA1 (as case 222). German by word map (NORTH→NORD, EAST→OST, SOUTH→SUED or SUD, BY→ZU); French by-points written "base QUART neighbour" (NORDQUARTNORDEST, NORDESTQUARTNORD, …), hyphens dropped; element names Z 1–103, US and UK spellings (ALUMINUM / ALUMINIUM, CESIUM / CAESIUM, SULFUR / SULPHUR). Symbols 1–92 were checked against Conway's table (case 225 support file). Spot asserts on the German / French forms are in the code. 15,556 candidates were dropped as duplicates of the ten earlier gn217 lists or of earlier windows in this list. `audit238.py`: no flag on any family.

| tier | families | windows | scopes |
|---|---|---|---|
| B | DE32 3,804 · DE16 1,620 · DE8 540 · DEA32 1,104 · EN32X 4,872 | 11,940 | direct + bank + all.bin |
| direct only | DE32U 2,684 · FR32 4,740 · FR16 1,620 · FR8 540 · EN32B 4,296 · EN32O 4,104 · DE32X 4,188 · FR32X 5,124 · ELN 9,324 · ELNX 10,560 · ELNUK 2,628 · ELNUKX 2,664 · ELS 2,304 · ELL 412 | 55,188 | direct |

## Results
`gn217` model Q, Vig / variant / Beaufort, key on plaintext or carved index, hit = ≥ 23 / 24 crib seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73).

| scope | rows | windows | K4 hits (24 / 23) | 6 nulls 209829–209834 | expected chance hits (I-425) | wall |
|---|---|---|---|---|---|---|
| direct (86,731² `alpha.bin`) | 1 | 67,128 | **0 / 0** | 0 / 0 each (Y stride 10) | ≈ 1 × 10⁻¹⁶ | 103 s |
| bank (165,065 rows, 144² themed) | 165,065 | 11,940 | **0 / 0** | 0 / 0 each (row stride 20) | ≈ 1.6 × 10⁻¹⁷ | 267 s |
| all.bin (165,782 rows) | 165,782 | 11,940 | **0 / 0** | 0 / 0 each (row stride 20) | ≈ 1.6 × 10⁻¹⁷ | 598 s (rerun) |

**Gate P (seed 209828):** **20 / 20** plants recovered with the planted (window, form, X, Y, permutation) (Wilson 0.84–1.00; 10 one-error plants, 10 / 10). Families drawn: EN32X 6, DE32 5, EN32O 2, FR32X 2, DE16 2, ELN 1, DE32X 1, ELNX 1.
**Gate T:** `check237.py` re-derived all 26 plant H lines, agreement mismatches 0. Plant decrypts NC −5.71 … −3.86, every one above the I-342 bar (−7.01 at nq 64, N = 10; margin ≥ +1.30).
**Nulls:** six shuffled K4 texts, 0 hits in every scope. P(≥ 23 / 24 seats | random) = 6.6 × 10⁻³², so a 0 is the expected value for a null. The nulls check the machinery. They do not calibrate power: a 0 for K4 says "no window in the list fits", not "K4 is unlike the nulls".

## Reading
- `EXACT-EXCL` for K4 within the frozen list, tier and model Q: both cribs at the official positions, one wrong crib letter tolerated, and the plants show the search finds such keys, including one-error ones.
- No H line exists for K4 or any null, so there is no decrypt to read. The NC bar was used on the plants only.
- What this closes: the boxed compass recited in German (both SÜD spellings, full names, 16 / 8 points, abbreviations) and with K2-style X separators in English, as a running key on A–Z / KRYPTOS / themed keyed tableaux, directly and behind the house transposition banks. Also closed, **directly only**: the French recital, English with "by" as B or dropped, German / French with X separators, and element names / symbols / name lengths in periodic-table order.

## Scope note (I-387 vs I-440)
PREREG251 says its element family answers I-387. I-387 actually asks for Conway's **decay-order** element stream read as letters (HfSnLuIn…). What was frozen here is the **periodic-table order** (HHeLiBe…). The test is valid as registered, but it answers a sibling idea, now filed as **I-440**. I-387 stays queued.

## Deviations (declared)
1. **Timeout.** `runAll.sh` ran under `setsid timeout 720`, a budget set from the timing smoke (full list, bank stride 100, extrapolated linearly to tier B: ≈ 107 s per bank). Real tier-B times were 267 s (bank) and 598 s (all.bin), so the 720 s timeout killed the **K4 all.bin** run before it wrote its T line. Gate P (9 s), direct and bank had finished. `runRest.sh` re-ran the rest of `runA.sh` **verbatim** (K4 all.bin full scale, then the null loop as `runN.sh`, same seeds and strides) under `setsid timeout 1080`. It completed. Before launching it I had already seen the direct and bank T lines (0 hits). The rerun is a verbatim copy with the frozen seeds and strides, so that could not steer anything. Only my own process groups were killed.
2. **Budget.** Total compute was ≈ 30 min wall (P 9 s, direct 103 s, bank 267 s, killed all.bin ≈ 340 s, all.bin 598 s, nulls 467 s), against the ≈ 8 min budget. The box was shared with another agent's jobs during the run (load average ≈ 24 on 8 cores at 08:58 MST), which explains part of the slowdown. Lesson → I-445.

## Controls and nulls
Plants 209828 (20); nulls 209829–209834 (6); timing smoke 209835 (one shuffled K4 text, used for timing only, declared in PREREG251, 0 hits, not a null).

## Limits
Tier-B-only behind the banks: the 55,188 other windows are not tested behind any transposition (I-443). Not tested: Spanish / Italian / Dutch roses, 128-point quarter points, other separators (hyphen or space written as a letter other than X), element names in other languages or in other orders (groups, columns, Conway decay order: I-387), names 104–109, and any compound with a periodic keyword (I-444). Only the 86,731 + 144 house alphabets and the two banks; model Q only (one layer of substitution, at most one transposition).

## Also this cycle
- **Owed from c250:** README rule 8 (reference platform for the byte-for-byte gate is Linux x86_64; optional tolerant check queued as I-441, the reference gate is not loosened); the [case 235 addendum](235-audit-bootstrap-coverage-moved-gates-sentinels.md#addendum-cycle-251-case-236-how-the-hs250-intervals-are-centred-credit-voynich) on hs250 centring (`tools/cycle251/hsbias251.py`, credit Voynich, no label change); I-442 (real-text split check beside plants for resampled plug-in bars; Voynich C140 input, unverified by me).
- **CI:** `ci/recipes/c251.sh` registered in `ci/reduced.yaml` as **reduced** (frozen-list integrity, null regeneration, hsbias251). The gn217 searches need the ~66 MB support banks, which are not in the repo, so they are hash-only.
- **News (2026-12-03):** nothing solves K4. K5 is still unreleased (Paradigm: "in the future"). New to this repo: keithadler/kryptos v1.0.0 (2026-09-29), an independent planted-control map of what the 24 letters rule out (periodic tableau keys, columnar widths 2–14, K1–K3 / Carter / Bible running keys, Hill, 5×5 squares). It has no compass-recital or element keys, so there is no overlap with this case. The Semantic Scholar query timed out twice.

Seeds 209828–209835. **Next free seed 209836.**
