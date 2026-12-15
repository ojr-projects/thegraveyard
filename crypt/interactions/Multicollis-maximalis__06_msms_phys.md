# Corpse Interaction Profile — `Multicollis-maximalis__06_msms_phys` (`PORT_MSMS_PHYS`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__06_msms_phys/TOMB.md`](../../remnants/Multicollis-maximalis__06_msms_phys/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`2.81 MB` track dir / `HEAD c0efe4c`, `FAST_KILL_SUBTRACK` post-`v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md), [`L08`](../MEDITATIONS.md).
- **Exact Findings (`ProteomeTools DEV` `194,092` peps / `3.14M` spectra; `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Low-Rank `d=5` Bilinear Crushed by Sparse `20×20` (`L06`):** Strictly distal couplings (`|i-j| >= 3`) added real signal (`+0.0393..+0.0590` `CLR` $R^2$, `+0.0218..+0.0379` `log(y1+/b1+)`), yet smooth `d=5` biophysical compression lost **`2.3×–6.3×`** to sparse `20×20` on every arm and target (gas-phase lock-and-key `Pro`/`Asp/Glu`/`His`/`Arg/Lys` chemistry).
  - **1D Dominance on `HCD vs CID` + Practical Saturation (`L04`/`L08`):** After stripping ITMS's `0.35 * precursor_mz` cutoff, `97.3%` (`0.49123 / 0.50488`) of paired `HCD - CID` $\Delta\log(y/b)$ was already 1D/local (`Distal 20x20` `+0.00969`); `ETD` is absent from Figshare, linear `SA` (`0.584–0.631`) trails `Prosit 2020` (`0.90–0.92`), and nonlinear Boltzmann proton competition carries `MassAnalyzer`/`SHAP-Prosit` `L08` rediscovery risk (`NO_VIABLE_SPINOFF`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md) (`20`-AA trap) | Independently proves [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md): just as `06_weft_protdd`'s `{0,1}^L` binary compression lost opposite-sign AA charge flips, `06_msms_phys`'s smooth `d=5` continuous basis lost `2.3×–6.3×` to discrete `20×20` chemistry. | `[VERIFIED]` |
| [`cld17_splicedrug`](Multicollis-maximalis__cld17_splicedrug_ortho_demix.md) & [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | `06_msms_phys` encountered the proteomics twin of [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md) closure/censoring (`64.2%` `HCD` vs `35.3%` `CID` zero-floor + `max=1` base-peak closure), cleanly neutralized on `DEV` via `CLR` + same-bond `log(y/b)`. | `[VERIFIED]` |
