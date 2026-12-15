# `TOMB.md` — `Multicollis-maximalis__cld823s1_tahoe_survival_deconfound`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Stage-1 Hard-Gate Fast-Kill Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld823s1_tahoe_survival_deconfound`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld823s1_tahoe_survival_deconfound`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld823s1_tahoe_survival_deconfound` (spinoff of `cld823_comp_susie_panel`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c`
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at Stage 1 Hard-Gate on `DEV`)
- **Original Footprint:** `491,868` bytes (`~480.3 KB`; `4` Go files `~74 KB`, `2` Python scripts `~36 KB`, manifests `~230 KB`, results/docs `~141 KB`)
- **Vault Status:** `VAL_DEV (344 wells) & VAULT_FINAL (321 wells) = 100% SEALED UNTOUCHED; ZERO Stage-2 expression shards downloaded`
- **Salvage Classification:** `NO_VIABLE_SPINOFF` on `Tahoe-100M` `24h` cell-count survival calibration
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Two-Stage Premise:**
  - *Stage 1:* Calibrate `Tahoe-100M` `24h` pooled cell-village cell-line counts ($N_{w,c}$ across $K = 50$ cancer lines) against external viability gold standards (`PRISM 24Q2`, `PRISM 19Q4`, `GDSC1`, `GDSC2`) after removing `36k–97k` plate-depth shifts, compositional closure, and doubling-time scaling (`M0_RawLogFC`, `M1_CrumblrCLR`, `M2_ResistantAnchor`, `M2b_DepthHybrid`, `M3_GR50_CV`).
  - *Stage 2 (Gated — Never Entered):* Use calibrated survival shares $S_{d,c}$ to deconfound survivorship bias in virtual-cell transcriptional perturbation models (`0` expression shards ever downloaded).
- **Pre-Registered Stage-1 Hard Gates:**
  - **Criterion A (External Viability Interaction Calibration):** Positive double-centered `(drug × cell-line)` interaction $r_{\text{int}}$ and within-drug Spearman $\rho_d$ against `PRISM` and `GDSC1/2`, plus selective recovery of canonical driver-mutation controls (`EGFR|Gefitinib`, `BRAF|Vemurafenib/Dabrafenib/Encorafenib`, `FGFR2|Pemigatinib`).
  - **Criterion B (Village-vs-Monoculture Divergence):** 2D-CV orthogonalized `Tahoe` residuals (`over GDSC + g_c + is_gdsc1`) must replicate cross-dose and align with pooled `PRISM` village residuals (or reveal structured bystander killing).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **`Tahoe-100M` (`DEV = 679` wells × `50` cell lines = `183` parent compounds across `14` plates, `49/50` mapped to `ACH-*`; `hTERT-HPNE` unmapped):**
  - Reused extracted count matrix `< 2 MB` from `cld823` without streaming `2.29 GB` parquet or any scRNA shards.
  - Growth covariates: `CRISPRInferredModelGrowthRate.csv` (`38/50` lines), `Cellosaurus` doubling times (`42/50` lines), `mean_pcnt_mito`.
  - Plate quirks (`huang2026_tahoe_well_effect`): `12` `DEV` `DMSO_TF` controls sit on `6` plates; `plate6` vs `plate14` are exact `5 uM` repeats (`50` lines); `plate13` flagged anomalous (sensitivity checks run with/without `plate13` and restricted to `6` `DEV-DMSO` plates).
- **External Drug-Sensitivity Join Coverage (`DEV`):**
  - `PRISM 24Q2` (`2.5 uM` LFC, `120h`): `145` drugs / `44` lines (`5,526` pairs; `MDE_80% = 0.231`).
  - `PRISM 19Q4` (`8`-dose AUC, `120h`): `69` drugs / `35` lines (`2,292` pairs; `MDE_80% = 0.332`).
  - `GDSC1` (`72h` monoculture): `21` drugs / `45` lines (`811` pairs); `GDSC2` (`72h`): `16` drugs / `45` lines (`702` pairs).
- **Inherited Vault Seal (`splits/SPLIT_PROTOCOL.md`):** Salt `REPO_SALT = "cld823s1_tahoe_survival_v1"`, inheriting exact splits verbatim from [`cld823_comp_susie_panel/splits/tahoe_manifest.tsv`](../Multicollis-maximalis__cld823_comp_susie_panel/TOMB.md) (`SHA256 24babfd2a9133ce748fa2224aa3f70f83090c881f16ed4505a2b54965c00f35a`: `DEV=679`, `VAL_DEV=344` sealed, `VAULT_FINAL=321` sealed; `0` shared `canonical_smiles`), plus `cell_line_folds.tsv` (`% 5`) for 2D CV.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python Setup:** `scripts/lock_splits.py` (inheriting `cld823` lock without migration), `scripts/prepare_stage1_dev.py` (`DEV`-filtered joins to `PRISM`/`GDSC`/`Cellosaurus`).
- **Pure-Go Stage 1 Evaluator (`go_stage1/`, `23.91 s`, `5/5` tests PASS):**
  - `survival/estimators.go`: `M0_RawLogFC`, `M1_CrumblrCLR`, `M2_ResistantAnchor`, `M2b_DepthHybrid`, `M3_GR50_CV`.
  - `survival/calibration.go`: double-centered `(drug × cell)` interaction $r_{\text{int}}$, within-drug $\rho_d$, within-line $\rho_c$, `1,000×` parent-compound cluster bootstrap (`seed=20261215`), and `2D` (`drugFold × cellFold`) orthogonal GDSC residuals.
  - `survival/survival_test.go`: includes `TestPillar4OrthogonalResidualNull` (`r = -0.0339`, proving zero shared-GDSC subtraction artifact).
  - `cmd/stage1_eval/main.go`: emits `results/stage1_summary.json`, `stage1_drug_level.tsv`, `stage1_line_level.tsv`.

