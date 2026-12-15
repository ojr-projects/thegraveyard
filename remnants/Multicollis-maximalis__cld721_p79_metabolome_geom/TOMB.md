# TOMB — `Multicollis-maximalis` / `cld721_p79_metabolome_geom` (`P-79` `Crossnobis` + `Procrustes–Bures`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `d6df403e20e2ae6d40f4399815ccde374fb1dbe2`) |
| **Source Subpath** | `workspaces/cld721_p79_metabolome_geom/` (`v0.05`, pure Go `go_p79/` + Python `scripts/`) |
| **Kill Date** | `2026-12-13`/`14` (Killed at `v0.05` under sharpened binary-upside bar; clean integrity audit `p79_integrity_reviewer`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` at `v0.05`, `DEV`-only) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNTOUCHED** (`0` rows accessed; `split_manifest.json` SHA256 `12d58a95...9bd0dc`) |
| **Harvested Kernel** | Standalone Go package promoted to **`kernels/go/p79_crossnobis_bures/`** (`4/4` tests PASS in `0.093 s`; `~1e-16` parity with Python) |
| **Source Footprint** | `1,089,399` bytes (`~1.04 MB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld721_p79_metabolome_geom/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-79`: `Crossnobis` + $\alpha$-Regularized `Procrustes–Bures` / `netrep`)
1. **Arm A (`Procrustes–Bures`, $\alpha \in [0, 1]$):** Cross-omic Taxa↔Metabolite (`muller2022`) and RNA↔Metabolite (`CAMP`, `CCLE`) spaces lack coordinate identity (`Q = I` undefined). Interpolate between `CCA` ($\alpha = 0$) and unwhitened `vegan::protest` ($\alpha = 1$) via metric `Procrustes–Bures`, testing FOSCTTM (1,000× cluster bootstrap) against converged **`rCCA`**, `PLS`, `MintTea sGCCA`, `vegan::protest`, and `MIRTH`-rank.
2. **Arm B (`Crossnobis` + `CAMP`↔`CCLE` Transfer):** Ledoit–Wolf whitened cross-partition contrasts eliminate positive $\left(\frac{1}{n_1} + \frac{1}{n_2}\right) P$ finite-$N$ Mahalanobis bias and uneven-$N$ subsampling inflation better than naive Mahalanobis and `scPerturb`'s unbiased `E-distance`, and recover cross-cohort `CAMP`↔`CCLE` 8-lineage RDM conservation.
- **Sharpened Kill Bar:** Must beat `rCCA`/`PLS`/`sGCCA`/`MIRTH` AND unbiased `E-distance` with 95% CIs excluding 0 OR unlock a clear binary cross-cohort tipping point.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Salt:** `cld721_p79_metabolome_geom_v1_20261213` (line-1 manifest guard enforced; `0` subject/patient/cell-line leaks):
  1. **`muller2022_minttea_gut_metabolome` (`14` studies, `2,900` samples, `1,849` unique subjects):** Stratified LOCO split into `DEV = 8` studies (`DEV_TUNE=674`, `DEV_TEST=461`, `4` subject-clustered Crossnobis folds; `ERAWIJANTARI`, `FRANZOSA_IBD_2019`, `JACOBS`, `KANG`, `KOSTIC`, `POYET`, `SINHA`, `WANG_ESRD_2020`), `VAL_DEV = 3` (`901` samples: `MARS`, `WANDRO`, `iHMP` **SEALED**), `VAULT_FINAL = 3` (`864`: `HE`, `KIM`, `YACHIDA` **SEALED**).
  2. **`CAMP` Pan-Cancer Tumors (`988` specimens, `14` cohorts, `11` cancers, *Nat. Metab.* 2023 `Zenodo 7150252`):** `RC20` (`76`) sealed in `VAL_DEV`; `LiCa1` (`54`) sealed in `VAULT_FINAL`; remaining 12 cohorts blocked by canonical `PatientBlock` (`COAD` 37 pairs, `PRAD` 43, `HCC` 3) → `DEV_TUNE=308`, `DEV_TEST=204` (`509` observed), `VAL_DEV=246`, `VAULT_FINAL=230`.
  3. **`CCLE` Cell Lines (`928` lines × `225` metabolites, *Nat. Med.* 2019):** Stratified `Growth.Medium × Site_Primary` → `DEV_TUNE=330`, `DEV_TEST=216` (`546` lines, `536` w/ RNA TPM), `VAL_DEV=175`, `VAULT_FINAL=207`. Only `78` cleaned names overlap `CAMP` union (`2,197`).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Package (`go_p79/` -> preserved in `kernels/go/p79_crossnobis_bures/`):**
  - `crossnobis.go` (`396L`): `LedoitWolfCov`, `CrossnobisPair`, `UnbiasedEDistance`, `UnbiasedEDistanceBoth`.
  - `procrustes_bures.go` (`325L`): `FitProcrustesBures`, `EmbedTestPair`, `EmbedTestPairAligned`, `DualBuresShapeFromGrams`.
  - `linalg.go` (`492L`), `p79_test.go` (`347L`, `4/4` PASS), `cmd/{data_qc,eval_harness}/main.go` + Python `baselines_incumbents.py`, `export_dev_tables.py`, `lock_splits.py`.
- **Non-Obvious Geometric & Cohort Traps Discovered:**
  1. **Heteroscedastic Disease Dispersion Destroys Uneven-$N$ `Crossnobis` Invariance:** In `FRANZOSA_IBD_2019`, IBD cases have larger variance and rotated covariance than controls (`tr(S_case)/P = 0.975` vs `0.778`; `diff^T P_case diff = 8.89` vs `diff^T P_ctrl diff = 40.88`). Subsampling cases (`164 -> 10` vs `n_ctrl=56`) shifted pooled Ledoit–Wolf precision from 75% case to 85% control and raised shrinkage `0.208 -> 0.474`, inflating **`Crossnobis` `3.5×` (`9.09 -> 31.70`)**! Anchoring precision on the healthy/normal group (**`Fixed_Ctrl_Prec` `Ref-Crossnobis`**) held it flat (`35.57 -> 39.43`).
  2. **Per-Cohort MS Scale Trap in `CAMP`:** Separate cohorts use incompatible log2 offsets (`OV` median `-0.09` with `206` exact `0`s vs `COAD` `4.4` vs `RC18MR` `20.73`), confounding cancer lineage with batch; `DualBures` ($\alpha=0$) on $K=8$ centroids with $P \ge 7$ degenerated to `1.000` subspace saturation.
  3. **`WANG_ESRD_2020` `0.4%–5.4%` KEGG Jaccard Trap:** `WANG_ESRD` has strong internal signal (`Crossnobis = 47.44`, `PB_fosc = 0.170`) yet shares only `2–19` KEGG/HMDB IDs with other `DEV` studies (`KOSTIC ∩ WANG = 2` = `0.4%`).
  4. **Opposite TME vs Media Peeling Behavior:** Stripping `<= 3` TME immune PCs *degraded* `CAMP` RNA↔metabolite alignment (`BRCA 0.171 -> 0.272`, `PDAC 0.139 -> 0.306`), whereas stripping media/doubling-time improved `CCLE` (`0.071 -> 0.067`).

---

## 5. Verified Quantitative Results & Audit Ledger (`DEV` Only)

- **Arm A — `Procrustes–Bures` FOSCTTM (Lower = Better, `1,000×` cluster bootstrap 95% CI):**
  - **LOCO `muller2022` (`7` `DEV` studies, `115` genera ↔ `54` metabs):** Lost **`7 / 7`** to **`rCCA`** (`ΔFOSCTTM = +0.0532 [+0.0389, +0.0666]`, e.g. `FRANZOSA 0.270 vs 0.219`, `KANG 0.365 vs 0.279`, `SINHA 0.472 vs 0.406`) and **`PLS`** (`+0.0348 [+0.0232, +0.0464]`); trailed `sGCCA` (`+0.0235`) & `MIRTH`-rank (`+0.0166`).
  - **Within-Study `muller2022` (`8` studies):** Beat `PLS` (`-0.0314 [-0.0575, -0.0016]`) & `sGCCA` (`-0.0438 [-0.0689, -0.0196]`), tied/trailed `rCCA` (`+0.0188 [-0.0045, +0.0455]`) & `MIRTH`-rank (`+0.0187 [-0.0215, +0.0637]`).
  - **`CAMP` (`9` `DEV` cohorts):** Beat `protest` (`-0.0346` raw / `-0.0376` TME-adj), failed to beat `rCCA` (`-0.0162 [-0.0379, +0.0014]` raw, `+0.0134 [-0.0206, +0.0541]` TME) or `MIRTH`-rank (`-0.0015 / +0.0112`).
  - **`CCLE` (`536` `DEV` lines):** Collapsed onto **`alpha = 0.00`** boundary (`0.0706` raw / `0.0675` media-adj vs `MIRTH 0.0695/0.0686`, `rCCA 0.0790/0.0759`).
- **Arm B — `Crossnobis` vs `E-distance` & `CAMP ↔ CCLE` Tipping-Point:**
  - Finite-$N$ null debiasing worked (`KOSTIC n=19`: `NaiveMahal 9.79 [null 8.48] -> Crossnobis 2.19 [null 0.36]`), **but `scPerturb` unbiased `E-distance` ALREADY achieved near-zero null bias** (`ERAWIJANTARI -0.001`, `FRANZOSA -0.008`, `WANG -0.004`) AND remained **`~6%` flat under `FRANZOSA` `164 -> 10` uneven-$N$ subsampling (`2.272 -> 2.408`)** where `Crossnobis` inflated **`3.5×` (`9.09 -> 31.70`)**.
  - **`CAMP ↔ CCLE` 8-lineage RDM Spearman:** Null/negative everywhere (`Crossnobis -0.090` raw / `-0.124` adj / `-0.013` 225-metab; `EDistL2 -0.412 / -0.448`; 6-lineage raw log2 `-0.25`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Both `P-79` Components Replaced by Stronger Simpler Incumbents:** Ridge `rCCA`/`MIRTH`-rank wins/ties cross-omic alignment across cohort holds, while `scPerturb`'s unbiased `E-distance` already matches `Crossnobis` null debiasing *and* resists uneven-$N$ heteroscedastic precision shifts.
2. **Kernel Harvested Cleanly:** Standalone pure-Go package already preserved in `kernels/go/p79_crossnobis_bures/` (`PRIMITIVES_REGISTRY.md` `REUSABLE_KERNEL`).
3. **Dataset Cards Upgraded (`L2_PROBED`, `RICH_RESIDUAL`):** Documented `Ref-Crossnobis` (`Fixed_Ctrl_Prec`), `WANG_ESRD` sparse-KEGG trap, and TME vs cell-intrinsic RNA→metabolite transferability (`Benedetti 2023`, `UnitedMet 2025` crowding noted).

---

## 7. Resurrection Conditions & First Steps

Do **not** resurrect pooled `Crossnobis` or `Procrustes–Bures` on `muller2022` or `CAMP ↔ CCLE`. Only revisit **`Ref-Crossnobis` (`Fixed_Ctrl_Prec`)** paired with matched within-cohort Tumor–Normal controls (`CAMP` `COAD`/`PRAD`/`BRCA_Terunuma`/`RC18`) if tied to a strong, unscooped clinical/biomarker endpoint, or use reaction/pathway-aggregated modules to bridge `WANG_ESRD_2020`-like sparse KEGG studies.
