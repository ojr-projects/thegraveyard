# Kill Report — `cld823s1_tahoe_survival_deconfound` (`Stage 1 Fast-Kill`)

- **Track ID:** `cld823s1_tahoe_survival_deconfound`
- **Track Name:** Cell-Village Survival Calibration (`Tahoe-100M × PRISM/DepMap/GDSC`, Stage 1) → Survivorship-Bias Deconfounding for Virtual Cell Perturbation Models (Stage 2)
- **Verdict:** **`DROPPED` (Stage 1 Hard-Gate Fast-Kill on `DEV`; `VAL_DEV` & `VAULT_FINAL` `100%` SEALED; ZERO Stage-2 expression shards downloaded)**
- **Date / Manifest SHA256:** `2026-12-15` | `tahoe_manifest.tsv` SHA256 `24babfd2a9133ce748fa2224aa3f70f83090c881f16ed4505a2b54965c00f35a` (`DEV=679`, `VAL_DEV=344`, `VAULT_FINAL=321`)
- **Stage 1 Eval Runtime (`go_stage1`):** `23.91s` (`2026-12-15T18:05:25Z` → `2026-12-15T18:05:49Z`), `5/5` unit/oracle-fail tests passing.

---

## 1. Executive Decision

Stage 1 is cleanly **falsified on `DEV`** across both pre-registered pass criteria, triggering an immediate **Fast-Kill** before streaming any multi-GB `Tahoe-100M` expression shards:

1. **Criterion (A) FAILS (External Viability Calibration):** After controlling for `36k–97k` plate-depth shifts (`14` plates), compositional closure (`M2_ResistantAnchor`), total-well-count drop (`M2b_DepthHybrid`), and 2D cross-validated `GR50`/doubling-time duration scaling (`M3_GR50_CV`), `Tahoe-100M` 24h cell-line counts recover coarse **drug-level cytotoxic potency** (`PRISM 24Q2` mean LFC `r = 0.555` across `145` raw / `141` parent drugs; `global_r = 0.221–0.318`), **but fail cell-line-specific interaction calibration**:
   - `PRISM 24Q2` (`2.5 uM`, `Nd=135` active parent drugs): `M2` double-centered interaction `r_int = 0.019 [-0.026, +0.069]` and median within-drug Spearman `rho_d = 0.016 [-0.034, +0.050]`.
   - `Strict 6-Plate DEV-DMSO` (`Nd=132` active, exact `DEV` `DMSO_TF` controls only): `r_int = -0.006 [-0.030, +0.020]`, `rho_d = 0.005`, `medWithinLineRho = 0.096`.
   - `PRISM 19Q4 AUC` (`8`-dose curve, `Nd=60` active): `r_int = 0.068 [+0.007, +0.128]`, `rho_d = 0.111 [-0.002, +0.197]`, `medWithinLineRho = 0.252`.
   - `GDSC2 AUC` (`72h` monoculture, `Nd=12` active): `r_int = 0.245 [+0.136, +0.352]` (`< 0.25`), `rho_d = 0.231 [+0.018, +0.328]` (`< 0.30`), `medWithinLineRho = 0.294` (`0.350` `M2b`, `< 0.40`). `GDSC1 AUC` (`Nd=14`): `r_int = 0.151 [+0.028, +0.256]`.
   - `M3_GR50_CV` (`2D drugFold × cellFold` CV with `Cellosaurus` DT + `CRISPRInferredModelGrowthRate` + `mean_pcnt_mito`) fails to improve interaction calibration (`PRISM24 r_int = 0.021`, `PRISM19_AUC = 0.057`, `GDSC2 = 0.151`, `GDSC1 = 0.125`).
   - Driver-mutation positive controls (`5 uM`) collapse on `EGFR | Gefitinib` (`M2 AUROC = 0.543`, `delta = -0.005` vs `PRISM 24Q2 AUROC = 0.931`, `delta = -1.431`) and `BRAF | Encorafenib` (`M2 = 0.447` vs `PRISM = 0.741`), and show `~15×` compressed survival deltas on `BRAF | Vemurafenib/Dabrafenib` (`-0.07` vs `-1.02/-1.14` LFC in `PRISM`).
