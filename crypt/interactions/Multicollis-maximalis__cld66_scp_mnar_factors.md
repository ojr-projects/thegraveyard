# Corpse Interaction Profile — `Multicollis-maximalis__cld66_scp_mnar_factors` (`P-65` × `nPOP` SCP)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld66_scp_mnar_factors/TOMB.md`](../../remnants/Multicollis-maximalis__cld66_scp_mnar_factors/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`244 KB` track dir / `HEAD 870ccd0`, `PROBED_KILL` at `v0.1.2`; `[DEP: docs/triage/PRIMITIVES_REGISTRY.md P-65 code_ref]`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`nPOP MSV000089159`, `1,970 × 363` `pSCoPE` WM989, `408` matched `plexDIA`, `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Connected Graph, Yet IPW Variance Wall (`L05` Theorem 3):** `2,101 / 2,101` melanoma proteins form `1` connected graph (`q_ij >= 15`) with `W_it` propensity `AUROC = 0.9273`, yet `66.01%` missingness shrinks **Hajek $N_{\text{eff}}$ to `p05 = 16.7 / p50 = 44.4`** (`p_min=0.05`). Under combined flyability-truncation + covariate MNAR, IPW variance outweighed debiasing: `P65-SVD-Prop` lost to `Mean-SVD` (`dCDC_rho = -0.1012` `vol_norm`, `dExtMel = -0.0883` `col_med_vol`) and `SoftImpute` (`dExtMel = -0.0624` `vol_norm`, `0.9293` vs `0.8657`).
  - **Normalization & Saturation Discovery (`L04`):** `vol_norm` (`3*log2(diameter)`) preserves Leduc et al.'s real glycogen-dilution offset (`Cluster A - B = +0.7425 log2`) while `col_med_vol` erases it and boosts `RawCovR` (`~0.16 → 0.252`); `C2_AUC = 1.000` saturates across all 9 methods.
- **Salvaged Primitive:** **`PRIM-18` (`P-65` pure-Go `xiong_pelger.go` + CSR-WALS `omicsGMF`)** — clean `REUSABLE_KERNEL` bounded to moderate-missingness (`20–45%`, `Hajek N_eff >= 100`) panels.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-scalefree`](weft-scalefree.md) (`U-S33`) | Parallel proof of **Xiong–Pelger Theorem 3** across domains: `Omicron REGN10987` (`72.3%` missing) and `nPOP` (`66.01%` missing) show that once dropout exceeds `~65%`, naive or IPW debiasing breaks (`Hajek N_eff ~ 17–44`). | `[VERIFIED]` |
| [`chromatin-repair`](chromatin-repair.md) & [`weft-epidemiology`](weft-epidemiology.md) | `cld66`'s `Hajek N_eff = 16.7–44.4` is the weighted-propensity twin of `chromatin-repair`'s donor-pair `N_eff = 7.12` and `weft-epidemiology`'s `eff_clades = 0.483` (`L05`). | `[VERIFIED]` |
| [`01_nhanes_extremal`](Multicollis-maximalis__01_nhanes_extremal.md) (`hr_solver.py`) | In [`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md) or moderate-missingness ICU biomarker panels (`20–45%`), `PRIM-18` CSR-WALS / `XP-AP` pairwise covariances avoid KNN phantom correlations before Hüsler–Reiss tail-graph estimation. | `[SYNTHESIS — UNTESTED]` |
