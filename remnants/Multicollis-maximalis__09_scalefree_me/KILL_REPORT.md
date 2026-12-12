# Kill Report — `09_scalefree_me` (`SCALEFREE_MARGINAL_EPI` `v0.05`)

- **Verdict:** **`KILLED at v0.05`** (`2026-12-12`)
- **Post-Audit Compute Window:** `2026-12-12T08:40:07Z` $\to$ `2026-12-12T09:19:43Z` (`2376.23 s`, `GOMAXPROCS=3`)
- **Cohort:** `Bloom et al. 2015` yeast cross (`DEV` only: `N = 2,110` segregants across `561` tetrads; `M_pruned = 435` at `|r| <= 0.80`; `20` traits; Bonferroni `alpha = 1.149e-04`).
- **Vault Integrity:** `VAL_DEV` (`1,109` segregants / `295` tetrads) and `VAULT_FINAL` (`1,171` segregants / `315` tetrads) remained **100% sealed and untouched** (`TestVaultIsolation` passed).

---

## 1. Pre-Registered 3-Way Kill Gate Verdict

| Kill Condition | Criterion (`SCALEFREE_MARGINAL_EPI_BRIEF.md`) | Observed Post-Audit Value | Triggered? |
|---|---|---|---|
| **Kill 1 (`RankINT` No Real Mirage)** | `< 15%` FWER on additive nulls **OR** `< 20%` mirage fraction among real `DEV` calls | `RankINT-GxPRS` FWER = `0.330` on `Null_FwdLink` (`0.043` on `Null_InvLink`, `0.037` on `Null_Linear`), **BUT real-`DEV` mirage fraction vs `ScaleFree-InvTrans` = `1.6%` (`1/64` Bonf) for `RankINT-GxPRS` and `3.3%` (`1/30` Bonf) for `RankINT-FAME`** (`< 20%`) | **`TRUE` (KILL)** |
| **Kill 2 (`Box-Cox` Saturation)** | `Box-Cox` matches `ScaleFree-ME` within `<= 2%` FWER on all nulls **AND** `<= 0.005` on hub precision / `Δρ` / `ΔR²` | `max ΔFWER = 0.0125` (`<= 0.02`), `k=3 |Δ(Δρ)| = 0.00089` (`<= 0.005`), `k=3 |Δ(ΔR²)| = 0.00036` (`<= 0.005`); `H1->H2` Top-3 `|ΔPPV| = 0.033` (`BoxCox = 16.7%` vs `InvTrans = 13.3%`) | `false` *(strictly on higher Box-Cox PPV; functionally saturated)* |
| **Kill 3 (`L07` Zero Surviving Biology)** | `< 5` surviving hubs across 20 traits **OR** fails to beat both `RankINT` and `BoxCox` on held-out precision / `Δρ` | `28` `ScaleFree-InvTrans-GxPRS` clumped hubs (`>= 5`), ordinal `k=3 Δρ = -0.00484` beats `-0.00559` & `-0.00573`, **yet ALL 4 methods yield negative OOF `Δρ` (`95% CI < 0`) and negative mean `ΔR²`** | `false` *(threshold only; zero positive OOF prediction gain)* |

**Overall Verdict:** `overall_pass = false` (`DISCARD`). Track cleanly retired at `v0.05`.

---

## 2. Quantitative Post-Audit Summary (`V005_SUMMARY.md` / `v005_results.json`)

### Part A — Zero-Epistasis Additive Null Calibration (`400` Replicates/Regime) & Planted Power
| Method | `Null_Linear` FWER (`MajFP`) | `Null_InvLink` FWER (`MajFP`) | `Null_FwdLink` FWER (`MajFP`) | Planted Epi Power |
|---|---:|---:|---:|---:|
| `Raw-OLS` | 0.040 (0.000) | 0.268 (0.104) | 0.410 (0.290) | - |
| `Raw-BF` | 0.065 (0.000) | 0.445 (0.329) | 0.388 (0.276) | - |
| `RankINT-GxPRS` | 0.037 (0.000) | 0.043 (0.000) | 0.330 (0.156) | 100.0% |
| `RankINT-FAME` | 0.092 (0.000) | 0.098 (0.000) | 0.095 (0.000) | 97.5% |
| `RankINT-BF` | 0.052 (0.001) | 0.030 (0.000) | 0.058 (0.001) | - |
| `RankINT-DGLM` | 0.050 (0.001) | 0.028 (0.000) | 0.083 (0.006) | - |
| `BoxCox-GxPRS` | 0.035 (0.000) | 0.055 (0.003) | 0.360 (0.230) | 100.0% |
| `BoxCox-BF` | 0.060 (0.001) | 0.188 (0.107) | 0.268 (0.127) | - |
| `ScaleFree-InvTrans-GxPRS` | 0.037 (0.000) | 0.043 (0.000) | 0.352 (0.207) | 100.0% |
| `ScaleFree-InvTrans-FAME` | 0.087 (0.000) | 0.122 (0.000) | 0.125 (0.001) | 100.0% |
| `ScaleFree-InvTrans-BF` | 0.080 (0.004) | 0.043 (0.002) | 0.195 (0.068) | - |
| `ScaleFree-ForwardSIM` | 0.035 (0.000) | 0.037 (0.000) | 0.025 (0.000) | 95.5% |

