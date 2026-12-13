# Kill Report — `cld319_bridge_rna_epistasis` (`v0.1` Falsification Gate)

- **Track ID:** `cld319_bridge_rna_epistasis` (`C1-Method`: `P-04` × `bridge_rna_is110_durrant2024`)
- **Decision:** **`DROPPED` (`v0.1` Falsification Gate — Fast Kill)**
- **Date (UTC):** `2026-12-13`
- **Vault Status:** `VAL_DEV` and `VAULT_FINAL` remain **100% sealed and untouched** (`splits/.vault_locked` verified).

---

## 1. Executive Summary (Why Killed)
Applying `P-04` (`Joint Alternating Cubic-Spline SIM + 1-df Outer Product + CR3 Cluster Jackknife`, `Theorem G7b`) to `DEV` (`N = 9,016` Target × TBL oligos across `1,531` disjoint sequence families; `N = 10,603` Donor × DBL oligos across `2,533` families; `N = 735` `Fig. 4B` Core mutants) demonstrates that **all apparent pairwise mismatch epistasis under `log10(CPM+1)` linear regression is a `lod_floor` / monotone-link curvature mirage**:
1. **Naive `log10(CPM+1)` OLS fires massive false epistasis:** `B1_OLS_LogPair` produces `36 / 36` Bonferroni-significant pairwise interactions (`p = 2.11e-89`, 1-df `p = 1.16e-134`) on Target `DEV` and `p = 2.44e-14` (1-df `p = 2.27e-4`) on Donor `DEV`, with `94.0%` of exact Donor `mm=2` quartets showing `|ΔΔY| > 0.2`. Yet on our `200`-replicate empirical `lod_floor` additive-SIM pure null, both naive pairwise OLS and 2-stage SIM explode to **`100%` (`200/200`) FWER**.
2. **`P-04` holds calibrated `<= 0.05` FWER and collapses every epistasis endpoint to zero:** Once the monotone cubic-spline CPM link (`B3_AdditiveSIM`) is stripped, `P-04` CR3 interaction estimates vanish across both screens and Core mutants:
   - **Target `DEV`:** `CR3 global_pair` $\hat{\beta} = -0.00004 \pm 0.00199$ (`p_cr3 = 0.9849`, `p_perm = 0.9801`), `CR3 LTG×RTG arm` `p_cr3 = 0.5970`, `G7bWedge` `p_cr3 = 0.0685`, **`0 / 36` BH-significant pairs** (min `p_bh = 0.9916`). Borderline `adj_dist` (`p_cr3 = 0.0560`) fails Donor replication (`p_cr3 = 0.7288`) and Target held-out CV (`CI` spans `0`).
   - **Donor `DEV`:** `CR3 global_pair` $\hat{\beta} = +0.00089 \pm 0.00499$ (`p_cr3 = 0.8609`), `CR3 arm` `p_cr3 = 0.8584`, `CR3 adj_dist` `p_cr3 = 0.7288`, `G7bWedge` `p_cr3 = 0.6958`, **`0 / 36` BH-significant pairs**. Exact Donor quartet `|ΔΔY| > 0.2` collapses from **`94.0%` -> `6.5%`** under `B3_AdditiveSIM`.
   - **Core Mutants (`Fig. 4B`, `DEV`):** `CR3 LTG_Core × RTG_Core` $\hat{\beta} = -0.00203 \pm 0.0883$ (`p_cr3 = 0.9835`).
3. **Zero held-out generalization gain over `B3_AdditiveSIM` (`α = 0`):** In 10-fold family-disjoint CV on Target `DEV`, `B3_AdditiveSIM` recovers **`R²_all = 0.5987`** (`R²_mm2 = +0.0199` vs `-4.9403` for `B1_OLS_LogAdd` and `-3.8842` for `B1_OLS_LogPair`, against `R²_rep = 0.7801` overall and `0.1715` at `mm=2`), while `P04_JointGlobal` (`ΔR² = +0.0002`, `95% CI: [-0.0009, +0.0013]`), `P04_JointArm` (`-0.0005`), `P04_JointAdjDist` (`+0.0007`, `95% CI: [-0.0011, +0.0025]`; `mm=2` `CI: [-0.0054, +0.0265]`), and `P04_SimPlusPair36` (`-0.0002`, `CI: [-0.0004, -0.00003]`) deliver zero statistically significant improvement. Donor `DEV` shows identical saturation (`B3_AdditiveSIM R²_all = 0.5465`, `P04_JointGlobal ΔR² = +0.0001`, `CI: [-0.0006, +0.0008]`; note Donor `DEV mm=2` has `kCl = 2` families).

