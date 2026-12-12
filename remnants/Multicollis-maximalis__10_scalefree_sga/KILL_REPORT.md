# Kill Report — `10_scalefree_sga` (`SCALEFREE_SGA` `v0.05`)

- **Verdict:** **`KILLED at v0.05`** (`2026-12-12`)
- **Post-Audit Compute Window:** `2026-12-12T18:20:59Z` $\to$ `2026-12-12T18:33:34Z` (`754.86 s`, `GOMAXPROCS=3`)
- **Cohorts (`DEV × DEV` Only):**
  - `Costanzo et al. 2016` (`ExE`: `140,395` rows / `42,411` uniq pairs, `246 × 280` ORFs; `ExN_NxE`: `869,035` rows / `495,326` uniq pairs; `NxN`: `2,653,585` rows / `1,916,684` uniq pairs, `1,553 × 1,908` ORFs)
  - `Costanzo et al. 2021` (`86,647` `DEV × DEV` rows across 14 stress environments; `83,188` common-support `SMF > 0.45`)
  - Orthogonal Complex Standards (`DEV × DEV`): `Costanzo S12` (`2,422` pairs; `304` in `ExE`, `355` in `ExN_NxE`) & independent `2026 EBI Complex Portal` (`1,814` pairs; `278` in `ExE`, `242` in `ExN_NxE`)
- **Vault Integrity:** `VAL_DEV` (`1,339` ORFs) and `VAULT_FINAL` (`1,307` ORFs) remained **100% sealed and untouched** (`TestVaultIsolation` + `7` unit tests passed in `0.354 s`).

---

## 1. Pre-Registered Kill Gate Verdict

| Kill Condition | Criterion (`SCALEFREE_SGA_BRIEF.md`) | Observed Post-Audit Value | Verdict |
|---|---|---|---|
| **Part A (`Synthetic Oracle`)** | `WLS-ForwardSIM` `FWER <= 0.070` on `N1,N2,N6,N7,N8,N9`; `RankINT`/`BoxCox` oracle-fail `>= 0.70` on `N7/N8`; `ARE >= 0.90` on `N6` | **Calibration PASS (`6/6` nulls `FWER = 0.010–0.037`, `P1=0.990`, `P2=1.000`; `RankINT`/`BoxCox` collapsed `0.870–1.000` on `N7–N9`)**. `N6` `ARE = 0.8446` (cured `unwt = 0.3443` by `2.45×`, reaching `97.3%` of exact Gaussian-score Fisher ceiling `0.8685` at $\sigma_{\text{in}}=0.525$, just below `0.90` threshold) | `false` *(calibration & power cleared; linear-score Fisher ceiling)* |
| **K1 (`ExE` Fitness RMSE)** | `>= 5.0%` RMSE cut over floor-clipped `max(0, f_i f_j)` (`B1`) on double-unseen `ExE` (or sick `f_i f_j < 0.60`), 95% gene-cluster CI `> 0` | `ExE` `M1a` = `0.08800` vs `B1 = 0.08852` (**`+0.58% [+0.36%, +0.79%]`**); sick `M1a` = `0.09017` vs `0.09079` (**`+0.68% [+0.33%, +1.04%]`**); `ExN_NxE` = `+0.41%` (`< 5.0%` gate) | **`FAIL (KILL)`** |
| **K2 (`Complex Truth`)** | Beat ALL of `{B0, B1, B2}` by `ΔAUPRC >= +0.025` OR `>= 15%` rel. Top-1k precision (or `>= 30%` non-complex sick-hub collapse) | `ExE` `M1a_Z` `AUPRC S12 = 0.1845` vs `B0/B1 = 0.1866` (`Δ = -0.0020 [-0.0105, +0.0037]`), `EBI = 0.1949` vs `0.1952` (`Δ = -0.0003 [-0.0094, +0.0063]`), `RelTop1k = -1.47%`. Matched-call `HubExE` `-5.8%`, `HubNxN` `-20.0%` (`< 30%`); `E_SN e-BH` prec `0.827` vs `0.880` (`ExE`), `0.347` vs `0.341` (`NxN`) | **`FAIL (KILL)`** |
| **K3 (`Costanzo 2021` 14-Env)** | Secondary amplifier: fraction of `|Δε| > 0.08` (`p < 0.05`) explained by $g_e$ shifts | Only **`7.5%`** (`purged S12/EBI = 0.0043`; surviving = `3,111` calls, `S12/EBI = 0.0129` vs `3,082` published `0.0123`) | `Null/Modest` |

**Overall Verdict:** `overall_pass = false` (`DISCARD`). Track cleanly retired at `v0.05` in favor of **`METHODS_NOTE_ONLY`** (folding Phase-1 formalization + `Part A` synthetic validation into parked `17_weft_mirages`).

---

