# TOMB — `MonoPep` (`WEFT-PepBind`)

> [!CAUTION]
> **DO NOT CITE OR CIRCULATE `manuscript/MonoPep_manuscript.pdf` AS BIOLOGICAL EPISTASIS.**
> Post-M6.5 additive-null auditing proved that **58% of `Hs_DPP4`'s `+0.0095` residual pairwise signal (`+0.00550 [+0.00349, +0.00737]`) is fabricated under a strictly additive, zero-epistasis null** (`y_null = min(g_SIM(phi_SIM) + e_perm, 0)`) due to two-stage residualization leakage + mixed-scale Gauss–Newton early stopping. Without covariates, `Hs_DPP4` drops to `dR2_unif = +0.00220` (`dR2_vhse = +0.00069`, NS; `0` scan hits, `min_p = 0.0998`), indistinguishable from `Ce_DPF3` (`0` hits, `min_p = 0.0559`).

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `MonoPep` |
| **GitHub Remote** | `git@github.com:ojr-projects/MonoPep.git` |
| **Compacted `HEAD` SHA** | `fe30b402d39bcaab5c5a2b12ada13d45bc7e2170` (`2026-12-11T19:02:05+00:00`) |
| **Upstream Lineage** | Promoted from `ojr-projects/weft-hillclimb` Track `16_weft_pepbind` (`WEFT-PepBind`) at `832d33e` / `e275e83` |
| **Kill / Park Date** | `2026-12-11` |
| **Kill Category** | `CONFIRMATORY_PARKED` (cleared `AUDIT 3` integrity, then retired post-M6.5 after Gate 1 & additive-null audit dissolved biological claims) |
| **Vault / Split Status** | `DEV` (open), `VAL_DEV` (**spent** at `AUDIT 2`), `VAULT_FINAL` (**spent** in one-shot `AUDIT 3` at `c01b588` / `832d33e`) |
| **Frozen Integrity Lock** | `8/8` SHA256 checks intact via `scripts/verify_promotion_integrity.py` (`pepbind_core.py` SHA256 `2536e793ac10d1f1c75ee7baf752746e52bebcd876ea1eb84785f5a99de5f866`; `run_v06_vault_final.py` SHA256 `e84c3e4899f072bb78ca84f188e3ac91b9659cb2012fea137f162da71249d905`) |
| **Local Source Footprint** | `77,426,116` bytes (~73.8 MB / 76M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/MonoPep/TOMB.md` + `KILL_REPORT.md` (~35 KB; ~2,200× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
High-throughput peptide screens (protease turnover MS, tyrosine kinase display, immunopeptidomics, yeast display) measure nonlinear transformations of latent additive binding/cleavage free energy $\phi = Z\beta$ (detection floors, left-censoring, ratio compression, depletion saturation). Apparent pairwise amino-acid epistasis ($\Delta R^2_{\text{pair}}$) can be an artifact of: (a) monotone assay nonlinearity ("global epistasis"), (b) sequence homology leakage across CV folds, or (c) scale/depth mismatch between compared enzymes.

### Formal Statistical Models
1. **1D Monotone Single-Index Model (`SIM-1D`, `fit_monotone_sim`):**
   $$\hat{y} = g(\phi), \quad \phi = Z\beta - \mu_\phi$$
   where $g(\cdot)$ is a non-decreasing $C^1$ quadratic/cubic I-spline basis (`eval_ispline_basis`, `n_knots = 18–20`) with nonnegative coefficients solved via `scipy.optimize.nnls` + first-difference smoothness penalty `sp_reg`, or a 2-stage out-of-fold PAVA isotonic fallback (`_fit_2stage_oof_iso`, `iso2`) or linear ridge (`_fit_linear_monotone_ridge`).
2. **Pairwise Physicochemical + Sparse-Cell Residual Auditor (`WEFT_Unified`):**
   - `WEFT_VHSE` (`Fv`): Outer products of 5D orthonormalized `VHSE` amino-acid descriptor loadings (`fit_site_harmonic_tables`), ridge-regularized via inner 3-fold cluster CV.
   - `361-Cell` (`S`): Sparse one-hot pairwise AA indicators (`min_count >= 10` in train fold), ridge-regularized.
   - `WEFT_Unified` (`_eval_unif_continuous_cv`): Combines `Fv` + Neyman-orthogonalized residual `S` (`B^perp` lock selection via inner CV).
3. **Paired Differential Contrast (`H2`, `eval_out_of_split_paired_dd` / `scan_continuous_paired_dd`):**
   - Fold-isolated symmetric quantile mapping (`_fit_apply_sym_qmap`): maps sorted train $y_a, y_b$ to $q_{\text{avg}} = \frac{1}{2}(\text{sort}(y_a) + \text{sort}(y_b))$ and interpolates eval arrays to eliminate marginal dynamic-range mismatch.
   - Shared-hyperparameter paired SIM (`_fit_shared_pair_sim`): selects one `(lam, sp_reg, best_it)` spec minimizing normalized MSE sum across both arms, computes shared residuals, then performs **two-block mandatory additive residualization** (`v0.6.3`, `T16-S16`):
     - Block 1 (`Z1_c`, bounded centered 1D AA indicators): mandatory finite ridge grid `(1, 5, 20, 80)` (excludes `1e9` so 1D shifts never leak).
     - Block 2 (`Ze`, continuous peptide/no-enzyme covariates): separate grid `(50, 250, 1000, 5000, 25000, 1e9)`.
   - Evaluates `dR2_unif_vs_null` on remaining orthogonalized contrast $d_{\text{orth}} = (y_a - \hat{y}_a) - (y_b - \hat{y}_b) - \hat{p}_{Z1} - \hat{p}_{\text{ext}}$.

### Pre-Registered `VAULT_FINAL` (`AUDIT 3`) Gates (`v0.6.3`)
- **Provenance:** All disk SHA256s match lock, `scripts_dirty == False`, exact eval sizes (`11,384/1,564`, `2,015/537`, `93/72`), `11` controls.
- **`H1` (`qPISA` Monotone-Floor Gap & Dissipation):**
  - Item 1: `boot_diff_sim_vs_olspair.ci95[0] > 0` for `Ce_DPF3_3site_clamped_cov` and `Ce_DPF3_6site_clamped_cov`; `Hs_DPP4_6site_clamped_cov` `est > 0` vs `OLS+Pair` and `ci95[0] > 0` vs `OLS-1D`.
  - Item 2: `Ce_DPF3_{3site,6site}_clamped_cov` residual `dR2_unif_vs_sim1d.est < 0.015`.
- **`H2_Primary` (`qPISA >= 10`-aa `8mer_ge10` Paired Contrast `Hs_DPP4 vs Ce_DPF3`):**
  - Item 1: `dR2_unif_vs_null.ci95[0] > 0.0`; Item 2: `primary_est > max(all 11 OOS controls)`; Item 3: `NOT (n_ctrl_ci_gt0 > 2 AND max_ctrl_est >= 0.25 * primary_est)`.
  - *(Note: Pair-level localization `P1:P1'`/`P1:P2'` and 12-cell `driver_sign_test` were retired at `AUDIT 2` after scoring `8/12`, `p = 0.1938`, and shifting `P1:P1'` → `P2:P1`.)*
- **`H3` (`pTyr-Var` 1D Gain):** Across `{c-Src, Fyn, Hck, FGFR1}`, `mean(SIM_1D - OLS_1D) > 0.02`, `>= 3/4` positive, `>= 2/4` `CI95_low > 0`, plus `0Y` attenuation (`mean_0Y < mean_1Y`, `sd_0Y < sd_1Y`).
- **Pre-Committed Post-M6.5 Gate 1 (`manuscript/GATE1_PRECOMMITMENT.md`):** Tests whether `Hs_DPP4`'s apparent residual pairwise signal (`+0.0095`) survives when matched to `Ce_DPF3`'s dynamic range (`91.98%` flat) or whether it collapses (`Branch B`), plus `beta`-invariance, homology-CV leakage, and `R&R` square coverage checks.

---

## 3. Datasets, Accessions & Split/Vault Protocol

| Cohort | Accession / Source | Filtering & Representation | Total `N` (`C`) | `DEV` / `VAL_DEV` / `VAULT_FINAL` |
|---|---|---|---|---|
| **qPISA Protease MS** | PRIDE `PXD042089` (`PXD042089_PeptideGroups.txt` SHA256 `dc3e8939...`) | Unambiguous 3-aa N-flank, `selOriginal`, complete 12 TMT channels (`S01–S06` no-enz, `S07–S09` `Ce_DPF3`, `S10–S12` `Hs_DPP4`), `rowMean > -4.7`, `len >= 6`; `8mer_ge10` requires `len >= 10` (`0.61%` tryptic `R/K` at `P6'` vs `12.47%` in `6mer`) | `41,550` (`5,933` cl; `max=574`) | `18,709` (`2,773`) / `11,457` (`1,596`) / `11,384` (`1,564`); `8mer_ge10` eval `7,919` (`1,394`) |
| **pTyr-Var Kinases/SH2** | *eLife* `82345` (`Li & Shah 2023`; `fig4-data1` `4a316050...`, `fig6-data2` `6401e4c6...`) | Canonical 20-AA `11-mer` (`#Y == 1`, `seq[5] == 'Y'`), `Flank10 = seq[:5] + seq[6:]`, `y = log2(mean)` (`>0`); plus `0Y` controls | `7,382` (`1,918`) + `370` `0Y` (`264`) | `3,331` (`883`) / `2,036` (`498`) / `2,015` (`537`); `0Y`: `157 / 120 / 93` |
| **SORTCERY (External)** | `KeatingLab/dTERMen_design/SORTCERY_data/` (`x1`, `m1`, `f100` merged & nonresolv) | Combinatorial `22-mer` BIM/PUMA variants (`16` non-redundant positions `[1..7,9,11,13,14,16..19,21]`), `y = -energy` | `6,436` unique | `72.5%` Train / `27.5%` Test (`Hamming <= 2` disjoint) |
| **HLA Immunopeptidomics** *(fast-killed v0.2–v0.3)* | `Sarkizova 2020` (`MOESM3_ESM.xlsx` `e024a954...`) & `PXD046825` (`678801d8...`) | Canonical `9-mer`s, decoys (`rev_sp` even with `isDecoy="false"`) excluded | Variable (`953–2,783` per allele) | `45% / 27.5% / 27.5%` (only `DEV` touched) |

### Homology-Disjoint Union-Find Clustering & Split Hash Law
- **qPISA:** Link peptides if they share ANY `Master Protein Accession`, OR identical `seq[:6]`, OR ANY `8-mer` substring. Partition by ascending `sha256("WEFT_PEPBIND_V02:" + cohort + ":" + min_seq)`.
- **pTyr-Var:** Link if shared `Gene` (or `SYN:<prefix>`) OR ANY `7-mer` substring (`max_cluster = 183`).
- **HLA / SORTCERY:** Link if shared protein/gene OR Hamming distance `<= 2` (exact 3-block pigeonhole index). `SORTCERY` sorted by `sha256("MONOP_SORTCERY_EXT_V1:" + min_seq)`.
- **Zero-Leakage Guard:** `verify_zero_leakage()` asserts empty intersection of sequences, proteins, and `cluster_id` across splits.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Repository Map
- `scripts/pepbind_core.py` (143 KB): Complete statistical engine (`fit_monotone_sim`, `predict_monotone_sim`, `eval_continuous_sim_cv`, `scan_continuous_paired_dd`, `eval_out_of_split_sim`, `compute_ms_flyability_covariates`, `fit_site_harmonic_tables`, `_fit_apply_sym_qmap`, `_fit_shared_pair_sim`, `cluster_paired_boot_ci`).
- `scripts/run_v06_vault_final.py` / `scripts/score_v06_audit3_vault_final.py`: Pooled `DEV + VAL_DEV -> VAULT_FINAL` runner and deterministic scorer.
- `scripts/run_gate1_diagnostics.py`: Post-M6.5 Gate 1 diagnostics (Checks 1–4).
- `scripts/run_external_sortcery_transfer.py`: Zero-tuning BH3 benchmark.
- `scripts/verify_promotion_integrity.py`: Verifies 8/8 locked confirmatory SHA256 digests.

### Core `fit_monotone_sim` Gauss–Newton Kernel (and Exact Bug!)
```python
# Core loop in _fit_sim_path (pepbind_core.py:1144-1274):
# 1. Init beta via ridge on y_c (fallback: rank(y) if ||beta|| < 1e-12), align sign(corr(Z @ beta, y)) >= 0
# 2. Standardize phi = (Z @ b - mu_p) / sd_p; build n_knots quantile knots
# 3. Solve monotone I-spline coefficients coef >= 0 via NNLS with D1 smoothness penalty sp_reg
# 4. Kurtosis-adjusted effective sample size:
#      n_eff_cl = min(N, 2.5 * C)
#      kurt = mean(deriv_cap^4) / mean(deriv_cap^2)^2
#      n_act = n_eff_cl / kurt
#      lam_eff = lam_base * mean(deriv_cap^2) * max(1.0, 6.0 * P / max(n_act, 1.0))
# 5. Gauss-Newton update: J = deriv_cap[:, None] * Z; solve (J^T J + lam_eff * I) step = J^T r - lam_eff * beta
# 6. 3-fold inner cluster CV over lam_base in (0.0, 0.5, 4.0, 12.0, 40.0), sp_reg in (0.0, 1e-4, 5e-3, 5e-2),
#    linear ridge, and 2-stage OOF PAVA isotonic (iso2) + early-stopping iteration best_it.
```

### Critical Non-Obvious Traps (Must Fix Before Any Rebuild)
1. **TRAP 1 — Two-Stage Residualization Leakage (Fatal Root Cause):**
   `eval_continuous_sim_cv` (`pepbind_core.py:2814-2839`) fits `sim_m = fit_monotone_sim(Z1_tr, y_tr)` and then fits `WEFT_Unified` **linearly on residuals** `r_tr = y_tr - p_s1_tr`. Because `Z1_tr` mixes 106 sparse binary AA indicators (`diag(Z^T Z) ≈ 50–1,000`) with 32 standardized continuous covariates (`diag(Z^T Z) ≈ 9,100`) under **one scalar isotropic ridge** `lam_eff * I` and early stopping `best_it`, Gauss–Newton halted at `it = 2–5` on `Hs_DPP4 + cov` (even lowering `pooled_oos` `R²` from `0.7412` nocov to `0.7329` cov), leaking 1D nonlinearity into stage-2 pairwise weights. **Fix:** Fit `g(phi_add + phi_pair)` **jointly** (or use separate ridge scales for binary AA vs. continuous covariates + verify against bin-permuted strictly-additive null `y_null = min(g_SIM(phi_SIM) + e_perm, 0)`).
2. **TRAP 2 — `iso2` Fallback Leakage:** `_fit_2stage_oof_iso` fits a linear OLS 1D index $\hat{\beta}_{\text{OLS}}$ first, then fits PAVA isotonic regression $g_{\text{PAVA}}(\phi_{\text{OLS}})$. Any nonlinearity in $\beta$ itself is pushed into residuals and falsely picked up as pairwise `dR2`.
3. **TRAP 3 — Unflagged `rev_sp` Decoys (`PXD046825`) & Cysteine/MS-Flyability Artifacts (`Sarkizova`):** `PXD046825` mzIdentML labels `rev_sp_` decoys with `isDecoy="false"` — filter protein accessions explicitly. Raw 9-mer HLA models recover fake epistasis from cysteine oxidation and `net charge`/`GRAVY` flyability hinges.
4. **TRAP 4 — `qPISA` `6mer` Tryptic Digestion Artifact:** Peptides `< 10` aa have `12.47%` tryptic `R/K` at `P6'` (`8mer_ge10` reduces this to `0.61%`).
5. **TRAP 5 — `DPF3_r1_vs_r3` Technical Drift:** Replicate 3 had an additive sequence shift (`add_only = +0.02531`); failing to project out `Z1_c` (`l2 = 1e9` leak in `v0.6.2`) created a `+0.0073` fake control hit. Block-separated mandatory `Z1_c` ridge (`1..80`) eliminated it to `0.00000`.
6. **TRAP 6 — Flawed Power-Matching Controls in `run_gate1_diagnostics.py`:** `1A_steep_thinned` / `1A_inf_matched` conditioned inclusion on `g'(phi)`, `1A_whole_cluster` conditioned on outcome `y < -0.5`, and `1B_depth_shift` used an additive shift instead of multiplicative `[E]·t` depletion.

---

## 5. Verified Quantitative Results & Audit Ledger

### Audit History
- `AUDIT 1` Pass 1 (`NO-GO`) → Pass 2 (`PASS`, `v0.5`); `AUDIT 2` (`VAL_DEV` `PASS`, `3bdeaa5e...`, `H2-Secondary` localization retired at `8/12` `p=0.1938`); `AUDIT 3` Pre-Unseal #1 (`NO-GO`, `l2=1e9` leak) → Pre-Unseal #2 (`GO`, `c01b588`) → `AUDIT 3` Final (`PASS`, `832d33e`, `OVERALL_AUDIT3_PASS = True`).
- **Post-M6.5 Gate 1 & Additive-Null Audit (`2026-12-11`):** Triggered **`BRANCH_B_POWER_ARTIFACT_OR_ATTENUATED`** (`KILL_REPORT.md`).

### `VAULT_FINAL` Pooled-OOS & External `SORTCERY` (`results/v06_vault_final_confirmatory.json`, `external_sortcery_transfer.json`)
| Cohort / Configuration | `OLS-1D` | `OLS+Pair` | `SIM-1D` | `SIM-1D − OLS+Pair` (or `−OLS-1D`) | Residual `dR2_unif` (CV) |
|---|---:|---:|---:|---:|---:|
| `Ce_DPF3_3site_clamped_cov` | `0.4969` | `0.6396` | `0.6930` | `+0.0534 [+0.0378, +0.0700]` | `+0.00044 [-0.00106, +0.00207]` |
| `Ce_DPF3_6site_clamped_cov` | `0.5005` | `0.6388` | `0.7186` | `+0.0798 [+0.0620, +0.0959]` | `+0.00047 [-0.00031, +0.00129]` |
| `Hs_DPP4_6site_clamped_cov` | `0.6284` | `0.7146` | `0.7329` | `+0.0183 [+0.0065, +0.0285]` | **`+0.00950 [+0.00581, +0.01331]`** *(58% fake!)* |
| `Hs_DPP4_6site_clamped_nocov` | `0.6210` | `0.7100` | `0.7412` | `+0.0312` | `+0.00220 [+0.00052, +0.00405]` (`0` scan hits) |
| `pTyr-Var` active-4 mean (`c-Src,Fyn,Hck,FGFR1`) | `0.3811` | `0.4187` | `0.5271` | `+0.1460` vs `OLS-1D` (`3/4` `CI>0`) | — |
| `pTyr-Var` `4G10` negative control | `0.2386` | `0.2386` | `0.2312` | `-0.0074 [-0.0138, -0.0006]` vs `OLS-1D` | — |
| `SORTCERY` (`all_with_nonresolv`: Bcl-xL/Mcl-1/Bfl-1) | `0.441–0.579` | `0.485–0.673` | `0.620–0.772` | `+0.0988` to `+0.1348` vs `OLS+Pair` | `0.00000` (all 3 paralogs; `6/6` contrasts `<= 4e-6`) |
| `H2_Primary` (`8mer_ge10`, `N_ev=7,919`) | `var_d=0.2604` | — | — | `add_only=+0.0157`; `dR2_unif=+0.00614 [0.0047, 0.0079]` (`expvar=0.00157`) | `0/11` controls `>0` (max UB `+0.00117`) |

### Strictly-Additive Zero-Epistasis Null Audit (`KILL_REPORT.md` §2)
| Regime (`Hs_DPP4`, `VAULT_FINAL`) | Real `dR2_unif [95% CI]` | Strictly-Additive Null `[95% CI]` | Artifact Share |
|---|---:|---:|---:|
| Unmodified `Hs_DPP4` (`6-site + cov`) | `+0.00950 [+0.00581, +0.01331]` | **`+0.00550 [+0.00349, +0.00737]`** | **58% fabricated** |
| Unmodified `Hs_DPP4` (`6-site nocov`) | `+0.00220 [+0.00052, +0.00405]` | **`+0.00185 [+0.00097, +0.00267]`** | **~84%** |
| `1B_depth_shift` (`+1.10`, `cov`) | `+0.01125 [+0.00629, +0.01751]` | **`+0.00969 [+0.00527, +0.01423]`** | **86% fabricated** |
| `1A_steep_thinned` (20 draws matching `DPF-3` `91.98%` flat) | median `+0.00355` (`11/20` `>0`) | `corr(r2_sim_1d, dR2_unif) = -0.7722` (`p=6.62e-5`) | Converged draws (`>=0.694`) collapse to `<= +0.00047` |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

### Root Causes of Kill
1. **Biological discovery dissolution:** All pairwise epistasis discoveries evaporated under progressive adversarial audits (HLA decoys/MS-flyability → `0/36`; protease localization → `8/12` null; paired contrast → `0.16%` raw variance; `Hs_DPP4` single-enzyme signal → 58–84% two-stage leakage artifact).
2. **Methodological ceiling:** `SIM-1D` nonlinearity correction works cleanly, but that is consensus (`Otwinowski 2018`, `MAVE-NN 2022`, `MoCHI 2024`); only a calibration/homology-leakage benchmark paper remained (`Branch B`), which did not justify multi-week `MAVE-NN`/`MoCHI`/`ProBound` benchmarking.

### Reusable Salvage
1. **Homology-disjoint union-find clustering (`SPLIT_PROTOCOL.md`)** — proven essential: naive random 5-fold CV on `pTyr-Var` inflated `dR2_unif` **3.5× on c-Src**, **8.0× on Hck** (`+0.00451` → `+0.03609`), and **6.4× on `4G10`** (`+0.01288` → `+0.08288`).
2. **Double-mutant square (`R&R`) applicability diagnostic** — proved `00/10/01/11` squares cover only `0.02%` of `qPISA` full peptides (`2` squares), `0.30%` of `pTyr-Var` (`9` squares), and `0.99%` of `SORTCERY` (`24` squares).
3. **`SORTCERY` within-experiment censoring invariance** — full vs. resolved-only `beta` correlates at `r = 0.9982–0.9993` despite shifting link steepness (`max g'` `3.51 → 5.03`).
4. **Separate project seed:** ~95-allele `Sarkizova 2020` HLA eluted-ligand vs. synthetic-affinity MS-flyability study (explicitly outside `MonoPep`).

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** pursuing a pure **calibration & homology-leakage methodology paper** (or testing a new joint global-epistasis architecture from `weft-scalefree` Rank-1/Rank-2 manifold tracks), NOT for `Hs_DPP4` vs. `Ce_DPF3` biological epistasis claims.

### First Steps to Reconstruct
1. Replace two-stage `y - g_hat(Z @ beta)` scoring with **joint** `g(phi_add + phi_pair)` optimization (`MAVE-NN` `additive-GE` vs. `pairwise-GE` or joint L-BFGS-B spline + separate ridge scales for binary AA vs. continuous covariates).
2. Mandate the **bin-permuted strictly-additive null** (`y_null = g_SIM(phi_SIM) + e_perm` within 20 `phi`-quantile bins) as a `Gate 0` calibration test.
3. For multi-timepoint `[E]·t` `beta`-invariance and motif interaction benchmarking, fetch `GSE175942` (`Src-Kinase_{5m,20m,60m}`) and `PyProBound` `Src_HPLC.tsv` (already verified in `KILL_REPORT.md` §5).
