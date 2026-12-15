# Corpse Interaction Profile — `Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc` (`GSE130711` `sn-m3C-seq`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc/TOMB.md`](../../remnants/Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`3.53 MB` track dir / `HEAD b271c58`, `FAST_KILL_SUBTRACK` at `v0.2`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`2,087` `DEV` PFC nuclei / `12.72 GB` binary shards; `VAL_DEV`/`VAULT_FINAL` 100% sealed; `P-193` saved in `kernels/go/p193_caliper_deatten/`):**
  - **Coverage × Contact MNAR & Shot-Noise De-Attenuation (`L02`):** Exposed `median r = 0.3980` (`mean 0.3798`) within-cell coupling between `log1p(CG_cov)` and `log1p(contact_degree)`. Tight 1:1 4D caliper `E2_Pair_012` (`P-193`, cutting `MeanInvCovDiff ~210×` and `LogVarRatio ~7.4×`) + hat-matrix DoF de-attenuation (`Delta_Corr_Bio`) collapsed `v0.1`'s provisional `25 kb Loop mCG` (`+3.65 Z -> -0.94 Z`, `HighCov = -0.77 Z`) completely (`LowCov` artifact).
  - **Smoking-Gun Chimeric Bisulfite Non-Conversion Mirage (`L03`):** Neuron `25 kb Loop mCH` collapsed to `+0.85 Z` (`p = 0.406`) under `E2_Pair_012`, **while `Glia` negative controls (near-zero biological `mCH`, `0.6–1.0%`) exploded to `Bio = +3.10 Z, Corr = +4.26 Z (p = 0.0099)`, and even `Glia` non-loop `O/E <= 1.0` background hit `+2.61 / +2.20 Z`!** Cause: an incompletely converted chimeric 3C fragment bridging `(A, B)` deposits unconverted cytosines simultaneously at both endpoints (`NO_VIABLE_SPINOFF` on bisulfite `3C`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld834_witness_concatemer_panel`](Multicollis-maximalis__cld834_witness_concatemer_panel.md) | Parent concatemer track whose `HiPore-C` `88.2%` `k_W==0` pruned contact counting and spun off `cld834s1`; Phase 0 caught `HiPore-C GSE202539` `5mC` is `chr8`-only and pivoted cleanly to `sn-m3C-seq`. | `[VERIFIED]` |
| [`syn115_119_psi_recoding_adar`](Multicollis-maximalis__syn115_119_psi_recoding_adar.md) & [`eccdna_investigation`](eccdna_investigation.md) | Twin single-molecule chemical/short-read bisulfite trap ([`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md)): just as short-read `Ψ` anchors at Alu margins (`syn119`) and chimeric 3C bisulfite fragments fake correlated `mCH` in Glia (`cld834s1`), true cis `3D × 5mC` requires **native unamplified ONT `HiPore-C` + `P-193` `Caliper-DeAtten`**. | `[SYNTHESIS — UNTESTED]` |
| [`02_weft_fiber`](weft-hillclimb__02_weft_fiber.md) & [`cld66_scp_mnar_factors`](Multicollis-maximalis__cld66_scp_mnar_factors.md) | `P-193` (`PRIM-22`, `kernels/go/p193_caliper_deatten/`) supplies a general pure-Go **4D Caliper + Hat-Matrix Shot-Noise De-Attenuator + Synchronized Cell-Rank Pair-Flip Null** for any single-cell coverage-coupled correlation audit. | `[VERIFIED]` |
