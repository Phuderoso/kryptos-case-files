# Case 253 — The 2,064 corrected K2 word-length windows, rerun (cycle 270)

**Slot:** free (I-540: 270 free, I-521 preferred). Idea **I-521** (tested here); method notes **I-528** (typed-text source), **I-545** (K4 only by flag); new **I-546–I-549**.
Pre-registered as [PREREG270](../tools/cycle270/PREREG270.md) (local commit de496a1, 2026-12-10 08:33:38 MST, before any plant, null or K4 run with `keys270.bin`). Base: origin/main **8784cfc**. Code: [`tools/cycle270/`](../tools/cycle270/) (`mk270.py`, `run270.py`, `qg270.c`; plants / nulls tsv); tools `gn217` and `check237.py` **unchanged**; raw results: [`data/cycle270/`](../data/cycle270/).

**Verdict: no solution.** K4 has 0 hits (0 exact, 0 with one wrong crib letter) in all three scopes over the 2,064 corrected windows: `EXACT-EXCL` within that list and model Q (gate P 24 / 24, nulls 0 / 6). The English-score step (Part Q, direct, themed alphabets) is `NO-SIGNAL`: K4's best decrypt scores −6.8373, far below T\* = −4.60 and below all six nulls. The K2 word-rhythm claim withdrawn in [case 250](250-audit-key-list-values-k2-word-stream.md) is restored, with this case as its evidence and the scope stated below.

## Why this item
Case 250 found one wrong word in `keys233.py`: "SEVEN SEVEN DEGREES" where K2 reads "SEVENTY SEVEN DEGREES" (a 5 where a 7 belongs in the word-length stream). 344 windows of [case 219](219-arithmetic-sequence-key-streams.md) (W2 150, W4 194) and 1,720 of [case 220](220-multiplied-arithmetic-key-streams.md) (W2 750, W4 970) had tested that wrong stream, and none of the corrected windows was in any tested list. The claim about K2's word rhythm was withdrawn until a rerun (I-521). The idea itself (word lengths of K1–K3 as a key) is `[speculation]`: no public source says Sanborn used it.

## The list
`mk270.py` re-derives every row of `data/cycle265/corrected_W.tsv` with its own code from the word splits of [case 02](02-solved-sections.md), with the K2 letters asserted equal to the machine decryption (`analysis/k1_k3_decryptions.txt`). The typed text comes from case 02, not from the generator (the I-528 lesson). k_i = a · ((L[(o + i) mod n] + c) mod 26) mod 26, with L = word lengths of K2 (n = 75) or of K1 + K2 + K3 (n = 163), a = 1 (keys233) or 3, 5, 7, 9, 11 (keys234), c ∈ {0, 1}, forward, offsets as filed.
- 0 derivation mismatches out of 2,064. Every window passes over the SEVENTY term (word 63 of K2; word 76 of K1–K3).
- 0 duplicates. 0 windows equal to a window of keys217 / 218 / 221 / 221a / 222b / 233 / 234 / 236 / 237 / 239. 0 windows constant on the 24 crib seats.
- `keys270.bin`: 2,064 windows, sha256 `9c2d6a20…4d74` (hash only; rebuilt in CI from the committed tsv).

## Method (as cases 219 / 220 / 223)
`gn217` model Q: forms Vigenère / variant / Beaufort over two keyed alphabets. Direct 86,731² (`alpha.bin`); bank (165,065 rows) and all.bin (165,782 rows) with 144² themed alphabets, both directions, both key-index conventions. Hit = ≥ 23 / 24 crib letters (EASTNORTHEAST 0-based 21–33, BERLINCLOCK 63–73). **Part Q:** `qg270` decrypts each text under every themed X × Y (144²), every window and form, direct only (128,397,312 decrypts per text), and scores the mean log10 quadgram over 94 quadgrams (house `qg.bin`).

| scope | rows | window-pair-forms | K4 hits (24 / 23) | 6 nulls 209973–209978 | K4 time |
|---|---|---|---|---|---|
| direct | 1 | 4.66 × 10¹³ | 0 / 0 | 0 / 0 each (full) | 3 s |
| bank | 165,065 | 4.11 × 10¹⁰ | 0 / 0 | 0 / 0 each (row stride 10) | 115 s |
| all.bin | 165,782 | 4.13 × 10¹⁰ | 0 / 0 | 0 / 0 each (row stride 10) | 128 s |

(gn217 counts "pairforms" differently in the two loops: direct counts X candidates per (Y, window, form), the families count (row, dir, ix, X, Y, form). The numbers are as printed in the T lines.)

