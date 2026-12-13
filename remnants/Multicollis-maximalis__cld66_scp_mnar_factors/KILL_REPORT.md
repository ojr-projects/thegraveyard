# Kill Report (`KILL_REPORT.md`) — `cld66_scp_mnar_factors`

- **Track ID:** `cld66_scp_mnar_factors` (`P-65` × `npop_scpdata_leduc2022_msv000089159`, `AvsB Wave 1 cld66`)
- **Date:** `2026-12-12`
- **Verdict:** **DROPPED (Falsified at `v0.1` `DEV` Gate — `NO_HEADROOM` / `PROBED_KILL`)**
- **Vault Integrity:** `VAL_DEV` (`37` `pSCoPE` runs, `16` `plexDIA` runs) and `VAULT_FINAL` (`35` `pSCoPE` runs, `10` `plexDIA` runs) remained **100% sealed and untouched**.

---

## 1. Falsification Summary

The lead brief (`docs/triage/avsb_wave1/cld66_scp_mnar_factors.md`) pre-registered the exact kill condition:
> *Kill if (1) pairwise observation graph disconnects across cell-state/platform strata ($\hat p_{ijt} \to 0$ causing extreme inverse-propensity variance explosion), OR (2) propensity-weighted factor/covariance transfer (`pSCoPE -> plexDIA`) and cell-cycle/WM989-priming AUC fail to beat converged `omicsGMF`/`KNN`/complete-case PCA after cell-volume normalization and Dart-ID/PIF filtering.*

### What `DATA_QC` & `v0.1` Found on `DEV` (`1,970` proteins × `363` `pSCoPE` WM989 cells; `408` matched `pSCoPE ↔ plexDIA` proteins, `72,535` pairs)
1. **Observation graph did NOT disconnect:** Across `2,101` melanoma proteins with $\ge 20$ observations, $q_{ij} \ge 15$ forms `1` single connected component (`2,101/2,101`, median $q_{ij}=39$, clipped Hajek $N_{\text{eff}}$ median `44.4` at $p_{\min}=0.05$).
2. **Condition (2) falsified `P-65` decisively across BOTH normalization modes (`vol_norm` preserving glycogen-dilution concentration, and `col_med_vol` column-median + explicit volume/batch residualization):**