2. **Criterion (B) FAILS (Village-vs-Monoculture Divergence):** Using 2D-CV orthogonal residuals over `GDSC + g_c + is_gdsc1` (`zero` shared-`GDSC` subtraction artifact, verified by `TestPillar4OrthogonalResidualNull r = -0.0339`), `Tahoe`'s GDSC-orthogonal residual shows weak cross-dose consistency (`0.5` vs `5 uM`: `r_int = 0.209 [0.068, 0.369]`), **zero alignment with `PRISM`'s GDSC-orthogonal residual** (`r_int = 0.042 [-0.047, +0.131]`, `global_r = 0.056 [-0.108, +0.210]`), and **zero/negative bystander killing effect** (`r_int = -0.068 [-0.116, +0.014]`).

---

## 2. Stage 1 `DEV` Benchmark Results (`results/stage1_summary.json`)

*(All CIs are `B=1000` parent-compound cluster-bootstrap 95% intervals per `huang2026_tahoe_well_effect`, `seed=20261215`; `183` parent compounds across `679` `DEV` wells; `49/50` lines mapped to `ACH-*`.)*

### A. Pillar 1 — External Viability Calibration (`Active / Cytotoxic DEV Drugs`)

| External Target | Estimator (`Dose`) | `N_drugs` | `global_r` `[95% CI]` | `interaction_r` `[95% CI]` | `med_within_drug_rho` `[95% CI]` | `med_within_line_rho` | `BH FDR < 0.05` |
|---|---|---|---|---|---|---|---|
| `PRISM 24Q2 LFC` (`2.5 uM`) | `M0_RawLogFC` (`mean3`) | `135` | `0.167` `[0.073, 0.271]` | `-0.006` `[-0.045, 0.033]` | `0.005` `[-0.051, 0.045]` | `0.169` | `0.0%` |
| `PRISM 24Q2 LFC` (`2.5 uM`) | `M1_CrumblrCLR` (`mean3`) | `135` | `0.009` `[-0.016, 0.036]` | `0.020` `[-0.026, 0.069]` | `0.012` `[-0.036, 0.047]` | `-0.005` | `0.0%` |
| `PRISM 24Q2 LFC` (`2.5 uM`) | `M2_ResistantAnchor` (`mean3`) | `135` | `0.221` `[0.143, 0.296]` | `0.019` `[-0.026, 0.069]` | `0.016` `[-0.034, 0.050]` | `0.168` | `0.0%` |
| `PRISM 24Q2 LFC` (`2.5 uM`) | `M2b_DepthHybrid` (`5 uM`) | `135` | **`0.318`** `[0.197, 0.432]` | `0.005` `[-0.042, 0.057]` | `0.006` `[-0.031, 0.029]` | `0.205` | `0.7%` |
| `PRISM 24Q2 LFC` (`2.5 uM`) | `M3_GR50_CV` (`mean3`) | `135` | `0.163` `[0.098, 0.233]` | `0.021` `[-0.018, 0.058]` | `0.013` `[-0.032, 0.052]` | `0.164` | `0.0%` |
| `PRISM 19Q4 AUC` (`8`-dose) | `M2_ResistantAnchor` (`mean3`) | `60` | `0.216` `[0.127, 0.288]` | `0.068` `[0.007, 0.128]` | `0.111` `[-0.002, 0.197]` | `0.252` | `3.3%` |
| `PRISM 19Q4 2.5 uM` | `M2_ResistantAnchor` (`5 uM`) | `59` | `0.286` `[0.179, 0.388]` | `0.077` `[-0.005, 0.163]` | `0.069` `[-0.027, 0.165]` | **`0.347`** | `0.0%` |
| `GDSC1 AUC` (`72h` mono) | `M2_ResistantAnchor` (`mean3`) | `14` | `0.314` `[0.167, 0.425]` | `0.151` `[0.028, 0.256]` | `0.176` `[0.068, 0.239]` | `0.247` | `0.0%` |
| `GDSC2 AUC` (`72h` mono) | `M2_ResistantAnchor` (`mean3`) | `12` | `0.279` `[0.172, 0.382]` | `0.245` `[0.136, 0.352]` | `0.231` `[0.018, 0.328]` | `0.294` | `16.7%` |
| `GDSC2 AUC` (`72h` mono) | `M2b_DepthHybrid` (`mean3`) | `12` | `0.308` `[0.221, 0.402]` | `0.245` `[0.136, 0.352]` | `0.231` `[0.018, 0.328]` | **`0.350`** | `16.7%` |
| `Strict 6-Plate DEV-DMSO` | `M2_ResistantAnchor` (`mean3`) | `132` | `0.094` `[0.008, 0.190]` | `-0.006` `[-0.030, 0.020]` | `0.005` | `0.096` | `0.0%` |
| `No-Plate13` (`PRISM24`) | `M2_ResistantAnchor` (`mean3`) | `132` | `0.221` `[0.143, 0.297]` | `0.020` `[-0.022, 0.067]` | `0.019` | `0.188` | `0.0%` |

