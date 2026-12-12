# Corpse Interaction Profile — `MonoPep`

- **Source Tomb:** [`tombs/MonoPep/TOMB.md`](../../tombs/MonoPep/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`73.84 MB` local / `HEAD fe30b40`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings:**
  - `Hs_DPP4` (`6-site + cov`) observed `+0.00950 [0.00581, 0.01331]` (`dR2`), of which **`+0.00550 [0.00349, 0.00737]` (`58%`)** appeared on a strictly additive zero-epistasis null (`y_null = min(g_SIM(phi_SIM) + e_perm, 0)`) because `eval_continuous_sim_cv` ran two-stage residualization (`y - g_hat(Z beta)`) AND mixed `32` continuous covariates (`diag(Z^T Z) ~ 9100`) with `106` binary AA indicators (`~50–1000`) under 1 ridge + early stopping (`Theorem G7b`).
  - Without covariates (`nocov`), `Hs_DPP4` dropped to `+0.00220` (`0` scan hits, `min_p = 0.0998`); `Ce_DPF3` had `0` hits (`min_p = 0.0559`).
  - Naive CV inflated `pTyr-Var` `dR2_unif` **`3.5×`** (`c-Src`), **`8.0×`** (`Hck`, `+0.00451 → +0.03609`), and **`6.4×`** (`4G10`, `+0.01288 → +0.08288`).
  - `R&R` double-mutant `2×2` squares covered only **`0.02%`** (`qPISA`), **`0.30%`** (`pTyr-Var`), and **`0.99%`** (`SORTCERY`); `SORTCERY` showed `beta` invariance `r = 0.9982–0.9993` despite `max g'` shifting `3.51 → 5.03`.
  - Proteomics `PXD046825` `rev_sp` decoy proteins erroneously carried `isDecoy="false"`.
- **Salvaged Primitive:** **`PRIM-02`** (joint alternating cubic-spline SIM + 1-df $\alpha \hat f_i \hat f_j$ outer-product + CR3 jackknife, `>= 50%` retained variance even at $d=2$).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | **Twin Curvature Pathologies:** `MonoPep` proved two-stage residualization (`Theorem G7b`) fabricates `58%` fake epistasis; `07_twinpeaks` proved `2.6% vs 89%` differential floor censoring (`test1c_asymmetric_floor_null`) triggers **`51` BH FPs** under `JointG7b` & `43` under `MoCHI3S`. Together they form the core adversarial engine of **[`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)**. | `[VERIFIED]` / `[SYNTHESIS — UNTESTED]` |
| [`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md) | `PSERM` combinatorial DMS clonal-jackpot overdispersion (`7.67×`, `Harm-28 r = -0.025`) explains cross-replicate fragility complementary to `MonoPep`'s naive CV inflation (`8.0×`). | `[VERIFIED]` |
| [`weft-audit`](weft-audit.md) | `weft-audit`'s `Floor 1A` QR (`PRIM-01`) and `Steer 29` group-blocked CV provide exact nuisance projection when covariates/contexts are discrete, pairing with `PRIM-02` in [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md). | `[SYNTHESIS — UNTESTED]` |
| [`weft-microbe`](weft-microbe.md) | Independent confirmation (`1B` `dR2 = +0.44297` → cubic G-drift `R² = 0.457`) that failing to model a monotone/log link fabricates `dR2` epistasis. | `[VERIFIED]` |
