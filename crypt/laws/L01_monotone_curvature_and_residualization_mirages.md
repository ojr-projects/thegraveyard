# Law L01 — Monotone Curvature, Residualization & Asymmetric-Floor Mirages

> **Statement:** Whenever a measurement $Y$ passes through a nonlinear monotone link $g(\eta)$ (saturation, folding stability, fluorescence readout) or differential detection censoring (floor/ceiling cutoffs), **naive linear subtraction, two-stage marginal residualization, or asymmetric floor matching algebraically fabricates spurious higher-order interactions**.

---

## 1. Verified Mathematical Mechanism `[VERIFIED]`

### Theorem G7b (Gradient-Wedge Identity — `MonoPep`, `17_weft_mirages/THEOREM_G7B_GRADIENT_WEDGE.md`)
- Suppose $Y = g(\eta) + \varepsilon$ with smooth strictly monotone $g$ and $g''(\eta) \neq 0$, where $\eta = \sum_i f_i(X_i)$ is **strictly additive** (zero true pairwise epistasis).
- Even if an arbitrary univariate spline $\hat\phi(Y)$ is fitted marginally first, or if stage-1 removes covariates $Z$ by fitting $\hat g(Z \hat\beta)$ and stage-2 fits pairwise $X_i X_j$ on residuals $y - \hat g(Z \hat\beta)$: whenever the 1D gradients $\nabla f_i \nparallel \nabla f_j$ rotate or covariates $Z$ share variance with $X$, curvature $g''(\eta)$ leaks a spurious antisymmetric bilinear gradient wedge:
  $$\text{Leak}_{ij} \propto \tfrac{1}{2}\, g''(\eta)\, (\nabla f_i \wedge \nabla f_j)$$
- **Mixed-Scale Gauge Trap (`MonoPep`):** Putting `32` continuous biophysical covariates ($\text{diag}(Z^\top Z) \sim 9100$) and `106` sparse binary AA indicators ($\text{diag} \sim 50\text{–}1000$) under a single isotropic ridge $\lambda$ with early stopping starves the binary columns and guarantees incomplete covariate partialing before stage 2.

---

## 2. Empirical Proof Across the Graveyard `[VERIFIED]`