### B. Pillar 2 — Canonical Driver-Mutation Controls (`5 uM` `DEV`)

| Driver | Drug | `N_mut / N_wt` | `M0 AUROC` | `M1 AUROC` | `M2 AUROC` (`mut - wt`) | `PRISM 24Q2 AUROC` (`mut - wt`) |
|---|---|---|---|---|---|---|
| `FGFR2` | `Pemigatinib` | `2 / 48` | `0.594` | `0.698` | `0.719` (`-0.413`) | `0.938` (`-1.517`) |
| `FGFR2` | `Infigratinib` | `2 / 48` | `0.615` | `0.667` | `0.667` (`-0.474`) | `—` |
| `ERBB2` | `Tucatinib` | `3 / 47` | `0.305` | `0.674` | `0.674` (`-0.122`) | `0.461` (`+0.398`) |
| `ERBB2` | `Neratinib` | `3 / 47` | `0.270` | `0.617` | `0.610` (`-0.032`) | `0.848` (`-0.877`) |
| `BRAF` | `Dabrafenib` | `9 / 41` | `0.702` | `0.610` | `0.607` (`-0.071`) | `0.722` (`-1.019`) |
| `BRAF` | `Vemurafenib` | `9 / 41` | `0.629` | `0.558` | `0.564` (`-0.071`) | `0.664` (`-1.145`) |
| `BRAF` | `Encorafenib` | `9 / 41` | `0.561` | `0.442` | `0.447` (`+0.002`) | `0.741` (`-0.298`) |
| `EGFR` | `Gefitinib` | `4 / 46` | `0.582` | `0.543` | `0.543` (`-0.005`) | **`0.931`** (`-1.431`) |
| `KRAS` | `Adagrasib` / `Trametinib` | `24 / 26` | `0.370` / `0.429` | `0.564` / `0.543` | `0.561` / `0.538` | `—` / `0.592` (`-0.338`) |

### C. Pillar 3 & 4 — Depth Bias, Replicate Ceiling, & Village-vs-Monoculture Tests

- **Plate-Depth Confounding Removal:** Across `PRISM24`-inactive wells (`n=20`) and `DMSO_TF` controls (`n=12`), `M0_RawLogFC` correlates **`r = 0.998`** with `log2(WellTotal)`, whereas `M1` reduces this to `0.008` / `-0.285` and `M2` reduces it to `0.219` / `-0.338`.
- **Dose-Ladder Monotonicity (`0.05 -> 0.5 -> 5 uM` `p10` drop):** `40/135` (`29.6%`) `PRISM24`-active drugs vs `1/6` inactive drugs.
- **Replicate Noise Ceiling (`plate6` vs `plate14`, `50` exact `DEV` `5 uM` replicate wells):** `global_pearson_r = 0.567`, **`median_drug_r = 0.293`** — showing high well-to-well count variance even between exact well-by-well plate replicates.
- **Pillar 4 (`Village vs Monoculture`, orthogonal residuals over `GDSC + g_c + is_gdsc1`):**
  - Cross-dose consistency (`0.5` vs `5 uM`, `Nd=25`): `global_r = 0.203 [0.088, 0.338]`, `interaction_r = 0.209 [0.068, 0.369]`.
  - Pooled alignment (`Tahoe perp GDSC` vs `PRISM perp GDSC`, `Nd=24`): `global_r = 0.056 [-0.108, 0.210]`, `interaction_r = 0.042 [-0.047, 0.131]` (**null**).
  - Bystander killing interaction (`Nd=25`): `global_r = -0.110 [-0.161, -0.060]`, `interaction_r = -0.068 [-0.116, +0.014]` (**null/negative**).

