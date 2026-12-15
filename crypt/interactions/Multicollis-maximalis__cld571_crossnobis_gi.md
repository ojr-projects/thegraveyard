# Corpse Interaction Profile — `Multicollis-maximalis__cld571_crossnobis_gi` (`P-79` × `Perturb-seq`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld571_crossnobis_gi/TOMB.md`](../../remnants/Multicollis-maximalis__cld571_crossnobis_gi/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`17 KB` track dir / `HEAD d6df403`, `PRE_EXEC_KILL`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Illustrated:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`0 GB` downloaded, `2026-12-13`):**
  - **Heavy Incumbent Saturation (`L04`):** `EFAAR` (Celik 2024), `OCCAM` (Bendidi Nov 2026: `PCA+TVN = 44.67%` vs 90M-param `OCCAM = 46.15%`, ~1.5-pt gap), `scPerturb` (`E-distance`), and `Shesha` (Raju Apr 2026) already cover `K562_gwps`, `RPE1`, `K562_essential`, and `Norman 2019`.
  - **Algebraic & Design Traps (`L06`):** Raw `Crossnobis` suffers **null-vs-null distance inversion** (assigns `0` to pairs of weak/no-effect genes ahead of uneven-knockdown `CORUM` pairs `||μ||²_{Σ⁻¹} > 0`); disjoint perturbation cells (`E[ε_i^T ε_j] = 0`) eliminate cross-partition bias cancellation; Replogle uses mostly `1` dual-sgRNA per gene (`n=104` multi-guide); and `K562 ↔ RPE1` share named gene coordinates (`Q = I` trivial comparator).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld721_p79_metabolome_geom`](Multicollis-maximalis__cld721_p79_metabolome_geom.md) | Twin `P-79` post-mortems: `cld571` caught Perturb-seq's `1.5`-pt `PCA+TVN` ceiling + null-vs-null inversion pre-download (`Q=I`), while `cld721` tested non-aligned `Q≠I` metabolomes and still lost to `rCCA` / `E-distance`. | `[VERIFIED]` |
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) (`QEC-08`/`Relay-BP`) | `K562 ↔ RPE1` `Q = I` coordinate identity confirms [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md): orthogonal Procrustes transfer (`Procrustes–Bures`) cannot beat identity/ridge transfer when feature spaces are already aligned. | `[VERIFIED]` |
