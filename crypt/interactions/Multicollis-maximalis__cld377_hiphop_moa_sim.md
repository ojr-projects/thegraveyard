# Corpse Interaction Profile — `Multicollis-maximalis__cld377_hiphop_moa_sim` (`P-02` × Yeast `HIPHOP`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld377_hiphop_moa_sim/TOMB.md`](../../remnants/Multicollis-maximalis__cld377_hiphop_moa_sim/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`16 KB` track dir / `HEAD d6df403`, `PHASE_0_KILL`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Illustrated:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md), [`L08`](../MEDITATIONS.md).
- **Exact Findings (`0` data downloaded, `2026-12-13`):**
  - **Data Friction & Platform Mismatch:** UBC HIPHOP and `MOSAIC` portals are dead; `E-MTAB-2391` holds `~9.55 GB` raw Affymetrix TAG4 `.CEL` files with zero `FD-score` matrices; Hoepfner Dryad (`1.47 GB`) is CLI-gated (`401`/`403`); TAG4 microarrays yield continuous zero-centered log2 ratios rather than floored Bar-seq counts.
  - **Scooped & Rank-$r$ Mismatch (`L06`/`L08`):** `Barazandeh 2022` already merged `Lee ↔ Hoepfner` (`5,894 × 6,081`), while `Hoepfner`, `Lee`, `Piotrowski`, `BEAN-counter`, `GIT`, `CG-TARGET`, and `BIONIC` normalize MDR hubs (`PDR5`/`SNQ2`/`YOR1`) using multi-factor SVD / trimmed z-scoring (not a 1D `P-02` link). Drops **`P-02` to `0 / 4`**.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`10_scalefree_sga`](Multicollis-maximalis__10_scalefree_sga.md) & [`cld108`](Multicollis-maximalis__cld108_dms_floor_epistasis.md) | `cld377` closes the `P-02` (`PRIM-17`) chapter at **`0 / 4`**: yeast `HIPHOP` TAG4 matrices lack zero-inflated floors (`L08`), and promiscuous MDR hubs form a rank-$r$ subspace rather than a 1D monotone link (`L06`). | `[VERIFIED]` |
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) (`v1` `G1`) | Confirms [`v1_lineage_log`](../../remnants/Multicollis-maximalis__triage_graveyard/TOMB.md)'s fast-kill rule: checking live mirror HTTP codes and platform chemistry (`TAG4` vs Bar-seq) saves multi-GB wasted downloads. *(Scouted untouched 2026 Bar-seq/CRISPR datasets: `Dutta 2026`, `Coulombe-Huntington Jan 2026`.)* | `[VERIFIED]` |