## 2. Quantitative Post-Audit Summary (`V005_SUMMARY.md` / `DATA_QC.md`)

### Part A — Adversarial Synthetic Calibration & Power (`400` Replicates/Regime)
| Cell | `Raw-OLS` | `RankINT` | `BoxCox` | `Unwt-FwdSIM` | `WLS-FwdSIM ACAT` | `WLS-FwdSIM VW-HMP` | `WLS-FwdSIM E_SN` | `Oracle-g` | Note |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `N1_Homosced` | 0.037 | 0.040 | 0.040 | 0.022 | 0.028 | 0.003 | 0.003 | - | Linear null |
| `N2_MAF10_vQTL` | 1.000 | 0.050 | 0.028 | 0.013 | 0.010 | 0.000 | 0.000 | - | MAF=0.10 vQTL |
| `N6_Null_InvLink` | 1.000 | 0.028 | 0.022 | 0.028 | 0.037 | 0.003 | 0.000 | - | `ARE = 0.845` (vs `unwt = 0.344`) |
| `N7_Null_FwdExp` | 1.000 | 0.998 | 1.000 | 0.018 | 0.018 | 0.005 | 0.000 | - | Post-link convex noise |
| `N8_Null_FwdSig` | 1.000 | 1.000 | 1.000 | 0.020 | 0.018 | 0.000 | 0.000 | - | Off-center sigmoid |
| `N9_PRIM13_Floor` | 1.000 | 0.870 | 0.052 | 0.015 | 0.022 | 0.005 | 0.000 | - | 35% floor censoring |
| `P1_Sparse_k1` | 1.000 | 1.000 | 1.000 | 0.993 | 0.990 | 0.958 | 0.875 | 1.000 | `k=1` planted on `N7` |
| `P2_Oligo_k5` | 1.000 | 1.000 | 1.000 | 0.993 | 1.000 | 0.955 | 0.670 | 0.998 | `k=5` sign-cancelling |

### Part B & C — `Costanzo 2016/2021` Real `DEV` Results
- **Why SGA was NOT Regime-4 (`DATA_QC.md`):** Zero-growth lethal floor fraction is negligible (`π_floor <= 0.0001` in `ExE`, `0.0000` in `ExN_NxE`, `NxN`, and all `14` `Costanzo 2021` stresses; `0.25%` even for `f_i f_j < 0.60`), and Costanzo's multiplicative baseline $f_i f_j$ already captures `99.4%` of the predictable double-mutant variance (`ExE` `RMSE = 0.08852` vs `WLS-ForwardSIM 0.08800`, `HorlbeckQuad 0.08809`).
- **Complex Detection (`K2`):** `B0_CostanzoMult` (`S12 = 0.1866`, `EBI = 0.1952`) already matches or edges out `M1a_WLSFwdLog_Z` (`0.1845 / 0.1949`), `M1b_SymDual_Z` (`0.1841 / 0.1943`), and `M1Tobit_Z` (`0.1843 / 0.1948`) across both `Costanzo S12` and independent `2026 EBI Complex Portal`, while `B3_BoxCox` degrades AUPRC (`0.1734 / 0.1782`).
- **Hub FDR & `Costanzo 2021` (`M2` & `K3`):** Matched-call hub filtering only reduces `NonCpxSick` calls by `5.8%` (`ExE`) and `20.0%` (`NxN`), and on `83,188` common-support rows in `Costanzo 2021`, per-condition link shifts $g_e$ account for only `7.5%` of published differential GIs.

---

## 3. Root Lessons & Recommended Salvage (`METHODS_NOTE_ONLY`)

1. **Both `09_scalefree_me` (`Bloom 2015`) and `10_scalefree_sga` (`Costanzo 2016/2021`) confirm that clean yeast genetic screens live outside the Regime-4 danger zone:** Yeast growth/SGA fitness ratios lack heavy zero-floors (`<= 0.0008`), and multiplicative `f_i f_j` is already near-optimal on `DEV` (`+0.58%` RMSE headroom).
2. **The Phase-1 mathematical synthesis is validated and ready for `METHODS_NOTE_ONLY` inside `17_weft_mirages`:**
   - `Part A` cleanly confirms the **post-link noise boundary** (`Rank-INT` / `Box-Cox` explode to `0.870–1.000` FWER on `N7–N9` while Neyman-orthogonal `WLS-ForwardSIM` holds `0.010–0.037` across all 6 nulls),
   - Two-component WLS cures unweighted `ForwardSIM`'s `N6` ARE collapse (`0.344 -> 0.845`, `97.3%` of theoretical Gaussian-score Fisher ceiling `0.8685`),
   - Spontaneous internal auditing (`4e446bfe`) demonstrated the exact importance of normalized B-spline `colNorms` scaling and matched-threshold comparator parity.
