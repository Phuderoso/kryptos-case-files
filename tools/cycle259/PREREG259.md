# PREREG259 — Audit: case 242 B's order effect after look-elsewhere and a cipher null (I-475); LOAD-MISMATCH retro-check of cases 238–243 (I-481) (cycle 259, audit slot)

Written and committed **before** `au259.py run` is ever executed. The tool has only been run in `smoke` mode (seed 209884), where a Vigenère A–Z cipher text stands in for K4 and K4 is never scored (`smoke259.txt`). No new K4 number is quoted here; the case 242 numbers cited are the published ones.

## Why these items
Pointer I-483 gives 259 to the audit list: I-394 rest, I-395, I-425, I-442, I-475, I-481. Two of them bear on published cases of this week. **I-475:** in case 242 B, three of ten correlated cells gave p_N1 0.029–0.045 (K4's letter *order* scores a little above shuffles of its own letters), with no correction across cells and no cipher null. That sentence is in a published case and needs either a corrected number or a withdrawal. **I-481:** Voynich's K105 lesson (a null that changes the denominator of a share can make a "not testable" or a "signal" that belongs to the null); cases 238–243 have share-shaped statistics and have never printed the null's denominator beside the real one. I-394 rest, I-395, I-425 and I-442 stay queued (larger, no published sentence at stake today).

## Code
`tools/cycle259/au259.py` imports `tools/cycle257/ld257.py` (statistic S, plants, trigram model), `tools/cycle255/cn255.py` (cipher strata) and `tools/cycle253/fp253.py`, all **unchanged** (hashes in `HASHES259.txt`). Run: `setsid timeout 480 ./run259.sh OUTDIR` in its own process group (smoke timing suggests ≈ 3–4 min). Only that group may be killed.

## Design (frozen)
**Statistic** (case 242 B, unchanged): S(alph, q), w 2, the ten cells AZ / KA × q ∈ {0.2, 0.33, 0.5, 0.7, 0.9}, computed on the 73 non-crib letters with the cribs clamped. For a text x and a reference set R of texts with x's 73 non-crib letters in random order: z_cell = (S(x) − mean_R) / sd_R, **Zmax = max over the 10 cells** (the one correction across cells); also p_cell and minp (secondary).

- **Gate RC:** regenerate case 242's own N1 stream (209873) and recompute K4's ten p_N1 and S values; they must equal summary257.json (|Δp| < 1e-12, |ΔS| < 1e-9).
- **Gate RT:** one full-text cipher draw per stratum S1–S6 decrypts back to its plaintext (cn255 `decrypt_scalar`) and its crib seats equal the seat-only encryption: 6 / 6.
- **A1 (primary, look-elsewhere):** reference R = 2,000 shuffles of K4's non-crib letters (209885). Calibration: 1,000 pseudo-K4 texts (fresh shuffles, 209886) scored against the same R. **p_fw = (1 + #{pseudo Zmax ≥ K4 Zmax}) / 1,001.** NEG gate: 500 further shuffles (same stream, after the 1,000) through the same p_fw; the count with p_fw ≤ 0.05 must be ≤ the Binomial(500, 0.05) 0.99 quantile. **Power:** 20 sparse-key plants per (tableau AZ / KA, q 0.5 / 0.9) (ld257 `sparse_plants`, 209889), each with 100 shuffles of its own letters; detected if its Zmax exceeds the calibrated q95 of the pseudo-K4 Zmax. **Label:** p_fw < 0.05 → `ABOVE-SHUFFLE-NULL`; p_fw ≥ 0.05 and power at q 0.9 ≥ 0.8 on both tableaux → `NO-SIGNAL`; otherwise `INSUFFICIENT-DISCRIMINATION`.
- **A2 (primary, cipher null):** 60 full 97-letter cipher texts per stratum S1–S6 of case 240 (period 5–10, K1–K3 English windows with the cribs at the official seats; 209887), each with 100 shuffles of its own letters (209888); Zmax per text. K4's Zmax is recomputed on the first 100 texts of R for a like-for-like comparison. **Pooled p = (1 + #{Zmax ≥ K4}) / 361.** **Label:** pooled p ≥ 0.05 → `CIPHER-NULL-EXPLAINS`; < 0.05 → `SURVIVES-CIPHER-NULL`. Per-stratum p, Spearman(load, Zmax) and the count of texts with load ≥ 11 are descriptive.
- **A3 (descriptive, C147 form):** shuffle only one non-crib block at a time (0–20, 34–62, 74–96; 500 each, 209891); per-cell mean drop of S; `max_influence_unit` = the block with the largest drop.
- **A4 (descriptive, K105 form):** doubled letters at adjacent non-crib pairs, K4 vs R; p_fw(Z) among the calibration texts with at least K4's doubles count.
- **B (descriptive, I-481):** for each registered null of cases 238–243, the denominator D (seats, or letters, or n_S of the best set) and the event count E (load at w 2), real vs null mean; **flag `LOAD-MISMATCH` if D_null / D_real lies outside 0.8–1.25**, else `LOAD-MATCHED`. Fresh draws 209890 (5,000 for the 238 / 239 nulls, 2,000 S1 for the drop-one form of 241 / 243); case 240 strata and case 242 A frame maxima from the stored summaries. Case 240's conditional p "given load ≥ 11" is printed with its own denominator (the number of null texts that had that load).
- **K104 readout on case 242 A (descriptive, Voynich's request):** for each (tableau, w), the null mass at K4's frame maximum and p with ≥ and with >.

## What would change what
- A1 `NO-SIGNAL` or `INSUFFICIENT-DISCRIMINATION`: case 242's sentence about K4 beating its shuffles at high q gets an addendum: after the correction across cells it is not there (or not testable).
- A1 `ABOVE-SHUFFLE-NULL` and A2 `CIPHER-NULL-EXPLAINS`: the order effect is what classical ciphers of English produce; not a lead.
- A1 `ABOVE-SHUFFLE-NULL` and A2 `SURVIVES-CIPHER-NULL`: queued as a weak descriptive lead with A3 / A4 as pointers; still not a decryption.
- B: any `LOAD-MISMATCH` gets a CORRECTIONS row and an addendum on the case concerned.

## Seeds
209884 smoke and RT; 209885 A1 reference; 209886 A1 calibration + NEG; 209887 A2 texts; 209888 A2 shuffles; 209889 plants (and their shuffles); 209890 B; 209891 A3. **Next free seed after this cycle: 209892.**
