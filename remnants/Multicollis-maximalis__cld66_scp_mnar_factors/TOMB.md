# TOMB — `Multicollis-maximalis` / `cld66_scp_mnar_factors` (`P-65` × `nPOP` SCP)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `870ccd03501b09daeff2ec540244eb11d29b8368`) |
| **Source Subpath** | `workspaces/cld66_scp_mnar_factors/` (`v0.1.2`, pure Go `go_probe/`) |
| **Kill Date** | `2026-12-12` (`538.3 s` compute, clean-context audit `d8ee1d64-501f-4af0-a48b-42853d0ff10c`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` / `PROBED_KILL` at `v0.1.2`, AvsB `S3_PROBED / NO_HEADROOM`) |
| **Vault / Split Status** | **`VAL_DEV` (`37` `pSCoPE`, `16` `plexDIA`) & `VAULT_FINAL` (`35`, `10`) = 100% SEALED UNTOUCHED** (`split_manifest.tsv` SHA256 `a015d972...4c9bd`; `eval_harness/main.go` `v0.1.2` SHA256 `78cbc5fd...fbe8cf86`) |
| **Active Kernel Reference** | **`docs/triage/PRIMITIVES_REGISTRY.md`** points `P-65` (`REUSABLE_KERNEL`, counter `3/5`) to `workspaces/cld66_scp_mnar_factors/go_probe/pkg/factors/{xiong_pelger.go,baselines.go}` |
| **Source Footprint** | `249,895` bytes (~`244 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld66_scp_mnar_factors/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-65` Xiong–Pelger Pairwise-Available & IPW Factor Recovery)
Single-cell proteomics (`SCP`) exhibits `50–85%` structured missingness driven by protein flyability, cell volume/depth ($r = 0.39$ obs rate vs `3*log2(diameter)`), and LC-MS batch. Estimate:
1. **`XP-AP`:** Pairwise-available covariance $\tilde\Sigma_{ij} = |Q_{ij}|^{-1}\sum_{t \in Q_{ij}} Y_{it}Y_{jt}$ without imputed entries.
2. **`P65-Logit` / `P65-SVD-Prop`:** Covariate/mask-SVD propensity $\hat p_{it}$, **Hajek IPW** pairwise covariance $\hat\Sigma^{\text{IPW}}_{ij}$ (`w_{ijt} = 1 / max(p_hat_ijt, p_min)`), and IPW observed-only ridge-OLS factor projection (Xiong & Pelger 2023 Eq. 6).
- **Pre-Registered Kill Conditions:**
  1. Pairwise observation graph disconnects across cell states (`p_hat -> 0` variance explosion), OR
  2. `P-65` fails to beat converged `omicsGMF`, `SoftImpute`, `HKNN-3/10`, `Mean-SVD`, and `CC-PCA` on cross-platform `pSCoPE -> plexDIA` covariance/projection transfer and cell-cycle (`CDC_rho`) / melanoma-priming (`C2_AUC`, `ExtMelR`) recovery under BOTH cell-volume (`vol_norm`) and column-median (`col_med_vol`) normalizations.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Dataset:** Leduc et al. (2022) `nPOP` (`npop_scpdata_leduc2022_msv000089159`): `pSCoPE` TMTpro-18 + `plexDIA` mTRAQ-3 + CellenONE diameter (`100%` `1,755/1,755` cells).
- **Run-Disjoint Partition (`CLD66_NPOP_SCP_MNAR_2026_V1`):** Split by whole LC-MS `Set`/`Raw.file` (never splitting channels inside a TMTplex, excluding `18` failed `plexDIA` injections):
  - `pSCoPE`: `DEV = 62` runs (`405m/407u` prepared → `721` QC cells: `363` WM989 melanoma [`C1=327, C2=27, NA=9`], `358` U-937 monocytes; `2,925 × 721` matrix `66.01%` missing; **`1,970 × 363` WM989 evaluated**); `VAL_DEV = 37`, `VAULT_FINAL = 35` (**SEALED**).
  - `plexDIA`: `DEV = 22` runs (`21` QC runs, `727 × 48` melanoma, `51.56%` missing; **`408` matched `pSCoPE ↔ plexDIA` proteins / `72,535` pairs**); `VAL_DEV = 16`, `VAULT_FINAL = 10` (**SEALED**). `0` cross-split duplicates.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Package (`go_probe/pkg/factors/` + `cmd/`):**
  - `xiong_pelger.go` (`560L`): `EstimatePropensityLogit`, `EstimatePropensitySVD`, `FitXPAP`, `FitP65IPW` (`v0.1.2` verified exact Xiong–Pelger Eq. 6 parity `0.2134 vs 0.2161` in audit `d8ee1d64`).
  - `baselines.go` (`923L`): `FitCCPCA`, `FitMeanSVD`, `FitHKNNPCA`, `FitSoftImpute`, and CSR observed-entry WALS `FitOmicsGMF` (gauge-invariant SSE `tol=1e-6`, `maxIter=1500`, `ridge=0.5`).
  - `norm.go` (`323L`), `linalg.go` (`551L`), `factors_test.go` (`399L`, 5 tests incl. factor-MNAR oracle `P-65 0.890 vs Mean-SVD 0.686 / HKNN-3 0.787`), `cmd/data_qc/main.go` (`795L`), `cmd/eval_harness/main.go` (`1,061L`).
- **Python Extraction (`scripts/`):** `create_splits.py`, `download_npop.py`, `extract_dev_matrices.py`, `harvest_literature.py`.
- **Non-Obvious Traps Discovered:**
  1. **Normalization dichotomy (`vol_norm` vs `col_med_vol`):** `vol_norm` (`3*log2(diameter)`) preserves Leduc et al.'s real **glycogen-dilution** offset (`Cluster A - B = +0.7425 log2`), whereas `col_med_vol` erases glycogen dilution while boosting cross-platform `RawCovR` (`~0.16 → 0.252`). Evaluate both.
  2. **`omicsGMF` convergence:** At `ridge=0.1, maxIter=600` (`v0.1`), `omicsGMF` stalled (`relDiff=2.42e-4`); fixed in `v0.1.2` with CSR WALS (`ridge=0.5, maxIter=1500`, gauge-invariant SSE `tol=1e-6`).
  3. **TMT carrier bleed filter:** Strict `dart_qval < 0.01`, `PIF > 0.6`, `mrri < 0.05`, `cvm < 0.43` filtering is essential (`838k -> 201.8k` `DEV` PSMs).

---

## 5. Verified Quantitative Results & Audit Ledger (`v0.1.2` `DEV` Only)

- **Observation Graph Connectivity (`P >= 20`, `2,101` proteins):** `1` single connected component (`2,101/2,101` at `q_ij >= 15`; median `q_ij = 39`, `6.33%` zero-overlap pairs). `W_it` propensity logistic `AUROC = 0.9273`, yet clipped Hajek $N_{\text{eff}}$ at `p_min=0.05` dropped to **`p05 = 16.7 / p50 = 44.4`**.
- **9-Method × 2-Normalization Scorecard (`1,970 × 363` `pSCoPE` WM989, `408` `plexDIA` proteins):**
  - **`vol_norm` (`RawCovR / PxProjR / CDC_rho / C2_AUC / ExtMelR`):**
    - `CC-PCA`: **`0.1649`** / **`0.4084`** / `0.4549` / `1.0000` / `0.9187`
    - `Mean-SVD`: `0.1234` / `0.4017` / **`0.5881`** / `1.0000` / `0.9026`
    - `SoftImpute`: `0.1598` / `0.4036` / `0.4293` / `1.0000` / **`0.9293`**
    - `HKNN-3` / `HKNN-10`: `0.1596/0.1573` / `0.4005/0.3970` / `0.3860/0.4150` / `1.000/0.9999` / `0.9111/0.9145`
    - `omicsGMF`: `0.1464` / `0.3955` / `0.4363` / `1.0000` / `0.7847`; `XP-AP`: `0.1440` / `0.3995` / `0.5002` / `1.0000` / `0.8922`
    - **`P65-Logit`**: `0.1396` / `0.3932` / `0.5058` / `1.0000` / `0.8610`; **`P65-SVD-Prop`**: `0.1374` / `0.3846` / `0.4893` / `1.0000` / `0.8657`
  - **`col_med_vol` (`RawCovR / PxProjR / CDC_rho / ExtMelR`):** `HKNN-10 RawCovR 0.2520` / `HKNN-3 PxProjR 0.3857, CDC_rho 0.5107` / `Mean-SVD ExtMelR 0.7939` vs `P65-SVD-Prop 0.2385 / 0.3574 / 0.4618 / 0.7026`.
- **Block-Bootstrap 95% CIs (`P65-SVD-Prop` minus Incumbent):**
  - `vol_norm`: `dCDC_rho = -0.1012 [-0.1571, -0.0419]` vs `Mean-SVD`; `dExtMel = -0.0624 [-0.0951, -0.0389]` vs `SoftImpute`, `-0.0527 [-0.0838, -0.0289]` vs `CC-PCA`.
  - `col_med_vol`: `dExtMel = -0.0883 [-0.1370, -0.0443]` vs `Mean-SVD`, `-0.0535 [-0.1001, -0.0182]` vs `CC-PCA`.
  - Oracle-Fail shuffled `C2_AUC = 0.2683 / 0.3989` (real `1.000` across all 9 methods).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Xiong & Pelger (2023) Theorem 3 Variance-vs-Bias Wall:** Under `66%` SCP missingness mixing idiosyncratic intensity truncation with cell-size/batch covariates, IPW (`1/p_ijt`) shrinks effective sample sizes (`Hajek N_eff ~ 17–44`) and injects variance exceeding covariate-MNAR debiasing, while volume-normalized standard baselines already saturate priming (`1.000`) and cross-platform transfer.
2. **Kernel Salvage (`P-65`):** Promoted to `REUSABLE_KERNEL` (`3/5`) in `PRIMITIVES_REGISTRY.md` (`xiong_pelger.go`, `baselines.go`) with exact failure boundary documented (`66%` SCP IPW loss).
3. **`NO_VIABLE_SPINOFF` on `MSV000089159`:** Audit checked priming/cell cycle (saturated), glycogen dilution/size-scaling (covered by Leduc 2022 & Lanz 2023), phantom imputation correlations (`n=12` `DEV` pairs & Vanderaa & Gatto 2023), `U-937` monocytes (no `plexDIA` pair), CellenONE morphology (`scpImaging` 2025/2026), and peptide/proteoform discovery (`<=4`-peptide inclusion list, `n_C2 = 27`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen `P-65` on `>= 60%`-missingness TMT-SCP panels or revisit `nPOP` (`MSV000089159`). Only deploy `P-65` IPW (`xiong_pelger.go`) on panels exhibiting **moderate missingness (`~20–45%`)**, **strong covariate/factor-MNAR propensity**, and **`Hajek N_eff >= 100`** (`p_01` well bounded above `0.05`) so variance inflation does not dominate bias correction. *(Before deleting `workspaces/cld66_scp_mnar_factors/`, update or relocate the `code_ref` in `docs/triage/PRIMITIVES_REGISTRY.md` line 92 if needed.)*