---

## 2. Schema Correction & Salvage Sweep
- **Schema Correction Relative to Lead Brief:** `BridgeRNA2024` / `MOESM3_ESM.zip` screens test **Target × TBL** (`18,056` oligos) and **Donor × DBL** (`20,937` oligos) *separately*, not jointly in one oligo (`Zenodo 10452646` is auxiliary software `fulcrumgenomics/fgsv`).
- **2-Minute Salvage Sweep:**
  - `Fig. 4B` Core Mutants (`1,610` oligos, `46` core pairs): already tested on `DEV` (`N = 735`, `p = 0.9835`, `k_eff = 3.24` — underpowered/null).
  - `WT/Programmed Genomic Insertion Sites` (`173` WT / `168` programmed sites across 8 constructs = 4 guides × 2 RTG lengths in *E. coli*): too small-$N$ for combinatorial epistasis discovery; useful only as descriptive external validation.
  - **1D Additive Link Modeling Note:** While `cld319` (epistasis discovery) is killed cleanly, `B3_AdditiveSIM` (`R²_mm2 = +0.020` vs `-4.94` for linear `log10(CPM+1)` OLS) confirms that programmable bridge RNA mismatch tolerance is governed by an additive 1D free-energy index passed through a monotone sequencing/selection floor curve.
- **Registry Updates:** `docs/datasets/cards/bridge_rna_is110_durrant2024.md` upgraded to `L2_PROBED` (`RICH_RESIDUAL` after `v0.1` + Dec 2026 scoop check), `dataset_atlas.py rebuild` run, and `cld319` recorded as `S3_PROBED` / `PROBED_KILL` (`EMPIRICAL_NULL`) via `scripts/avsb_central.py record`. (`P-04` was already registered; no new primitive increment needed.)

---

## 3. Post-Kill Dataset Salvage & Spinoff Reflection (Verified `DEV` + Dec 2026 Scoop Check)

Asking *"Does what we learned imply anything else about how the dataset could meaningfully be analysed beyond what was already done?"* yields a sharp **YES — just not via pairwise mismatch epistasis.**