### Part B & C — Real-Trait Mirages, OOF Prediction & Half-Split Replication
- **Real-Trait Mirage Audit:** Untransformed `Raw-OLS` (`37.4%` Bonf mirage / `29.0%` null-overlap) and `Raw-BF` (`57.1%` / `42.9%`) suffer severe scale-curvature mirages on Bloom 2015 traits. However, Bloom 2015 phenotypes are continuous colony-size ratios with `0 / 20` floor/ceiling tie flags (`max |skew| = 1.562` in [`DATA_QC.md`](results/DATA_QC.md)), so `Rank-INT` removes nearly every mirage (`1.6%` for `RankINT-GxPRS`, `3.3%` for `RankINT-FAME`, `3.8%` for `RankINT-BF`, `7.9%` for `RankINT-DGLM`), leaving almost zero residual signal specific to `ScaleFree-InvTrans`.
- **Held-Out 5-Fold CV (`Part C1`):** For `k=3` hubs, every method degraded OOF Spearman correlation and common-scale `R²`:
  - `ScaleFree-InvTrans-GxPRS`: `Δρ = -0.00484 [-0.00629, -0.00336]`, `ΔR² = -0.00069 [-0.00263, +0.00133]`
  - `RankINT-GxPRS`: `Δρ = -0.00559 [-0.00709, -0.00409]`, `ΔR² = -0.00190 [-0.00380, +0.00010]`
  - `BoxCox-GxPRS`: `Δρ = -0.00573 [-0.00742, -0.00411]`, `ΔR² = -0.00105 [-0.00320, +0.00102]`
  - `ScaleFree-ForwardSIM`: `Δρ = -0.00882 [-0.01035, -0.00736]`, `ΔR² = -0.01165 [-0.01329, -0.00993]`
- **Half-Split Replication (`Part C2`):** Only `1–4` Bonferroni hubs existed in `DEV_HALF_1` (`1,054` segregants); on Top-3 hubs (`60` across 20 traits), `BoxCox-GxPRS` achieved `21.7%` ME replication / `16.7%` pairwise PPV vs `21.7%` / `13.3%` for `ScaleFree-InvTrans-GxPRS` and `20.0%` / `13.3%` for `RankINT-GxPRS`.

---

## 3. Root Lessons & Salvageable Insights (Do Not Re-Pitch Without New Mechanism)

1. **Continuous QTL traits without hard floor/ceiling ties or extreme exponential curvature are already well-protected by `Rank-INT` (and nearly matched by 1-df `Box-Cox`).** Fitting a joint I-spline inverse transformation (`ScaleFree-InvTrans`) adds essentially zero real-data epistasis specificity (`1.6–3.3%` difference vs `Rank-INT`) when real trait skew is modest (`|skew| <= 1.56`, `0/20` boundary spikes).
2. **`ScaleFree-ForwardSIM` genuinely solves forward-link additive mirages (`Null_FwdLink` FWER `0.025`, `MajFP = 0.000`), whereas ALL inverse-transformation methods (`RankINT`, `BoxCox`, `InvTrans`) collapse on `Null_FwdLink` (`FWER = 0.330–0.360`).** Inverse transformations fail when additive noise is added *after* a sharp convex link (`y = exp(0.8 η) + ε`), because constant residual variance exists in `y - g(η)` rather than `h(y) - η`. On Bloom 2015 yeast traits, however, `ScaleFree-ForwardSIM` lost empirical power (`22` Bonf hits vs `71`, `0/1` H1->H2 Bonf replication, `k=3 Δρ = -0.00882`). Only domains with known sharp post-link additive noise (not general continuous yeast traits) could benefit from a forward `SIM` approach.
3. **Unclustered `FAME` inflates null FWER under family/tetrad blocking (`0.087–0.125` vs nominal `0.05` across all null regimes).** Tetrad-clustered Wald inference (`RankINT-GxPRS`, `BoxCox-GxPRS`, `ScaleFree-ForwardSIM`) remained well-calibrated (`0.035–0.040`) on `Null_Linear`.
