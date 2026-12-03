# PREREG251 — Cycle 251 (new family): named-sequence letter running keys (foreign / separator compass recitals; chemical element names and symbols)

Filed 2026-12-03 08:35 MST (UTC−7), **before** any plant, null or K4 run with `keys251.bin`. Base: origin/main **4607f14** (c250 published). Case file 236.
Slots (I-439): **251 new family**, 252 free, 253 audit. Seeds: plants **209828**, nulls **209829–209834**, timing-smoke text **209835** (see below); next free after this cycle **209836**.

## Why this family (choice among I-375 / I-336 / I-387 / I-418 / I-419 / I-431)
- **I-375 + I-387 chosen, as one family: named sequences read as LETTER running keys.** Case 222 tested the boxed compass only as English names without separators (plus abbreviations and numeric shadows); case 225 used Conway's atomic *numbers*, never element names or symbols as letters. Both are K1–K3-style "plain-sight" keys: an ordered recital anyone can write by hand, read on the KRYPTOS-keyed or themed tableaux.
- K1–K3 hooks (`[speculation]`, no source says Sanborn used any of these): the cribs are a compass point (EASTNORTHEAST) and a Berlin landmark (BERLINCLOCK) → the **German** rose (Nord, Nord zu Ost, Nordnordost, …) is the most direct reading of "Berlin + compass"; K2 uses **X as a separator** between sentences → the recital with an X after each name; KRYPTON is element 36, the KRYPTOS sculpture's namesake root.
- I-336 (Selectric typeball) still needs a primary typeball layout; I-418 / I-419 need the SAT frame (budget); I-431 needs a crib-first filter for ≈ 10¹⁰ perms. All stay queued.

## Disclosed before filing
- `gn217.c` unchanged (sha 97bae55f…d793, built `gcc -O2 -fopenmp`); `check237.py` unchanged (sha 42e8ad28…5a48); `audit238.py` unchanged (sha 07dc85bc…1970); `conway_table.py` / `las_wiki.txt` = case 225 files (used only to cross-check element symbols 1–92).
- **Timing smoke (declared):** before filing, `gn217` was run on ONE shuffled K4 text (seed **209835**, `smoke.txt` sha a70d9008…fb42) — direct at Y stride 10 and 1000, bank at row stride 100 and 1000 — to size the run (direct ≈ 120 s, bank ≈ 600 s for the full list). 0 hits. This text is **not** one of the nulls and is not used for any calibration. No K4, plant or null run was made.
- Because full-list bank / all.bin runs would take ≈ 22 min, the list is **tiered** (decided from the timing alone): every window direct; **tier B** (DE32, DE16, DE8, DEA32, EN32X: 11,940 windows) also behind bank.bin and all.bin. The other families behind the banks are a declared blind spot.
- Frozen list: `keys251.bin` sha256 **88bd88c2…9f31**, **67,128 windows** (`keys251.tsv` e5929401…8835; `keys251b.bin` = tier-B prefix, windows 0–11,939, sha 8b0bc9e5…6533; committed as `keys251.bin.gz`, `gzip -9 -n`, sha e1eefa2f…5b08). 15,556 candidates dropped as duplicates of earlier lists (keys217 / 218 / 221 / 221a / 222b / 233 / 234 / 236 / 237 / 239) or earlier in this list (DE32U 892, ELNUK 6,732, ELNUKX 7,932: mostly the shared US / UK text).
- `plants251.tsv` (sha dcd75d39…43c7, seed 209828) and `nulls251.tsv` (sha b61de986…c08b) generated before filing, not run. Plant windows by family: EN32X 6, DE32 5, EN32O 2, FR32X 2, DE16 2, ELN 1, DE32X 1, ELNX 1.

