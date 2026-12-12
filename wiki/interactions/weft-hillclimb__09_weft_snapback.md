# Corpse Interaction Profile — `weft-hillclimb__09_weft_snapback` (`WEFT-Snapback`)

- **Source Remnant:** [`remnants/weft-hillclimb__09_weft_snapback/TOMB.md`](../../remnants/weft-hillclimb__09_weft_snapback/TOMB.md)
- **Parent Status:** `EXCLUDED_PARTIAL_TRACK` (`weft-hillclimb` stays active; `PRE_EXEC_KILL`, `0` code run)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`b2ccc402` pre-execution math):**
  - Porting `07_weft_radon` (`markov_buf = 3`) to ssDNA `±100 bp` flanks fails algebraically on `2–6 bp` Polθ snap-back primers: expected helper rungs = **`0.00`** for `m <= 3` stems and **`0.50`** for `m = 4`, giving `Z = 0.00–0.34` across $K_c = 60\text{–}120$ anti-diagonals while random `100 bp` flanks hold **`66.8`** exact `3-bp`, **`16.0`** `4-bp`, and **`140.7`** `6-bp <= 2-mm` hairpins.
  - Meanwhile `DNAfold` dominates `>= 8 bp` stems, and upstream `SBS2 vs SBS13` APOBEC3A hairpins cancel (`G² = 8` in `03_weft_repair`).
- **Salvaged Primitive:** **`PRIM-09`** (`1D j ≈ 0` `3'-OH`-anchored banded Smith–Waterman of `INSSEQ` vs `±100 bp` flank; plus pinned `c ∈ {-2,-3}` `s=3,4` `APOBEC3A` loop check).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`eccdna_investigation`](eccdna_investigation.md) | **`09_weft_snapback` → `eccdna_investigation` (`S02`):** Replacing unanchored `2D` Radon with `1D` `3'-OH`-pinned Smith–Waterman (`PRIM-09`) extends exact `TINS` to imperfect `1–2 mm` `POLQ` snap-backs on HiFi/ONT reads ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)). | `[SYNTHESIS — UNTESTED]` |
| [`07_weft_radon`](weft-hillclimb__07_weft_radon.md) | Quantitative proof of the exact lower length boundary (`m <= 6 bp`) of `LOO-Radon` with `markov_buf = 3`. | `[VERIFIED]` |
| [`weft-audit`](weft-audit.md) | Together define the two-sided envelope of `L04`: too short (`2–6 bp`) hits `markov_buf` self-blinding; clean long stems (`>= 8 bp`) hit `RNAfold`/`DNAfold` saturation. | `[VERIFIED]` |