**Non-Obvious Experimental & Biological Trap:**
- **`24h` Pooled Cell Counts Are Pre-Death Arrest, Not Survival Selection (`L03`/`L05`):** Cancer lines divide in `~24–48h` (`< 1` cell cycle in `24h`). Kinase inhibitors (`Gefitinib`, `Vemurafenib`, `Dabrafenib`, `Encorafenib`, `Trametinib`) cause `G1` arrest in `24h` (only `-0.01` to `-0.07` `log2` shift) while barcode depletion requires `48–120h` (`GDSC 72h`, `PRISM 120h`: `-1.0` to `-1.5` LFC). Compounding this, exact well-by-well `plate6 vs plate14` replicates (`50` wells @ `5 uM`) only correlate at **`median_drug_r = 0.293`** (`~35%` well-level noise variance, matching `huang2026_tahoe_well_effect` and `tran2026_crispri_survivorship`).

---

## 5. Verified Quantitative Results & Audit Ledger

### Pillar 1 & 2 Summary (`results/stage1_summary.json`, `DEV` only)
- **Plate Depth Confounder Removed:** In `PRISM24`-inactive/`DMSO_TF` wells, `M0_RawLogFC` correlated **`r = 0.998`** with `log2(WellTotal)` -> cut to `0.008 / -0.285` (`M1`) and `0.219 / -0.338` (`M2`).
- **Coarse Drug Potency vs Failed Interaction Calibration (`M2_ResistantAnchor` `mean3`):**
  - `PRISM 24Q2 LFC` (`N_drugs=135` active, `2.5 uM`): Drug-mean LFC `r = 0.555` (`global_r = 0.221 [0.143, 0.296]`; `M2b 5uM = 0.318`), **yet `interaction_r = 0.019 [-0.026, +0.069]`**, `med_within_drug_rho = 0.016 [-0.034, +0.050]`, `BH < 0.05 = 0.0%`.
  - `Strict 6-Plate DEV-DMSO` (`Nd=132`): `r_int = -0.006 [-0.030, +0.020]`, `rho_d = 0.005`, `medWithinLineRho = 0.096`.
  - `PRISM 19Q4 AUC` (`Nd=60`): `r_int = 0.068 [+0.007, +0.128]`, `rho_d = 0.111 [-0.002, +0.197]`.
  - `GDSC2 AUC` (`Nd=12`): `r_int = 0.245 [+0.136, +0.352]` (`< 0.25`), `rho_d = 0.231 (< 0.30)`, `medWithinLineRho = 0.294` (`0.350` `M2b`). `GDSC1 AUC` (`Nd=14`): `r_int = 0.151`.
  - `M3_GR50_CV` degraded interaction calibration: `PRISM24 0.021`, `PRISM19 0.057`, `GDSC2 0.151`, `GDSC1 0.125`.
- **Canonical Driver Controls (`5 uM`, `M2 AUROC (mut-wt)` vs `PRISM 24Q2`):**
  - `EGFR | Gefitinib` (`4/46`): **`0.543 (-0.005)`** vs `PRISM` **`0.931 (-1.431)`**.
  - `BRAF | Encorafenib` (`9/41`): **`0.447 (+0.002)`** vs `PRISM` **`0.741 (-0.298)`**.
  - `BRAF | Dabrafenib / Vemurafenib`: `0.607 / 0.564 (-0.071)` (`~15×` compressed vs `-1.019 / -1.145` in `PRISM`).
  - `ERBB2 | Neratinib`: `0.610 (-0.032)` vs `PRISM 0.848 (-0.877)`.
- **Pillar 3 & 4 (`Village vs Monoculture`, `Nd=24–25`):**
  - `plate6 vs plate14` exact replicates (`50` wells @ `5 uM`): `global_r = 0.567`, **`median_drug_r = 0.293`**.
  - `Tahoe perp GDSC` (`0.5 vs 5 uM`): `r_int = 0.209 [0.068, 0.369]`; **`Tahoe perp GDSC` vs `PRISM perp GDSC`:** `r_int = 0.042 [-0.047, +0.131]` (**null**); Bystander killing `r_int = -0.068 [-0.116, +0.014]`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** Fast-killed cleanly at Stage 1 before touching a single expression shard. Replicating `cld823`'s well-by-line matrix proved that while `MOA:Protein synthesis inhibitor` and potent cytotoxics register coarse `p10` depletion (`r = 0.555`), `24h` village counts cannot supply per-line survival fractions ($r_{\text{int}} = -0.006\text{ to }0.068$ vs `PRISM`, `r = 0.293` replicate ceiling).
- **`NO_VIABLE_SPINOFF` on `Tahoe-100M` 24h Cell Counts:** Any future survivorship-bias deconfounding must target **`72h+` perturbation screens (`Sci-Plex` `72h`, `Day 6–8` CRISPRi)** or use intrinsic scRNA cell-state scores rather than `24h` cell-recovery counts.
- **Vault Note:** `VAL_DEV (344)` & `VAULT_FINAL (321)` wells and all single-cell expression shards remain `100%` untouched.

---

## 7. Resurrection Conditions & First Steps

Resurrect **only** on a **`>= 72h` multi-division pooled perturbation screen** (not `24h` `Tahoe`):
1. Require exact plate-replicate interaction correlation $r_{\text{int, rep}} >= 0.65$ and canonical driver-control recovery (`EGFR`/`BRAF` `AUROC >= 0.80`) on Stage 1 `DEV` before downloading scRNA expression matrices.
2. Reuse `go_stage1/survival/calibration.go` (`M2_ResistantAnchor`, double-centered $r_{\text{int}}$, and `2D`-CV orthogonalization).
