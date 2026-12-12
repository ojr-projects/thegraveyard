# Corpse Interaction Profile — `chromatin-repair`

- **Source Tomb:** [`tombs/chromatin-repair/TOMB.md`](../../tombs/chromatin-repair/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`5.42 MB` local / `HEAD a40f8b9`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings:**
  - Dual-axis `ChromatinRepairSplitGuard` (`11` `DEV` autosomes × `DEV` donors × whole-147bp nucleosome masks) kept `VAL_DEV`/`VAULT_FINAL` 100% sealed, leaving `153` `HMF ecDNA` rotational events (`363` thinned), `429 vs 356` paired `PCAWG TMEJ vs c-NHEJ`, and `N_eff = 7.12` paired `SBS13 C>G vs SBS2 C>T` (`48` donors, top-3 donor share **`45.8–65.5%`**).
  - All primary rotational/periodic contrasts were null: `PCAWG TMEJ vs c-NHEJ` `7-mer` `R_nb = 1.050 (p_f0 = 0.1868)`; `HMF ecDNA vs BFB` `R_nb = 0.908 (p_f0 = 0.0440)`; `SBS13 vs SBS2` `R_nb = 0.504 (p_f0 = 0.8591, TCN p_f0 = 0.9960)`.
  - Caught recurrent breakpoint stacking (`7` cross-donor loci / `82` events turning a fake `p = 0.001` into `p = 0.0959`) and unbalanced donor-swap variance mismatch.
  - Observed `SNOWMAN` BEDPE `±1–3 bp` coordinate jitter.
- **Salvaged Primitive:** **`PRIM-05`** ($\text{sd}_{\text{sc}} = \sqrt{(1/n_x + 1/n_y)/(1/\text{pn}_x + 1/\text{pn}_y)}$, `N_eff` monitor, 1-event-per-donor-locus deduplication).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`eccdna_investigation`](eccdna_investigation.md) | **Shared Cohorts & `SNOWMAN` Jitter:** Both operate on `HMF`/`PCAWG` `ecDNA` vs `BFB` and `TMEJ` vs `c-NHEJ`. `chromatin-repair` contributes `PRIM-05` (`N_eff` + locus dedup); `eccdna_investigation` explains the biological confounding of `TMEJ` (`pi_bio_TMEJ = 0.593–0.73` in `POLQ_KO`) and `ecDNA` fold-back `cis`-shards (`68%`). | `[VERIFIED]` |
| [`weft-microbe`](weft-microbe.md) | Identical `±1–3 bp` boundary uncertainty (`SNOWMAN` vs `Rend-seq` 3'-end jitter `p_adj = 0.0859`) kills rigid phased sequence operators. | `[VERIFIED]` |
| [`weft-epidemiology`](weft-epidemiology.md) | Both exemplify `L05` nominal-vs-effective collapse (`48` donors → `N_eff = 7.12` here; `eff_clades = 0.483` in *M. tb*). | `[VERIFIED]` |
| [`01_nhanes_extremal`](Multicollis-maximalis__01_nhanes_extremal.md) | Patient/hospital-level recurrence in ICU cascades requires `PRIM-05` donor/patient deduplication & `N_eff` monitoring inside [`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md). | `[SYNTHESIS — UNTESTED]` |
