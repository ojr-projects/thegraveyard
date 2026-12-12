# Corpse Interaction Profile — `Multicollis-maximalis__09_scalefree_me` (`SCALEFREE_MARGINAL_EPI`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__09_scalefree_me/TOMB.md`](../../remnants/Multicollis-maximalis__09_scalefree_me/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`356 KB` track dir / `HEAD f56bf13`, `FAST_KILL_SUBTRACK` `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Refined:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L07`](../MEDITATIONS.md).
- **Exact Findings (`Bloom 2015` `DEV` `N = 2,110` / `561` tetrads / `435` pruned markers / `20` traits):**
  - `Raw-OLS` (`37.4%` Bonf mirage) & `Raw-BF` (`57.1%`) fail on `Bloom 2015`, **but because real `Bloom 2015` phenotypes have `0/20` floor/ceiling ties and modest skew (`|skew| <= 1.562`), `Rank-INT` removes nearly every mirage**: `RankINT-GxPRS` (`64` hits) had only **`1.6%` (`1/64`)** mirage vs `ScaleFree-InvTrans` (`71`), triggering `Kill 1 (< 20%)`.
  - Held-out 5-fold tetrad-blocked CV (`k = 3` hubs): **ALL `4` methods yielded negative OOF `Δρ` and negative `ΔR²`** (`ScaleFree-InvTrans Δρ = -0.00484, ΔR² = -0.00069`; `ScaleFree-ForwardSIM Δρ = -0.00882, ΔR² = -0.01165`).
  - **Uncovered the Post-Link Noise Dichotomy (`Null_FwdLink`):** When additive noise enters *after* a sharp convex link ($y = \exp(0.8\eta) + \varepsilon$), **every inverse transform explodes** (`RankINT 0.330`, `BoxCox 0.360`, `ScaleFree-InvTrans 0.352`), whereas `ScaleFree-ForwardSIM` holds **`0.025` (`MajFP = 0.000`)**.
  - **Tetrad-Relatedness Leak:** Unclustered `FAME` inflated FWER (`0.087–0.125`) across all nulls under tetrad blocking (`Null_Linear` to `Null_FwdLink`), whereas tetrad-clustered `GxPRS` Wald held `0.035–0.043`.
- **Salvaged Primitive:** Feeds directly into **`PRIM-17` (`P-02` / `WLS-ForwardSIM`)** via `Null_FwdLink` dichotomy proof & `SplineBasis` normalization (`colNorms`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`10_scalefree_sga`](Multicollis-maximalis__10_scalefree_sga.md) | **Twin Yeast Falsification:** `09_scalefree_me` proved continuous Bloom 2015 QTLs are `Rank-INT` saturated *unless* noise is post-link; `10_scalefree_sga` completed `Part A` via `WLS-ForwardSIM` (`P-02`) while showing `Costanzo` SGA also lacks Regime-4 floors (`π_floor <= 0.0001`). | `[VERIFIED]` |
| [`MonoPep`](MonoPep.md) + [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | Extends `L01` & [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md): inverse transforms (`RankINT`/`BoxCox`) join `JointG7b` on the mirage list whenever noise sits outside a nonlinear link (`N7–N9`). | `[SYNTHESIS — UNTESTED]` |
| [`weft-epidemiology`](weft-epidemiology.md) & [`chromatin-repair`](chromatin-repair.md) | Unclustered `FAME` (`0.087–0.125` on tetrads) replicates `L02` cluster-structure variance inflation cleanly. | `[VERIFIED]` |
