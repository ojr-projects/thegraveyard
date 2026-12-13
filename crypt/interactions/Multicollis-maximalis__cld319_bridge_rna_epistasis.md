# Corpse Interaction Profile — `Multicollis-maximalis__cld319_bridge_rna_epistasis` (`P-04` × `IS110`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld319_bridge_rna_epistasis/TOMB.md`](../../remnants/Multicollis-maximalis__cld319_bridge_rna_epistasis/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`1.89 MB` track dir / `HEAD 870ccd0`, `PROBED_KILL` at `v0.1`; **live continuation in active `workspaces/11_bridge_rna_biophysics/`**)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`MOESM3_ESM` `Target DEV N=9,016` / `Donor DEV N=10,603`, `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Massive Monotone-Link Mirage Collapsed (`L01` `[CONFIRMED]`):** Naive `log10(CPM+1)` OLS fired **`36 / 36` Bonferroni pairs** (`p = 2.11e-89`, 1-df `1.16e-134`) on Target `DEV` and **`94.0%`** `|ΔΔY| > 0.2` Donor `mm=2` quartets (`200/200` `FWER = 1.00` on empirical `lod_floor` null for naive OLS & 2-stage SIM). **`P-04` (`B3_AdditiveSIM` + Woodbury CR3)** collapsed every epistasis test to zero: Target `global p_cr3 = 0.9849`, `0/36` BH; Donor `p_cr3 = 0.8609`, `0/36` BH, Donor quartets `94.0% → 6.5%`; Core `4B p = 0.9835`; 10-fold CV `ΔR² = +0.0002` Target / `+0.0001` Donor.
  - **Spinoff Physics Exposed (`11_bridge_rna_biophysics`):** Subtracting `B3_AdditiveSIM` (`0.4220` `mm=0`, `0.2092` `mm=1`) from biological $R^2_{\text{rep}}$ (`0.7713` `mm=0`, `0.4164` `mm=1`) proved **`~45–50%` of 1D biophysical variance remains untouched** (`bRNA` 177-nt folding, RNA:DNA vs DNA:DNA stacking, 16-state `mm=1` tensor).
- **Salvaged Engineering:** `barcode.go` R2 constant-flank matcher (`r = 0.97744` vs `SuppTable3` across `44.2M` reads) + exact `P-04` Woodbury CR3 Go kernel (`p04_sim.go`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`MonoPep`](MonoPep.md) & [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | Textbook `P-04` (`PRIM-02`) triumph: `Target mm=2` (`π_zero=0.024`) & `Donor mm=2` (`π_zero=0.620`) reproduce `MonoPep`/`07_twinpeaks` `lod_floor` mirage (`94.0% → 6.5%`, `36/36 → 0/36`), proving clean `L01` cancellation. | `[VERIFIED]` |
| [`07_weft_radon`](weft-hillclimb__07_weft_radon.md) & [`weft-rna`](weft-rna.md) | Bridges non-coding RNA structure into `11_bridge_rna_biophysics`: `B3_AdditiveSIM` strips `log10(CPM+1)` `lod_floor` curvature before testing 177-nt `RNAfold` bRNA misfolding and 16-state non-canonical base pairing (`L04` escape route). | `[SYNTHESIS — UNTESTED]` |