| Corpse | Specific Mirage Observed | Measured Magnitude | Root Mechanism |
|---|---|---|---|
| **[`MonoPep`](../interactions/MonoPep.md)** | `Hs_DPP4` (`6-site + cov`) additive zero-epistasis null `y_null = min(g_SIM(phi_SIM) + e_perm, 0)` | **`+0.00550` (`[0.00349, 0.00737]`) = `58%`** of observed `+0.00950` was pure mirage (`nocov` was `+0.00220`, `0` scan hits, `min_p = 0.0998`) | Two-stage residualization (`eval_continuous_sim_cv`) + `32` continuous vs `106` binary mixed-scale Gauss–Newton ridge |
| **[`MonoPep`](../interactions/MonoPep.md)** | `pTyr-Var` naive CV `dR2_unif` inflation (`c-Src`, `Hck`, `4G10`) | **`3.5×`**, **`8.0×`** (`+0.00451 → +0.03609`), and **`6.4×`** (`+0.01288 → +0.08288`) false inflation | Global-epistasis nonlinearity + leakage across non-group-blocked folds |
| **[`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md)** | `test1c_asymmetric_floor_null`: same genotype-phenotype `CR9114 H1` (`2.6%` floored) vs `H1_cens89` (`89%` floored) | **`51` BH false positives** (`max |z| = 30.02`) under `Epistasis_dd_JointG7b` (`17` even on matched uncensored rows; `MoCHI2S=45`, `MoCHI3S=43`, `Naive_RawY_OLS=46`) | Shared Tobit slope cannot equalize two phenotypes whose effective dynamic-range curvature differs by `86` percentage points of censoring |
| **[`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md)** | Multi-triad parity-absorption capacity bound **`P-01`** | Real proteins host $m \approx 70 \gg r = 2$ structural contacts | A Rank-2 monotone manifold (`r=2`) can absorb `1` synthetic Jordan triad (`S1 S2 S3`) in Oracle 4, but fails both absorption and fit under `70` non-Rank-2 couplings |
| **[`weft-microbe`](../interactions/weft-microbe.md)** | `1B` Nanopore `audit-caller` raw-scale epistasis `dR2` | **`dR2 = +0.44297`** collapsed completely to **`R² = 0.457`** additive log-rate G-drift (`0.373` explained by a 3-parameter cubic in G-count alone; mean `0.014` at 3 G → `0.46` at 15 G in `±15 nt`) | Log-additive strand-slippage kinetics produces multiplicative saturation $p = 1 - \exp(-e^{\eta})$ lookalike interactions when tested linearly on probability scale $p$ |
| **[`weft-audit`](../interactions/weft-audit.md)** | Unprojected additive contexts leaking into nonlinear interaction heads | Inflated false rejections until `Floor 1A` QR + `[order1, C_12df]` projection (`Steer 29`) | Exact orthogonalization inside `100-kb × alt_slot` blocks restored `23/23` (`REAL 0.0464`) |
| **[`weft-scalefree`](../interactions/weft-scalefree.md)** | Marginal 8-cell parity dominance (`U-S34`), Rank-1 `SIM` on 2-state landscapes (`eqFP`, `Tetrahymena`), & `Omicron` differential missingness (`U-S33`) | `eqFP` `trial1` `[F143S, A174L, Y197R]` (`t_dr=10.45`, gap `0.00657`) collapsed at `floor=0.25` (`p=0.4545`) & `trial2` (`0/286, p=1.0`); `Omicron REGN10987` (`72.3%` missing) fired `p=0.026 -> 1.0`; `eqFP combined` `R²=0.622` vs `blue 0.956` | Averaging $g(\eta)$ over $2^{L-3}$ backgrounds fails whole-landscape monotonicity, `r=1` spills Rank-2 fluorescence into fake epistasis, and missing non-binders bias IPW `[SHARPENED]` |
| **[`09_scalefree_me`](../interactions/Multicollis-maximalis__09_scalefree_me.md)** & **[`10_scalefree_sga`](../interactions/Multicollis-maximalis__10_scalefree_sga.md)** | **Pre-Link vs. Post-Link Noise Boundary (`Null_FwdLink` / `N7–N9`)** & `colNorms` spline normalization (`P-02`, Theorem `G7c`) | When additive noise sits *outside* the convex/sigmoid link (`y = max(L, g(η + ε_b) + ε_t)`), **ALL inverse transforms collapse** (`RankINT 0.330–0.998`, `BoxCox 0.360–1.000`, `ScaleFree-InvTrans 0.352`), whereas `WLS-ForwardSIM` holds **`0.010–0.037`** (`6/6` nulls) and rescues `N6 ARE 2.45×` (`0.344 → 0.845`) | Inverse transforms stabilize variance in $h(y)-\eta$ rather than $y-g(\eta)$, fabricating post-link curvature mirages; cured by **`PRIM-17`** (`WLS-ForwardSIM + E_SN`) when `τ >> 0` or `π_floor >= 15%` `[SHARPENED]` |

---

## 3. Mandatory Antidotes (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

1. **`[VERIFIED]` Forward Joint Fitting (`PRIM-02` / `PRIM-17`) + Common Support:** Fit covariates, monotone splines $g(\eta)$ (`colNorms`-normalized), heteroscedastic two-component WLS (`PRIM-17` `WLS-ForwardSIM` for Regime-4 floors/post-link noise), and 1-df/Neyman-orthogonal outer terms jointly; **ban** un-clustered inverse transforms when `N7–N9` post-link noise or censoring exists, AND restrict cross-environment `dd` to common support (`PRIM-13`).
2. **`[VERIFIED]` Log/Poisson/Bernoulli-Link Null Before Probability-Scale Interaction (`weft-microbe`):** Test nucleotide/composition sums under a generalized linear link ($\log(-\log(1-p))$ or logit) before scoring linear probability residuals.
3. **`[VERIFIED]` Mandatory Asymmetric-Floor & Zero-Epistasis Null Gates (`PRIM-13`):** Every cross-environment (`dd`) or epistasis pipeline must run (a) simulated `y_null = min(g_SIM(phi_SIM) + e_perm, 0)` and (b) synthetic differential floor censoring (`2.6% vs 89%` on identical truth).
4. **`[SYNTHESIS — UNTESTED]`:** See **[`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)** and **[`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)** for unified auditors enforcing these checks automatically.