## Window families (`keys251.py`; cyclic, every character offset; readings cw / acw / rev; conv AZ0 / AZ1 / KA0 / KA1 as case 222)
| family | stream | letters | windows |
|---|---|---|---|
| DE32 / DE16 / DE8 | German rose, word map NORTH→NORD, EAST→OST, SOUTH→SUED, BY→ZU (NORDZUOST, NORDNORDOST, NORDOSTZUNORD …) | 317 / 135 / 45 | 3,804 / 1,620 / 540 |
| DEA32 | German abbreviations (N, NZO, NNO, NOZN, …) | 92 | 1,104 |
| EN32X | English 32 names, X after each name | 406 | 4,872 |
| DE32U | German with SUD for Süd | 298 | 2,684 |
| FR32 / FR16 / FR8 | French rose, by-points "base QUART neighbour" (NORDQUARTNORDEST, NORDESTQUARTNORD, …), hyphens dropped | 395 / 135 / 45 | 4,740 / 1,620 / 540 |
| EN32B / EN32O | English, BY spelled B / BY omitted | 358 / 342 | 4,296 / 4,104 |
| DE32X / FR32X | German / French, X after each name | 349 / 427 | 4,188 / 5,124 |
| ELN / ELNX | element names Z 1–103, US spelling (ALUMINUM, CESIUM, SULFUR); X-joined | 777 / 880 | 9,324 / 10,560 |
| ELNUK / ELNUKX | ALUMINIUM, CAESIUM, SULPHUR | 780 / 883 | 2,628 / 2,664 |
| ELS | symbols Z 1–103 concatenated (HHELIBEBCNOF…; 1–92 checked against Conway's table) | 192 | 2,304 |
| ELL | letters per element name, k = len + c, c ∈ {0, 1}, cw / acw | — | 412 |
Names 1–103 = the names in use in 1990 (104–109 were disputed then; declared blind spot). Sources: standard IUPAC names `[secondary]`; compass word forms: Bowditch table of points (English), standard German / French nautical usage `[secondary]`.

## Degeneracy audit (`audit238.py` unchanged) — pasted S / L / D lines
```
S k251 <every family> ANY 0   (19 families)
L k251 windows 67128 distinct 67128 sha256 88bd88c2f517c627
D within-list duplicate windows 0 cross-list duplicates (first occurrence elsewhere) 0
```
No F line (no CONST60 / DISTINCT3 / runs / SEATCONST / PERIOD12): letter streams, no caps.

## Model and commands (as cases 219–225)
`gn217` model Q, forms Vig / variant / Beaufort, hit = ≥ 23 / 24 crib seats (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73); key on plaintext or carved index; scopes direct (86,731² `alpha.bin`, contains A–Z and the KRYPTOS alphabet), bank (165,065 K3-style transposition rows) and all.bin (165,782 rows: K3-law decimations / routes), 144² `themed144.bin`.
`runA.sh`: K4 full scale (all windows direct; tier B behind bank and all.bin). **Nulls (declared now):** six shuffled K4 texts (209829–209834), direct at **Y stride 10**, bank / all.bin tier B at **row stride 20** (offset 0). `runP.sh`: gate P (ids 0–7 direct from the full list, 8–13 bank and 14–19 all.bin from tier B; odd ids carry one corrupted crib letter → 10 one-error plants; Y stride 1000 / row stride 2000 slices). Whole run `setsid timeout 720 ./runAll.sh` in its own process group (budget ≈ 8 min; timeout kills only that group). Length guard (I-437): `runA.sh` refuses any text that is not 97 letters.

## Gates and labels (frozen)
- **P:** 20 plants, pass ≥ 19 / 20 recovered with planted (w, form, X, Y, perm), Wilson reported. **T:** `check237.py` re-derives agreement for every H line of the plants and decrypts all 97 letters; mismatches 0.
- **Expected chance hits (I-425):** P(≥ 23 / 24 seats agree | random) = 6.6 × 10⁻³²; cells direct 1.51 × 10¹⁵, bank 2.45 × 10¹⁴, all.bin 2.46 × 10¹⁴ → expected false hits ≈ 1 × 10⁻¹⁶ (direct), 1.6 × 10⁻¹⁷ (each bank). A 0 for a null is the expected value; any null hit is a machinery alarm.
- **I-342 NC bar** for any decrypted K4 / null H line (as PREREG239); candidate only if NC ≥ bar **and** the 97 letters read as English with both cribs at the official positions.
- **Labels:** K4 0 hits with P passing → `EXACT-EXCL` within the frozen list, tier and model (one wrong crib letter tolerated); hits failing the bar and null-like → `NO-SIGNAL`; P failing → `INSUFFICIENT-DISCRIMINATION`; non-tier-B families behind the banks → `NOT TESTED` (blind spot, not a label on K4). The six nulls calibrate false hits (machinery), not power.

## Honesty clause
Any plain-English decrypt with both cribs at the official positions and NC ≥ bar is reported prominently and reproduced independently before being called a solution. Nothing is submitted anywhere.
