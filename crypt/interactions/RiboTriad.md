# Corpse Interaction Profile — `RiboTriad` (`WEFT-Ribo` / `05_weft_ribo` → `v1.0`)

- **Source Tomb:** [`tombs/RiboTriad/TOMB.md`](../../tombs/RiboTriad/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`1.44 GB` repo / `HEAD 0daa659`, `CONFIRMATORY_PARKED` post-`AUDIT 4`, `2026-12-14`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Illustrated / Sharpened:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L07`](../MEDITATIONS.md).
- **Exact Outcome (`AUDIT 4` `6 [BLOCKING], 5 [WORDING]`):**
  - **What Survived:** Frozen `v0.6` yeast acute `eIF5Ad` degron (`GSE89704` `VAULT_FINAL` `1,264` primary / `1,234` AA7 ORFs: `30/30` primary claims PASS, Pooled `+1,429.47`, `17.2` Order-3 nats/1k) and `v1.0` `GSE115162` `3-AT` Order-1 His control (`o1 = +8,972.54`, `(0):CAT 15.62x`, `AUROC=1.0`); `GSE91064` 5PSeq (`hyp2-3 o3 = +19.19` = `1.07` nats/1k).
  - **What Dissolved:** (1) Chronic 7-day human `EIF5A`/`DOHH` KO (`GSE132007`) collapsed Order-3 **~20×** (`0.84`/`0.45` nats/1k, below intra-guide `EIF5A_g1 vs g2` `+97.55` & `3-AT` `1.39` — only Order-2 holds); (2) apparent yeast↔human tripeptide conservation (`0.365/0.336`) dissolved to **`+0.06 / -0.06`** once `window × slot × residue` and `window × pair` replaced shared `slot × residue` (`A4-S2` — true conserved signal sits at `(-3,-2,-1)` & `(-2,-1)` E–P pair); (3) `EIF5A vs DOHH rho = 0.9331` collapsed to `0.47–0.67` on disjoint `NT` libraries (`A4-S4`); (4) subset-restricted 20-AA bijection (`A4-S1`, `9.999e-5 -> 0.004/0.009`); (5) asymmetric comparator tuning (`A4-S6` + `v0.6` trailing `MLP_3seed -500.97` nats).
- **Salvaged Kernels:** **`PRIM-20`** (`P-21` conditional-binomial `O1 + Dense21 + Tri2_min1` + 5-term absolute start/stop basis + `19,456 -> 15,892` GENCODE v47 sequence-only paralog clustering).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-ribo`](weft-ribo.md) | **Direct Descendant (`weft-ribo -> 05_weft_ribo -> RiboTriad`):** Pruning `+12..+35 nt` unlocked yeast `eIF5Ad` `v0.6` (`17.2` nats/1k), yet `RiboTriad` still hit the chronic human `20×` cliff and overlapping-window `A4-S2` leakage (`L01`/`L05`). | `[VERIFIED]` |
| [`MonoPep`](MonoPep.md) | `RiboTriad` `A4-S2` (`window × slot × residue` leakage `0.365 → +0.06`) is the discrete sequence-window analogue of `MonoPep`'s `Theorem G7b` marginal residualization leakage (`L01`). | `[VERIFIED]` |
| [`cld319`](Multicollis-maximalis__cld319_bridge_rna_epistasis.md) & [`weft-scalefree`](weft-scalefree.md) | Sequence-only `Rule A (28-bp) + Rule B (0.20 AA7)` paralog clustering (`PRIM-20`) + `A4-S4` disjoint control rule generalize cleanly to any multi-cohort CRISPR/DMS benchmark (`S07`). | `[SYNTHESIS — UNTESTED]` |
