# Corpse Interaction Profile — `Multicollis-maximalis__cld17_splicedrug_ortho_demix` (`P-01` × `ELP1` MPSA)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld17_splicedrug_ortho_demix/TOMB.md`](../../remnants/Multicollis-maximalis__cld17_splicedrug_ortho_demix/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`463 KB` track dir / `HEAD 870ccd0`, `PROBED_KILL` at `v0.1`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`GSE221868_elp1_psi.csv.gz`, `DEV N = 16,133`, `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Basal 3'SS Floor Collapse (`L05`):** Because *ELP1* exon 20 has an ultra-weak upstream 3'SS, **`97.7%`** of `DEV` variants sit at `<= 1%` PSI across all 3 arms (`dmso`, `rg`, `nvs`), leaving only **`138` (`0.86%`)** common `[1%, 99%]` `rg & nvs` interior variants (`p = 210 > N = 138` rank-deficient).
  - **Zero Drug-Selectivity Learnability (`rg - nvs`):** Cross-library `R²_rep(rg - nvs) = 0.0287` (`all`) / **`0.0062`** (`union_active`, `N=218`) on `psi` and `0.0005` / **`0.0016`** on `log10` (`>99%` noise). `MonoRank2_MLP_HardOrtho` tied 1D `MonoRank1_MLP_SIM` on `5/6` cells, `switch_gap <= 0.0149 << 0.12`, `BlindDemix` recovered `DMSO` (`|r_A|=0.499–0.603`) with noise-floor ray 2 (`|r_B|<=0.0496`), and all 4 `dd` pipelines gave **`0`** BH05 hits.
  - **Method Audit Disclosures:** Uncovered a small-sample df FWER bug (`0.75`) in `RunSyntheticAsymNull200` on conditioned `ComSIM` masks and `IshigamiBiophys` Tobit $\sigma$ blowup (`R² = -5.02..-6.08`) under `97.7%` left-censoring.
- **Preserved Salvage Target:** Untouched endogenous HeLa RNA-seq `GSE221868_exon_skipping.filtered.psi.csv.gz` (`189,087` exons × `2,521` 5'SS motifs) avoiding *ELP1*'s single weak 3'SS (`NARROW_WEDGE` behind `R²_rep >= 0.25` QC).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | `cld17` tested `07_twinpeaks`'s **`P-01` `MonoRank2-HardOrtho` + Matched-Mask Tobit** engine on dual splicing drugs; `0` BH FPs on real `ELP1` asymmetry (`0/0/0/0`), while exposing that extreme `97.7%` 3-arm flooring starves common support to `N=138` (`L05`). | `[VERIFIED]` |
| [`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md) & [`weft-audit`](weft-audit.md) | `ELP1` is an exact splicing twin of [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md)/[`L05`](../laws/L05_power_and_effective_n_collapse.md) synthetic-construct failure (`dmso_lib1_rep1` `85.5%` NA); endogenous `GSE221868` exons avoid single-minigene dynamic-range saturation. | `[SYNTHESIS — UNTESTED]` |
