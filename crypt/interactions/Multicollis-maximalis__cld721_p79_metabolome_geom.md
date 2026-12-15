# Corpse Interaction Profile — `Multicollis-maximalis__cld721_p79_metabolome_geom` (`P-79` × Metabolomes)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld721_p79_metabolome_geom/TOMB.md`](../../remnants/Multicollis-maximalis__cld721_p79_metabolome_geom/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`1.04 MB` track dir / `HEAD d6df403`, `FAST_KILL_SUBTRACK` at `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`muller2022` `8` `DEV` studies + `CAMP` `509` + `CCLE` `546`, `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Arm A (`Procrustes–Bures` vs `rCCA`/`MIRTH`):** Lost **`7/7`** `muller2022` LOCO cohorts to **`rCCA`** (`ΔFOSCTTM = +0.0532 [+0.0389, +0.0666]`) and `PLS` (`+0.0348 [+0.0232, +0.0464]`); tied/trailed `rCCA` and `MIRTH`-rank within-study and on `CAMP` (`-0.0162 [-0.0379, +0.0014]`); collapsed to `alpha = 0.00` (`CCA` limit) on `CCLE`.
  - **Arm B (`Crossnobis` vs `E-distance`):** Under `FRANZOSA_IBD_2019` uneven-$N$ subsampling (`164 -> 10` vs `n_ctrl=56`), pooled `Crossnobis` inflated **`3.5×` (`9.09 -> 31.70`)** due to heteroscedastic disease dispersion (`tr(S_case)/P = 0.975 vs 0.778`), while **`E-distance` stayed `~6%` flat (`2.272 -> 2.408`)** and **Fixed-Control `Ref-Crossnobis`** held `35.57 -> 39.43`. `CAMP ↔ CCLE` 8-lineage RDM was `-0.090..-0.448` (incompatible per-cohort MS scales `OV -0.09` vs `RC18 20.73`).
- **Salvaged Kernel:** **`PRIM-19`** (`kernels/go/p79_crossnobis_bures/`, `4/4` Go tests `0.093 s`, `~1e-16` Python parity).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld571_crossnobis_gi`](Multicollis-maximalis__cld571_crossnobis_gi.md) | Completes the `P-79` story: pooled `Crossnobis` neither fixes heteroscedastic uneven-$N$ shifts (`FRANZOSA 3.5×`, `L02`) nor beats `scPerturb` `E-distance`, while `rCCA` beats `Procrustes–Bures` out-of-cohort (`L04`). | `[VERIFIED]` |
| [`01_nhanes_extremal`](Multicollis-maximalis__01_nhanes_extremal.md) & [`chromatin-repair`](chromatin-repair.md) | **`Ref-Crossnobis` (`Fixed_Ctrl_Prec`)** + within-cohort paired Tumor–Normal blocking (`CAMP COAD/PRAD`) generalizes `L02` healthy-reference anchoring (`S01` eICU non-sepsis controls) without cross-platform log2 batch shift. | `[SYNTHESIS — UNTESTED]` |