---

## 3. Root-Cause Anatomy of Falsification

1. **24-Hour Assay Window Captures Pre-Death Biology for Most Targeted Drugs:** Cancer cell lines have median doubling times `~24–48h` (`< 1` cell division in `24h`). Targeted kinase/pathway inhibitors (`Gefitinib`, `Vemurafenib`, `Dabrafenib`, `Encorafenib`, `Trametinib`) cause `G1` arrest and transcriptional shutdown within `24h`, whereas substantial cell death / DNA-barcode attrition requires `48–120h` (`GDSC` `72h`, `PRISM` `120h`). Thus `PRISM` shows `-1.0` to `-1.5` LFC selectivity (`AUROC = 0.72–0.94`) where `Tahoe` `24h` cell counts move only `-0.01` to `-0.07` `log2` units (`AUROC = 0.45–0.61`).
2. **Severe Single-Well / Plate-to-Plate Count Variance Caps Cell-Line SNR:** Even across exact well-by-well `5 uM` plate replicates (`plate6` vs `plate14`), median within-drug cell-line correlation is only `r = 0.293`, consistent with `huang2026_tahoe_well_effect` (`~35%` well-level variance) and `tran2026_crispri_survivorship` (*"In a 24-hour drug atlas, cell numbers did not track independent viability measurements"*).
3. **Coarse Potency Signal Exists Only at Drug-Level Extremes (`r = 0.555`), Insufficient for Stage-2 Per-Line Survival Deconfounding:** While acute cytotoxics (`Homoharringtonine`, `Bortezomib`, `Doxorubicin`, `Epirubicin`, `Pemigatinib`) produce real `p10` depletion at `5 uM`, Stage 2 requires calibrated per-line, per-well survival fractions $S_{d,c}$ across the panel—which `Tahoe-100M` `24h` counts cannot supply reliably (`r_int = 0.019–0.068` against `PRISM`, `-0.006` on `Strict 6-Plate DEV-DMSO`).

---

## Post-Kill Dataset Salvage & Spinoff Reflection

- **Dataset Exposure Accounting (`DEV` Reuse Flag):** `679` SMILES-disjoint `DEV` wells of `Tahoe-100M` (`183` parent compounds × `50` lines) were used in `cld823` & `cld823s1`; **`344` `VAL_DEV` and `321` `VAULT_FINAL` wells remain `100%` untouched and sealed**, and **zero** single-cell expression shards were downloaded.
- **`NO_VIABLE_SPINOFF` on `Tahoe-100M` 24h Cell-Count Survival Calibration / Count-Anchored Deconfounding:** Two independent `DEV` probes (`cld823` compositional fine-mapping + `cld823s1` survival calibration vs `PRISM 24Q2`, `PRISM 19Q4`, and `GDSC1/2`) establish that `Tahoe-100M`'s `24h` per-well cell counts are dominated by replicate count noise (`plate6` vs `plate14` median within-drug `r = 0.293`) and sub-division assay duration (`r_int = 0.019` on `PRISM 24Q2`, `-0.006` on `Strict 6-Plate DEV-DMSO`). Neither survival calibration nor village-vs-monoculture count divergence (`Tahoe−GDSC` vs `PRISM−GDSC` `r_int = 0.042`) supports a viable count-based spinoff on `Tahoe-100M`. *(Note: Any future survivorship-bias deconfounding work should target **multi-day `72h+` perturbation screens** such as `Sci-Plex` `72h` or `Day 6–8` CRISPRi screens where selective cell death actually occurs, or use intrinsic single-cell transcriptomic state scores rather than `24h` cell recovery counts.)*
