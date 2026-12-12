# Corpse Interaction Profile — `weft-hillclimb__02_weft_fiber` (`WEFT-Fiber`)

- **Source Remnant:** [`remnants/weft-hillclimb__02_weft_fiber/TOMB.md`](../../remnants/weft-hillclimb__02_weft_fiber/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`1.08 MB` track dir / `HEAD a886e64`, `PARKED_SUBTRACK` `v0.2`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`PRJNA1203351` `DAF-seq`, `VAULT_FINAL` 100% sealed):**
  - Engineered exact `u64` bitplane `AND+POPCNT` scanner (`bitplane_popcnt.c`, **`2.43 ms`** for `19,600` triplets at $N = 10,000$), safeguarded cubic Newton-bisection $2^3$ IPF, exact tilted conditional Fisher (to $10^{-289}$), and fixed-width external-flank binning (`compute_flank_strata`).
  - Proved exact Alternating-Sign Nucleosome Theorem ($k=2,3,4$ $\pm 2.39790$, `err <= 8.88e-16`) and **Sliding-Nucleosome Leakage Theorem** ($\theta_{123}$ flips $-0.2747 \to +0.0417 \to +0.1662$ across `50 → 90 → 160 bp`; outer-flank cavity trap `+0.72 k_B T / 69% FPR`).
  - Killed on `DEV` by PCR dedup collapse: `K562_C2` collapsed `5,027 → 976` unique reads (`DEV N_uniq = 242–1,388`), starving 4k-triplet scans (`MDE_80% = 1.14–1.78 k_B T`) down to **`1`** 3-way survivor (`GM12878 NAPA`, `p_two = 7.34e-6`, `theta_cmle = +1.0742`) plus `3` pairwise `dd2` hits (`WASF1 p=3.34e-11`, `NAPA p=8.34e-6`), while facing `200 bp` nucleosome phase waves (`ACF = -0.97, +0.96, -0.94`) and crowded 2025–2026 `DAF-seq`/CRE papers.
- **Salvaged Primitives:** `bitplane_popcnt.c` (`2.43 ms` `u64` POPCNT), `compute_flank_strata(method="fixed_width")` (avoids equal-quantile valley-straddling), tilted Fisher, and Sliding-Nucleosome Leakage Theorem.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-qec`](weft-qec.md) | **Direct Code Inheritance (`L06`):** `weft-qec` directly inherited `02_weft_fiber`'s `bitplane_popcnt.c`, cubic $2^3$ IPF, and fixed-width external-flank stratification (converting equal quantiles → `CANONICAL_ACT_EDGES`). | `[VERIFIED]` |
| [`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md) + [`weft-microbe`](weft-microbe.md) | **`S04` Core Trio:** Combining `02_weft_fiber`'s `u64 POPCNT` + fixed-width $\bar m_r$ stratification with `weft-qec` `{0,1,leaked}` `2×3³` IPF, `weft-microbe`'s cubic G-drift offset, and `10_weft_dupguard`'s $L_{\text{eff}} D_{\text{KL}}/\ln N$ openness guard on **unamplified `ONT-SMF` (`E-MTAB-14663`)** solves PCR collapse ([`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)). | `[SYNTHESIS — UNTESTED]` |
| [`07_weft_radon`](weft-hillclimb__07_weft_radon.md) | `02_weft_fiber`'s `200 bp` array wave (`-0.97, +0.96, -0.94`) + equal-quantile valley-straddling confirm `T07-S1/S3`'s latent-state mixture hazard (`L02`). | `[VERIFIED]` |
| [`weft-hillclimb__triage_graveyard`](weft-hillclimb__triage_graveyard.md) | Paired directly with Kill #6 (`30–100×` genome-wide `Fiber-seq` `𝔼[n_111] ≈ 0.5–1.6`), proving deep **unamplified `ONT-SMF`** is the minimum viable data floor. | `[VERIFIED]` |