| Method | `vol_norm` `RawCovR` | `vol_norm` `PxProjR` | `vol_norm` `CDC_rho` | `vol_norm` `C2_AUC` | `vol_norm` `ExtMelR` | `col_med_vol` `RawCovR` | `col_med_vol` `PxProjR` | `col_med_vol` `CDC_rho` | `col_med_vol` `ExtMelR` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CC-PCA` | **0.1649** | **0.4084** | 0.4549 | 1.0000 | 0.9187 | 0.2234 | 0.3807 | 0.4701 | 0.7581 |
| `Mean-SVD` | 0.1234 | 0.4017 | **0.5881** | 1.0000 | 0.9026 | 0.2459 | 0.3762 | 0.4834 | **0.7939** |
| `HKNN-3` | 0.1596 | 0.4005 | 0.3860 | 1.0000 | 0.9111 | 0.2496 | **0.3857** | **0.5107** | 0.7245 |
| `HKNN-10` | 0.1573 | 0.3970 | 0.4150 | 0.9999 | 0.9145 | **0.2520** | 0.3841 | 0.4860 | 0.7445 |
| `SoftImpute` | 0.1598 | 0.4036 | 0.4293 | 1.0000 | **0.9293** | 0.2504 | 0.3727 | 0.4747 | 0.7357 |
| `omicsGMF` | 0.1464 | 0.3955 | 0.4363 | 1.0000 | 0.7847 | 0.2225 | 0.3807 | 0.4447 | 0.7424 |
| `XP-AP` *(unweighted)* | 0.1440 | 0.3995 | 0.5002 | 1.0000 | 0.8922 | 0.2447 | 0.3774 | 0.4627 | 0.7256 |
| `P65-Logit` | 0.1396 | 0.3932 | 0.5058 | 1.0000 | 0.8610 | 0.2407 | 0.3560 | 0.4299 | 0.6999 |
| `P65-SVD-Prop` | 0.1374 | 0.3846 | 0.4893 | 1.0000 | 0.8657 | 0.2385 | 0.3574 | 0.4618 | 0.7026 |

3. **Block-Bootstrap 95% CIs (`P65-SVD-Prop` minus incumbent):**
   - `vol_norm`: `P65-SVD-Prop` significantly *underperforms* `Mean-SVD` on non-circular cell-cycle recovery (`dCDC_rho = -0.1012 [-0.1571, -0.0419]`) and *underperforms* `SoftImpute` (`-0.0624 [-0.0951, -0.0389]`), `CC-PCA` (`-0.0527 [-0.0838, -0.0289]`), `HKNN-10` (`-0.0487`), `HKNN-3` (`-0.0454`), and `Mean-SVD` (`-0.0349`) on non-circular `Diff_prot_plexDIA` melanoma priming (`ExtMelR`).
   - `col_med_vol`: `P65-SVD-Prop` significantly *underperforms* `Mean-SVD` (`dExtMel = -0.0883 [-0.1370, -0.0443]`) and `CC-PCA` (`-0.0535 [-0.1001, -0.0182]`), and trails `HKNN-10` (`0.2520 vs 0.2385`) and `SoftImpute` (`0.2504 vs 0.2385`) on cross-platform correlation transfer.
   - `C2_AUC` saturates at `1.0000` (`0.9999–1.0000`) for all 9 methods (oracle-fail shuffled control drops to `0.2683` / `0.3989`).

---

## 2. Root Cause (Why `P-65` Lost)

1. **Variance-vs-bias trade-off under `66%` SCP missingness:** While `P-65` cleanly beats `Mean-SVD` (`0.890 vs 0.686`) and `HKNN-3` (`0.890 vs 0.787`) on synthetic factor-MNAR panels with strong latent selection, real `nPOP` missingness combines intensity/flyability truncation with depth/batch covariates. Inverse-propensity weighting (`1 / p_ijt`) shrinks effective sample sizes (`Hajek Neff ~ 17–44`) and injects estimation variance that outweighs covariate-MNAR debiasing, confirming Xiong & Pelger (2023) Theorem 3 (propensity weighting trades efficiency for misspecification robustness).
2. **Biology headroom saturated after proper normalization:** Once `pSCoPE` is filtered (`dart_qval < 0.01`, `PIF > 0.6`, `mrri < 0.05`) and normalized for cell volume (`3*log2(diameter)`) or concentration (`col_med_vol`), standard `SoftImpute`, `HKNN`, `CC-PCA`, and `Mean-SVD` already saturate WM989 priming (`C2_AUC = 1.000`, `ExtMelR = 0.929`) and achieve top cross-platform `pSCoPE -> plexDIA` transfer (`PxProjR = 0.408`, `RawCovR = 0.252`).
3. **Internal Integrity Verification:** A fresh clean-context code/data-integrity reviewer (`d8ee1d64-501f-4af0-a48b-42853d0ff10c`) verified zero vault leaks, zero label leaks, exact Xiong–Pelger Eq. (6) parity (`FactCovR = 0.2134` vs `0.2161`), and full convergence of all iterative baselines.

---

## 3. Mandatory Salvage Sweep (`PLAYBOOK.md` §1.9)

- **Dataset Card (`docs/datasets/cards/npop_scpdata_leduc2022_msv000089159.md`):** Upgraded to `L2_PROBED` (`verdict: SATURATED_SCOOPED` for MNAR factor/priming recovery; note that `nPOP` preserves the real glycogen-dilution protein-concentration phenotype `Cluster A - B = +0.7425 log2` under explicit `3*log2(diameter)` normalization, which column-median centering erases).
- **Primitive Card (`P-65` in `docs/triage/PRIMITIVES_REGISTRY.md`):** Upgraded from `THEORY_ONLY` -> `REUSABLE_KERNEL` (`code_ref: workspaces/cld66_scp_mnar_factors/go_probe/pkg/factors/{xiong_pelger.go,baselines.go}`, `NOVEL_METHOD_COUNTER: 3 / 5`), documenting the pure-Go `XP-AP`, `P65-Logit`, `P65-SVD-Prop`, `omicsGMF`, `SoftImpute`, and `HKNN` benchmark suite and its exact failure boundary (`66%` SCP missingness where IPW variance > MNAR bias).
- **AvsB Ledger (`docs/collisions/LEDGER.tsv`):** `cld66` updated via `avsb_central.py record` (`stage: S3_PROBED`, `status: PROBED_KILL`, `reason_code: NO_HEADROOM`).

---

## Post-Kill Dataset Salvage & Spinoff Reflection

> **Mandatory Question:** *"Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

- **Vault Hygiene Check:** `VAL_DEV` (`37` `pSCoPE` runs, `16` `plexDIA` runs) and `VAULT_FINAL` (`35` `pSCoPE` runs, `10` `plexDIA` runs) remained **100% sealed and untouched**; this reflection uses `DEV` summaries (`DATA_QC.md`, `v01_dev_eval.json`), `leduc2022_npop.md`, and 2023–2026 literature checks only.
- **Audit of Unused Axes & Residuals on `DEV` (`npop_scpdata_leduc2022_msv000089159`):**
  1. **Priming, Cell Cycle & Cross-Platform Transfer (`SCOOPED / CROWDED` & Saturated):** Standard baselines already saturate WM989 priming (`C2_AUC = 0.9999–1.0000` across all 9 methods; `ExtMelR = 0.9293` for `SoftImpute vol_norm`) and cross-platform transfer (`RawCovR = 0.2520` for `HKNN-10 col_med_vol`; `PxProjR = 0.4084` for `CC-PCA vol_norm`; `CDC_rho = 0.5881` for `Mean-SVD vol_norm`). Recent SCP factorization/imputation benchmarks (`omicsGMF` Segers et al. 2025; `SoftHybrid` 2026) already target `leduc2022_pSCoPE`.
  2. **Glycogen Dilution & Cell-Size Scaling (`SCOOPED / CROWDED`):** While `DATA_QC` confirmed the `Cluster A - B = +0.7425 log2` protein concentration offset under `3*log2(diameter)` normalization (which `col_med_vol` erases while boosting `RawCovR` from `~0.16` to `0.252`), Leduc et al. (2022, Fig. 4d–f) already established glycogen dilution, and Lanz et al. (2023, *J. Proteome Res.*) already established single-cell proteome size-scaling ("protein slope" / histone volume proxies).
  3. **Imputation-Induced Phantom Correlations (`SCOOPED / CROWDED` & Low-$N$):** Although `HKNN`/`SoftImpute` produced `phantom_frac_gt025 = 1.00` on `DEV` pairs with `PsMissMean >= 0.65` and `|PxCorr| < 0.05`, this subset has only `n = 12` pairs in `DEV`, and Vanderaa & Gatto (2023, *J. Proteome Res.*) already published the canonical critique of imputation-inflated correlations on `leduc2022_pSCoPE`.
  4. **Unused `U-937` Monocytes (`358` `DEV` cells), CellenONE `elongation`, & Peptide-Level Data (`STRUCTURALLY_UNDERPOWERED` / `SCOOPED`):** `U-937` lacks paired `plexDIA` validation in `MSV000089159` and its CDC covariation was already mapped in Leduc et al. (2022, Fig. 3); CellenONE morphology (`diameter`/`elongation` QC) is covered by `scpImaging` (Loi, Holmes et al. 2025/2026); and `pSCoPE` inclusion lists capped peptides at `<= 4` highest-intensity unmodified/Met-ox precursors per protein (`66.01%` missingness, `n_C2 = 27` in `DEV`), making `PeCorA`/`ProteoForge` (2025/2026)-style proteoform discovery underpowered compared to deep DIA/Astral SCP cohorts.

**`NO_VIABLE_SPINOFF`** — `npop_scpdata_leduc2022_msv000089159` is biologically saturated (`C2_AUC = 1.000`, `ExtMelR = 0.929`), its size-scaling, phantom-correlation, and morphology angles are scooped in 2022–2026 literature, and its `<= 4`-peptide `pSCoPE` inclusion design plus `n_C2 = 27` `DEV` count underpowers peptide/proteoform spinoffs.