### A. Where Reproducible Signal Still Lives on `DEV`
Comparing biological replicate ceilings ($R^2_{\text{rep}}$ from [DATA_QC.md](file://wsl.localhost/Ubuntu-24.04/home/oliver/code/Multicollis-maximalis/workspaces/cld319_bridge_rna_epistasis/results/DATA_QC.md)) against our 10-fold family-disjoint mononucleotide `B3_AdditiveSIM` baseline ([v01_falsification.json](file://wsl.localhost/Ubuntu-24.04/home/oliver/code/Multicollis-maximalis/workspaces/cld319_bridge_rna_epistasis/results/v01_falsification.json)):
- **`mm = 0` Perfect Matches (`N = 3,260` Target `DEV` / `4,202` Donor `DEV`):** Target $R^2_{\text{rep}} = 0.7713$ vs. `B3_AdditiveSIM` CV $R^2 = 0.4220$ (Donor `0.4888`; `BridgeRNADesigner` `B0` heuristic `-0.2255` / `-0.0256`). Roughly **`~0.35` (`~45%` of total `mm=0` reproducible variance)** sits untouched by single-base position weights.
- **`mm = 1` Single Mismatches (`N = 4,598` Target `DEV` / `5,940` Donor `DEV`):** Target $R^2_{\text{rep}} = 0.4164$ vs. coarse-flag `B3_AdditiveSIM` CV $R^2 = 0.2092$ (Donor `0.2291`), leaving **`~0.21` (`~50%` of `mm=1` reproducible variance)** unexplained.

### B. December 2026 Literature & Code Scoop Check Summary
An exhaustive sweep across Europe PMC, Crossref, bioRxiv, arXiv, NCBI BioProject/SRA, and GitHub (`2024–2026-12-13`) confirmed `MOESM3` remains **unreplaced and unmodeled quantitatively**:
- **Angle 1 (`CLEAR_SPACE`):** `mm=0` bRNA intramolecular misfolding / loop occlusion (177-nt partition function) + RNA:DNA vs. DNA:DNA R-loop nearest-neighbor stacking + quantitative `HSG` (`p6/p7`) cross-talk with the fixed partner. (`BridgeRNADesigner` commit `3dd353c` on `2025-09-25` is still rule-based string substitution with negative `DEV` `R²`.)
- **Angle 2 (`CLEAR_SPACE`):** `mm=1` full 16-state non-canonical base-pairing tensor + flanking-stacking context (leveraging `Fig. 4D` `133` + `Fig. 5D` `117` complete `4×4` saturation blocks).
- **Angle 3 (`CLEAR_SPACE`):** Link-invariant `Target×TBL ↔ Donor×DBL` thermodynamic transfer (stripping screen-specific `lod_floor` nonlinearities — `π_zero = 0.015` vs. `0.260` — to test synaptic dimer symmetry vs. structural asymmetry).
- **Angle 4 (`PARTIALLY_SCOOPED` mechanism / `CLEAR_SPACE` predictor):** Xie et al. (bioRxiv `2026.08.31.748434`) already discovered that DBL-only **"half-match"** recombination explains `~47%` of non-target *E. coli* insertion reads in `PRJNA1013328`. However, (i) count-level / left-censored Tobit modeling of `MOESM3` and (ii) a **sequence-only quantitative off-target predictor** combining canonical TBL mismatch energies + DBL half-match scoring remain untouched, with **4 newly catalogued 2026 external validation cohorts**: `enis621_human_guo2026` (`PRJNA1307969`), `iscro4_human_perry2025` (`PRJNA1313122`), `iscro4_cutrun_pelea2026` (`PRJNA1264786`), and `is110_bacteria_patel2026` (`PRJNA1546393`).

### C. Recommended Spinoff Track, Split Hygiene & Cheapest `v0.05`/`v0.1` Probe
- **Recommendation:** Pivot cleanly into a **spinoff biophysical efficiency & mismatch-specificity track** (Angles 1 + 2 + 3 + predictive component of Angle 4, strictly crediting Xie et al. 2026 for the DBL half-match mechanism). Keep pairwise mismatch×mismatch epistasis permanently buried.
- **Split Hygiene:** `cld319` explored `DEV` (`9,016` Target / `10,603` Donor) while **`VAL_DEV` and `VAULT_FINAL` remain 100% sealed (`splits/.vault_locked`)**. Any spinoff track MUST explicitly disclose `DEV` reuse during exploratory modeling, keep model selection inside `DEV` family-disjoint CV, lock before unsealing `VAL_DEV` / `VAULT_FINAL` once, and validate externally on `PRJNA1013328` *in vivo* sites plus `enis621_human_guo2026` (`PRJNA1307969`).
- **Cheapest `v0.05`/`v0.1` Probe (`~30 min`):** Compute ViennaRNA / LinearPartition 177-nt bRNA loop-unpaired probabilities + SantaLucia RNA:DNA vs. DNA:DNA nearest-neighbor $\Delta\Delta G$ + quantitative `HSG` complementarity + full 16-state mismatch×position×flanking-stacking features on `Target DEV` and `Donor DEV`; fit inside the existing Go `B3_AdditiveSIM` monotone-link engine and require 10-fold family-disjoint CV gains of `ΔR²_mm0 >= +0.10` and `ΔR²_mm1 >= +0.08` over the `54`-feature mononucleotide baseline before hillclimbing.
