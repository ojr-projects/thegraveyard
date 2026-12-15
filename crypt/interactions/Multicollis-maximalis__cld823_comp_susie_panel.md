# Corpse Interaction Profile — `Multicollis-maximalis__cld823_comp_susie_panel` (`P-191` `Comp-SuSiE`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld823_comp_susie_panel/TOMB.md`](../../remnants/Multicollis-maximalis__cld823_comp_susie_panel/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`556.2 KB` track dir / `HEAD b271c58`, `FAST_KILL_SUBTRACK` at `v0.05` — **[DEP: `P-191 TRACK_LOCAL_CODE` in `PRIMITIVES_REGISTRY.md`]**)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`35m10s` pure-Go `go_probe/`, `7/7` tests PASS; `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **`crumblr-SuSiE` (2025) Dominates Reference-Anchored DM IBSS (`L04`/`L06`):** On `MAGE` (`36` `chr21/22` loci, `730` clean / `637` `GEUVADIS`-disjoint donors), `crumblr-SuSiE` beat `Comp-SuSiE` (`+2.348 vs +1.676` 5-fold MNLL; `4/9 vs 2/9` `GEUVADIS`; `3/116 vs 0/91 <= 50 bp` splice proximity). On `Tahoe-100M` (`679` `DEV` wells × `50` cell lines), $O(1/K) \approx 2\%$ CLR-closure decay let `crumblr-SuSiE` reach **`+8564.09` MNLL** with **`2.2%` semi-synthetic ghosts** in `<10s`, crushing `Comp-SuSiE` (`+8001.78`, **`96.1%` ghosts** from scalar $A_0$ + isotropic $I_{49}$ under treatment overdispersion).
  - **`LeafCutter-RankINT` Destruction (`L01`) & `CHyMErA` Starvation (`L05`):** Rank-INT collapsed multinomial fit to **`-20.037`** (`MAGE`) and **`-15126.65`** (`Tahoe`); `CHyMErA-seq` (`146` `DEV` guides, `p50=44` nuclei) returned **`0` CSs across all 5 methods** (`Comp-SuSiE_beta_corr = -0.118`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld823s1_tahoe_survival_deconfound`](Multicollis-maximalis__cld823s1_tahoe_survival_deconfound.md) | Direct child track testing whether `cld823`'s `Tahoe-100M` well-level survival slopes (`MOA:Protein synthesis inhibitor` `37` neg / `0` pos lines) calibrate external drug sensitivity — cleanly falsified at Stage 1 on `24h` pre-death timing & `r = 0.293` noise. | `[VERIFIED]` |
| [`09_scalefree_me`](Multicollis-maximalis__09_scalefree_me.md) & [`cld108_dms_floor_epistasis`](Multicollis-maximalis__cld108_dms_floor_epistasis.md) | `LeafCutter-RankINT`'s `-20.037` / `-15126.65` MNLL collapse extends [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md) from QTL/DMS variance-QTL mirages (`FWER = 1.0`) to multinomial count likelihoods: Rank-INT breaks simplex count variance structure. | `[VERIFIED]` |
| [`cld66_scp_mnar_factors`](Multicollis-maximalis__cld66_scp_mnar_factors.md) (`P-65`) | Like `cld66`'s `TRACK_LOCAL_CODE` warning, `cld823` leaves `P-191` referenced under `workspaces/cld823_comp_susie_panel/go_probe/` in `PRIMITIVES_REGISTRY.md`; clean up or archive registry link before deleting workspace directory. | `[VERIFIED]` |