**Gate P (seed 209979): 24 / 24** plants recovered with the planted (perm, dir, ix, X, Y, form, window): 8 direct, 8 bank, 8 all.bin, 12 of them with one wrong crib letter (Wilson 95 % 0.86–1.00). **Gate T:** `check237.py` re-derived every plant H line, 0 agreement mismatches. Best plant decrypt quadgram −4.90 … −4.20.
**Gate Q (seed 209980): 6 / 6** quadgram plants have the planted text as top-1 decrypt (−4.578, −4.339, −4.457, −4.545, −4.403, −4.220). All six also sit at or above T\*, but Q0 only by 0.02: K1–K3 English with 24 crib letters written over it is close to the bar.
**Nulls:** six shuffled K4 texts, 0 hits in every scope.

## Part Q (English score)
| text | max quadgram | decrypts ≥ T\* | best crib agreement (any decrypt) |
|---|---|---|---|
| K4 | **−6.8373** | 0 | 9 / 24 |
| nulls 209973–209978 | −6.7997, −6.7798, −6.8057, −6.7664, −6.8092, −6.7658 | 0 each | 10, 10, 10, 10, 9, 10 |

Rank p for the maximum = (1 + 6) / 7 = **1.00** (all six nulls score above K4). Best crib agreement: 6 / 6 nulls at or above K4. K4's top five decrypts are letter salad (`NJECIAPWINIRJCWRRHW…`). **`NO-SIGNAL`**. With 6 nulls the smallest reachable p is 1/7, so Part Q could only ever pass the T\* check and give texts to read; it was not a significance test.

## Reading
- `EXACT-EXCL` for K4 within the 2,064 corrected K2 word-length windows (W2 and W4; a ∈ {1, 3, 5, 7, 9, 11}, c ∈ {0, 1}, forward), model Q, direct (86,731² alphabets), bank and all.bin (144² themed), one wrong crib letter tolerated. The plants show the search finds such keys, including one-error plants in every scope.
- Together with case 219 / 220's W1 and W3 rows (unaffected) and this rerun, the word-length streams of K1, K2, K3 and K1–K3 are now tested with the correct text. The case 250 withdrawal is closed (addenda on cases 219, 220 and 250).
- No H line, so the I-342 NC bar was again not exercised on K4.

## Deviations (declared)
- **Wall time over budget.** The registered run took 08:33:42–08:47:26 MST (≈ 14 min) instead of the planned ~8 min. The box load average rose to ~40 from other processes during the nulls (one null took 150 s instead of ~40 s). Nothing was stopped or changed: the run finished inside its own `setsid -w timeout 840` group, about 10 s before the limit.
- The bank / all.bin nulls ran at row stride 10, as pre-registered (precedent cases 220 / 222 / 223). This is a machinery check, not a power calibration.
- Smoke before the PREREG, declared there: timing on a uniform random text, and one quadgram plant (Q0). No K4 statistic was seen before the commit; `run270.py` refuses the K4 stage without `--k4`.

## Compute
gate P 5 s, gate Q 44 s, 6 nulls 520 s (load ~40), K4 3 + 115 + 128 + 8 s. One owned process group (`setsid -w timeout 840`); no other process was touched. CI: `bash ci/recipes/c270.sh` (≈ 40 s: list re-derivation, nulls, K4 direct, 8 direct plants, Part Q on K4 and on Q0).

## News check (2026-12-10)
No verified K4 solution. Paradigm's verifier and CTF are still running. The fmsg.ai agent hackathon (open since 28 Nov, US$5,003, judged with Paradigm's verifier) is still unsolved. glthr.com "Why the W matters" (28 Nov, updated 5 Dec) adds a "disclosure protocol" for a future claimed solution but no method. Cabal Watch (4 Dec) and Prime Report (6 Dec) retell the Smithsonian / auction story; nothing new. Semantic Scholar (asta connector): two timeouts (MCP −32001), so nothing was read and no "no precedent" line is drawn from it (I-543).

## Blind spots
Reverse-direction word streams; multipliers outside {1, 3, 5, 7, 9, 11} and constants outside {0, 1}; other word splits of K2 (the X separators as words, "LAYER TWO" vs "ID BY ROWS", the undeciphered "?" positions); word lengths of other texts; Part Q only in direct scope with themed alphabets (not the 86,731 direct alphabets, not behind permutations); bank / all.bin nulls sampled; two or more wrong crib letters.
