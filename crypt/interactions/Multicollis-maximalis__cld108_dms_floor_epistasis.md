# Corpse Interaction Profile — `Multicollis-maximalis__cld108_dms_floor_epistasis` (`P-02` × `MaveDB`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld108_dms_floor_epistasis/TOMB.md`](../../remnants/Multicollis-maximalis__cld108_dms_floor_epistasis/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`813 KB` track dir / `HEAD 870ccd0`, `PROBED_KILL` at `v0.1`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L07`](../MEDITATIONS.md).
- **Exact Findings (`MaveDB DEV`, `VAL_DEV` & `VAULT_FINAL` 100% sealed):**
  - **Task A (`5` Multi-Mutant Screens, `N = 4,758–8,000`, `pi_floor = 0.084–0.537`):** Severe floor censoring makes `Raw-OLS`, `Rank-INT`, and `Box-Cox` explode to **`FWER = 1.000`** on `4/5` screens (`YAP65_WW`, `RBD_Bind`, `avGFP`, `GB1_IgG`). Yet standard 2018 **`Unwt-ForwardSIM`** (Otwinowski et al. *PNAS* 2018) *already* holds `FWER = 0.010–0.025` and captures **`97.7%–99.99%`** of fixed-$\eta$ CV RMSE gain (`WLS`/`Tobit-SIM` cut RMSE by only `0.01%–2.33% < 5.0%` bar, while `Contact@50` slips `0.36 → 0.26` `YAP65`, `0.18 → 0.14` `GB1`).
  - **Task B (`ClinVar`, `10` clusters `<= 30%`-disjoint, `N = 3,706` Common / `3,510` Floored):** `Box-Cox` (`AUROC 0.7402`, `AUPRC 0.7910`, floored `Dev 1.3411 [Δ -0.1223..-0.0102]`) and `Raw-Depositor` (`0.7350`) outperform all three **`P-02`** models (`P02-BoxCox-EB 0.7156`, `P02-Logistic-SIM 0.6636`, `P02-Tobit-EB 0.6192`) because gene-specific `syn-stop` spans break cross-gene pooled calibration; `BRCA1_E3` deconvolution gave `ΔAUROC = +0.0067, ΔAUPRC = -0.0153`.
  - **Consortium Saturation:** `mave_multiax_oddspath` spinoff passed due to 2025–2026 saturation (`Lilace`, `ExCALIBR`, `MaveMD`, `IGVF CVFG Pillar`, `ClinMAVE`, `Calhoun et al.`).
- **Registry Impact (`PRIM-17`):** Marks **`P-02` at `0 / 3`** across `Bloom 2015`, `Costanzo 2016/2021`, and `MaveDB`.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`10_scalefree_sga`](Multicollis-maximalis__10_scalefree_sga.md) & [`09_scalefree_me`](Multicollis-maximalis__09_scalefree_me.md) | Completes the **`P-02` (`PRIM-17`) Trilogy**: inverse transforms fail `MaveDB` nulls (`FWER = 1.000` `[CONFIRMED]` `L01`), **yet 2018 `Unwt-ForwardSIM` already saturates real double-mutant DMS precision (`L04`)**. | `[VERIFIED]` |
| [`MonoPep`](MonoPep.md) & [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | **`5`-field MaveDB union-find fix** (`externalIdentifiers` + `targetGenes.name`) + `output_count == 0 -> NA` (`6.9–19.3%` in `F9`/`LMNA`/`BRCA1`) harden [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)'s benchmark hygiene. | `[SYNTHESIS — UNTESTED]` |
| [`weft-scalefree`](weft-scalefree.md) | Bidirectional `GoF`+`LoF` targets (`GCK`, `KCNQ1`, `LMNA`) broke `SynStop-Linear` (`0.4990` floored AUROC), mirroring non-monotone Rank-2 limits (`U-S34`, `L04`). | `[VERIFIED]` |
