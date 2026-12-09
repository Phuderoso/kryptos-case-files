# PREREG266 — Gromark with both alphabets arbitrary: crib power behind the frames, and the English step at L 6–7 (cycle 266, new family, I-527)

Written and committed **before** any K4 statistic of this cycle. Nothing in this file was computed on K4.
**Smoke (declared, not K4):** the kernel was validated and timed only on (a) case 63's published non-K4 texts (CTL1–4, NULL0–5:
census L 4–7 reproduces all **40/40** published counts, `data/cycle266/pre_census_case63_controls.txt`), (b) one shuffle of K4's
letters with the smoke seed **209941** (direct L 2–7, frames stride 20, a 1/10 all.bin slice at L 5, a 1/1 bank run at L 2–3), and
(c) the case 63 controls' true primers for annealer timing. On the smoke shuffle, random text fits at L 5 in 16,210 of 16,578
all.bin frames (ix 0) and at L 2 in 18 % of bank frames: that is why Part P below is framed as a power census.
Plants (`plants266.tsv`, seed 209942) and nulls (`nulls266.tsv`, 209943–209948) were generated; two registered plants (P00, P01)
went through the pipeline once in the smoke run with a 2 × 3 M annealer (P00 missed, P01 found); nothing else registered was run.

## Why this item
I-529 put cycle 266 in the new-family slot with I-527 first. Case 250 Part C mapped kryptosbot's "only partly tested" list:
Gromark with keyed alphabets on both sides is covered here only **direct** at base 10, L ≤ 6 (case 63 decrypted L 5 in full and
L 6 without a null; case 11 SAT bounds; case 143 one error), while behind transpositions the plain side was A–Z / KRYPTOS only
(cases 164 / 165 / 176). I-527 is therefore a real gap, and its two halves have very different value:
- **Behind a transposition** both alphabets free leave the 24 crib letters almost no power (smoke above). A full English search
  over millions of fits is out of budget. This cycle states the power exactly on K4 and nulls (Part P), so the gap is closed
  as "the cribs cannot decide" rather than left open, and the English route is queued with a cheaper screen.
- **Direct L 7** (3,834 primers for K4 per case 63) has never been read, and **L 6** was read without a null. Both fit one cycle
  of annealing with nulls and plants (Part E). That is where a readable decryption could still hide.
Chosen over I-336 / I-387 / I-418 / I-419 / I-431 / I-444 / I-508 because it is the only listed outside "partly tested" gap.

## Model (frozen)
Base 10, primer of length L, d[i] = d[i−L] + d[i−L+1] mod 10 (cases 63 / 143 / 164). Plaintext index i is carved at S[i]
(repo convention); D_i = C[S[i]]; key index g(i) = i (**ix 0**, Gromark on the plaintext index, then transpose) or S[i]
(**ix 1**, transpose first). y(D_i) = x(p_i) + d[g(i)] mod 26 with x = PA⁻¹ and y = CA⁻¹ **both arbitrary permutations**.
Beaufort and variant are the same model with x or y reflected (plants P03 / P07 / P11 / P15 are Beaufort). Cribs EASTNORTHEAST
at 0-based 21–33 and BERLINCLOCK at 63–73. **One error** = feasible after dropping one crib slot (a wrong crib letter or a wrong
carved letter there).

## Tool
`gm266.c`: per frame the 24 crib edges form a graph independent of the primer; a spanning forest compiles it into cycle
constraints (signed digit sums ≡ 0 mod 26) and injectivity constraints (≢ 0); a primer is feasible iff all hold. `sa` mode is a
hard-constrained annealer (all 24 crib equations hold at every step; moves = swap two free letters on one side, or shift a crib
component), score = mean natural-log quadgram over the 94 quadgrams (`qg.bin`, sha256 4a02ba4e…9f69, the house table).

## Parts and rules
- **Part D (direct census):** K4 and nulls, every primer, L 2–8 strict, L 2–7 one-error. Per (L, mode): K4 = 0 → `EXACT-EXCL`
  (power stated as the number of nulls with ≥ 1 fit); K4 > 0 → `INSUFFICIENT-DISCRIMINATION` for the crib filter at that L
  (K4's count ranked among the nulls, descriptive).
- **Part P (behind the frames):** bank.bin (165,065 columnar, sha256 004ffc24…e862) and all.bin (165,782 K3-law decimations and
  routes, sha256 8a9e1b32…e857), every 20th frame, ix 0 and ix 1, L 2 strict + one-error and L 3 strict. Same rule per cell.
  Descriptive: frames with ≥ 1 fit.
- **Part E (English step, direct L 6 and L 7, strict):** every K4 feasible primer annealed with R = 2 restarts × 4,000,000
  iterations, seed 209950. Null pools: per null 60 (L 6) and 100 (L 7) feasible primers drawn with `random.Random(209949·10 +
  null·2 + L)`, same annealer. **Statistic:** max stage score over K4's primers per L. **Threshold T\* = −4.60** (case 63: planted
  English −4.04 … −4.21, shuffles −5.07 … −5.21).
  - **Gate S (sensitivity):** plants P00–P15 (8 at L 6, 8 at L 7; 4 Beaufort), true primer only, same annealer: score ≥ T\* and
    ≥ 90 / 97 letters equal to the planted text. Need **≥ 12 / 16**.
  - **Gate F (false alarm):** every null-pool score < T\* (0 / 960 needed).
  - K4 max ≥ T\* → **CANDIDATE**: the text is read; the deep stage (below) reruns it; "solution" only for full coherent English.
    Gates S and F pass and K4 max < T\* → **`NO-SIGNAL`** (a search, not a proof; per-primer sensitivity = gate S rate).
    Gate S < 12 / 16 or gate F fails → **`INSUFFICIENT-DISCRIMINATION`**.
  - Descriptive: K4 per-primer scores against the pooled null scores (quantiles, Mann–Whitney); **deep stage** R = 8 × 16 M
    on K4's top 5 per L (never used for the label unless ≥ T\*).
- **Gate T:** (1) census regression: 40/40 case-63 non-K4 counts (done, above) and K4 direct L 4–7 must equal case 63's published
  3 / 39 / 412 / 3,834; (2) `check266.py` (pure Python, own union-find): strict feasibility of 2,000 random primers per (text, L)
  for K4, NULL1, NULL2, P00, P08 at L 6 and 7, every K4 F line at L 6–7, and 20 frames × 100 primers (L 2) per (set, ix) for K4
  and NULL1 against single-frame `gm266` runs: **0 mismatches**; (3) replay of every annealed text (cribs present, and the 97
  pairs (D_i, d_g(i), p_i) consistent with some PA, CA): **0 failures**.
- **Census controls:** direct plants P00–P15 true primer in F at their L (16/16 required); one-error plants P16–P19 (one carved
  crib letter changed) true primer in F ∪ E (≥ 3/4); frame plants P20–P23 (bank ix 0 L 2 / L 3, all.bin ix 1 L 2 / L 3) found on
  their own frame (4/4).

## Budget, seeds, blind spots
`setsid timeout` around each stage, own process group, OMP 8; census + frames ≈ 1 min, anneal ≈ 8 min (resumable: finished
configs are skipped on restart; any restart is reported). Seeds: 209941 smoke, 209942 plants, 209943–209948 nulls, 209949 pool
draws, 209950 annealer. Next free seed **209951**. Case file **251**.
Not covered (declared now): the English step behind any transposition; one-error in Part E; L ≥ 8 English; bases ≠ 10; the
periodic (keyword-offset) Gromark with a free plain alphabet; non-ACA chain rules.
