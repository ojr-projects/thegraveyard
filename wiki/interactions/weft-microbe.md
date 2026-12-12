# Corpse Interaction Profile — `weft-microbe`

- **Source Tomb:** [`tombs/weft-microbe/TOMB.md`](../../tombs/weft-microbe/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`5.73 MB` local / `HEAD 90d447e`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md).
- **Exact Findings:**
  - `3B` (`ΔTE_NusA`): ACF collapsed `N_dev = 201`.
  - `3A` (*E. coli* `Rend-seq`): jittered terminators beat rigid fixed-offset `T_comp` (`p_adj = 0.0859` vs `3-mer+GC AUC = 0.7173`); `3C` (*B. subtilis* `RNAfold` residual): `dR2 = -0.01508`.
  - `1A` (`Psph` 6mA): detected `2/3` internal `N6` Type-I spacer positions (`+7, +8`), `0` outer flank (`+12` `p = 1.24e-7` persisted in `ΔhsdMSR` knockout `p = 8.98e-6`, SMRT `r = -0.07`). Caught `NC_000913.2` vs `.3` ref shift.
  - `1B` (`audit-caller`): raw-scale `dR2 = +0.44297` collapsed to **log-additive G-content drift** (`R² = 0.457`; 3-param cubic G-count alone `0.373`; mean `0.014` at 3 G → `0.46` at 15 G in `±15 nt`).
- **Salvaged Primitives:** Cubic G-count log-link baseline (`1B`), `ΔhsdMSR` KO specificity gate (`1A`), fixed-vs-jittered `3A` failure evidence.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-qec`](weft-qec.md) + [`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md) | **`weft-microbe` `1B` is the key biochemical piece of [`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md):** `1B`'s cubic G-drift log-link strips Nanopore polymerase kinetics *before* `weft-qec`'s `{0,1,leaked}` `2×3³` IPF scores co-modification tuples, protected by `10_weft_dupguard`'s PCR valley check. | `[SYNTHESIS — UNTESTED]` |
| [`07_weft_radon`](weft-hillclimb__07_weft_radon.md) | `07_weft_radon` was spawned directly to rescue `weft-microbe` `3A/3C` jitter, succeeded on canonical stems (`z=+18.95`), yet still fell `ΔR² = -0.0113` short of `RNAfold` on `ΔnusA` (`L04`). | `[VERIFIED]` |
| [`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md) | Directly killed `05_weft_ribo` downstream `+12..+36` scanning (`L04` jitter) and separated rigid `08_weft_spacer` (`1A` internal `+7,+8`) from soft hairpins. | `[VERIFIED]` |
| [`chromatin-repair`](chromatin-repair.md) | Shared `±1–3 bp` coordinate jitter pathology (`Rend-seq` vs `SNOWMAN`). | `[VERIFIED]` |
