# Corpse Interaction Profile — `weft-audit`

- **Source Tomb:** [`tombs/weft-audit/TOMB.md`](../../tombs/weft-audit/TOMB.md)
- **State:** **`DELETED_LOCAL`** (cleaned by Oliver `2026-12-11`; **`1,898,642,393 B` (`1.77 GB`) reclaimed**; `HEAD 66a6621`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md).
- **Exact Findings:**
  - Solved Type-I calibration in `cluster_test.py` (`4ea851`): **`23/23` calibrated nulls** (`REAL 0.0464`, `SEMI 0.0421`, `STEER_29 0.05` on human `chr22`) using `Floor 1A` `C_12df` QR (`project_floor1a=True`), full `order1` projection (`project_full_order1=True`), contiguous-block nested GBDT (`Steer 29`), and `100-kb × alt_slot` centering.
  - `CP1-T1` Gate B went `1/3`: `#1 Pangolin` GTEx SpliceMap was locally saturated (`Booster dR2 = 0.00000 / -0.00005` on `±20 bp`, `-0.00028 / -0.00016` on `±100 bp`); `#2 Baymer` `1000G chr22 v2` Booster `+0.000557 < 0.002 bits/site` (`Floor1_share = 0.2077`); `#3 HARPE DPR` (`N=121,930`, `+0.03425 / +0.03874`) passed Gate B, **but `STEER_31` exposed `~40%` at plasmid junctions (`+17/+35`), `96%+` interior overlap with `Puffin`/`ProCapNet` (`r = 0.9588`), and zero endogenous transfer (`chr8` K562 PRO-cap `r = -0.0620 / -0.0449`, `dR2 < 0`)**.
- **Salvaged Primitives:** **`PRIM-01`** (`Floor 1A` QR + `STEER_29` calibrated `cluster_test.py`), **`PRIM-14`** (`STEER_31` plasmid-junction + endogenous-locus crosswalk audit).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`MonoPep`](MonoPep.md) + [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | `weft-audit` provides the discrete nuisance-context orthogonalization (`PRIM-01`) and synthetic-vs-endogenous assay audit (`PRIM-14`) completing `MonoPep`'s `Theorem G7b` (`PRIM-02`) and `07_twinpeaks`'s `89%`-floor null (`PRIM-13`) in **[`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)**. | `[SYNTHESIS — UNTESTED]` |
| [`07_weft_radon`](weft-hillclimb__07_weft_radon.md) | Both died partly from **incumbent local saturation (`L04`)**: `Pangolin`/`Puffin`/`ProCapNet` saturated `weft-audit` (`dR2 <= 0`), just as `RNAfold`/`6-mer` saturated `07_weft_radon` (`ΔR² = -0.0113`). | `[VERIFIED]` |
| [`eccdna_investigation`](eccdna_investigation.md) | `Floor 1A` `[order1, C_12df]` QR (`PRIM-01`) cleans local sequence composition artifacts on `Option B` and TA-repeat breakend strata in [`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md). | `[SYNTHESIS — UNTESTED]` |
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) | `weft-audit`'s `STEER_31` (`HARPE` plasmid failure) echoes `v2`/`v3` forensic trap #1 (`Tsuboyama` oligo / `OpenKnot` / `Xenium` domain-shift failures). | `[VERIFIED]` |
