# Corpse Interaction Profile — `Multicollis-maximalis__10_scalefree_sga` (`SCALEFREE_SGA`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__10_scalefree_sga/TOMB.md`](../../remnants/Multicollis-maximalis__10_scalefree_sga/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`308 KB` track dir / `HEAD f56bf13`, `FAST_KILL_SUBTRACK` `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Refined:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L07`](../MEDITATIONS.md).
- **Exact Findings (`Costanzo 2016/2021` `DEV × DEV`, `VAULT_FINAL` 100% sealed):**
  - **`Part A` Synthetic Oracle — Calibration PASS (`P-02` Validated):** Two-component Neyman-orthogonal **`WLS-ForwardSIM` + $E_{\text{SN}}$ `e-HMP`** calibrated `6/6` adversarial nulls (`FWER = 0.010–0.037` across `N1`, `N2_MAF10_vQTL`, `N6_Null_InvLink`, `N7_Null_FwdExp`, `N8_Null_FwdSig`, `N9_PRIM13_Floor`) while **`RankINT` & `BoxCox` exploded to `0.870–1.000`** on `N7–N9`. Two-component WLS lifted `N6` `ARE` **`2.45×`** (`0.3443 → 0.8446`, `97.3%` of Fisher ceiling `0.8685`).
  - **`K1` & `K2` Real-SGA Empirical Falsification (`Costanzo 2016/2021`):** SGA lacks heavy lethal floors (`π_floor <= 0.0001` in `ExE`, `0.0000` in `ExN_NxE`/`NxN`/14 stresses; `0.25%` even for `f_i f_j < 0.60`), and `CostanzoMult` $f_i f_j$ already explains `99.4%` of predictable variance (`ExE` `M1a` cut only `+0.58%` [`0.08852 → 0.08800`]; `ΔAUPRC S12 = -0.0020`, `EBI = -0.0003`, `RelTop1k = -1.47%`; `Costanzo 2021` `7.5%`).
- **Salvaged Primitive:** **`PRIM-17` (`P-02` / `WLS-ForwardSIM + E_SN`, Theorem `G7c`)** — validated `METHODS_NOTE_ONLY` primitive in `PRIMITIVES_REGISTRY.md` (`2/5`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`09_scalefree_me`](Multicollis-maximalis__09_scalefree_me.md) | **Direct Predecessor → Formalization:** Completed `09_scalefree_me`'s forward-link insight with `2.45×` WLS-efficiency recovery & $E_{\text{SN}}$ (`Part A`), then empirically delimited Regime 4 by ruling out clean yeast `Bloom`/`Costanzo` (`DATA_QC` pre-check rule). | `[VERIFIED]` |
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) + [`MonoPep`](MonoPep.md) | `PRIM-17` (`WLS-ForwardSIM`, `N9` `0.015` vs `RankINT 0.870`) supplies the calibrated forward-link estimator missing from [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md) for skewed/floored assays (`τ >> 0`, `π_floor >= 15%`). | `[SYNTHESIS — UNTESTED]` |
| [`weft-scalefree`](weft-scalefree.md) | Contrasts two complementary `L04` lessons: `weft-scalefree` hit `MoCHI-3S` tie on `CR9114`, while `10_scalefree_sga` hit multiplicative $f_i f_j$ optimality on `Costanzo` (`0.1866` vs `0.1845`). | `[VERIFIED]` |
