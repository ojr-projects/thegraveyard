# Corpse Interaction Profile — `weft-ribo` (`WEFT-Ribo`)

- **Source Tomb:** [`tombs/weft-ribo/TOMB.md`](../../tombs/weft-ribo/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`244 KB` scaffold / `HEAD 310ede8`, `PARKED_CONSOLIDATED` `2026-12-02`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Illustrated:** [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Record:**
  - Zero `CP0`/`CP1` scripts executed. Parked (`2026-12-02`) because: (1) downstream `+12..+35 nt` entry-helicase hairpins suffer `±2–5 nt` jitter (`weft-microbe` `3A` kill); (2) within-transcript ribosome queueing ACF triggers spatial `N_eff` collapse (`weft-microbe` `3B` `N_dev = 201`); (3) dense competition from `choros`, `iXnos`, `RiboMIMO`, and `Riboformer` (2024).
  - **Lineage Resolution (`[VERIFIED]`):** Its rigid upstream core (`-6..0` PTC/exit-tunnel codons, dropping `+12..+36 nt` downstream per `weft-hillclimb triage`) became `05_weft_ribo` → [`RiboTriad`](RiboTriad.md) (`AUDIT 3` `30/30` primary pass on yeast `GSE89704` `VAULT_FINAL`, later `CONFIRMATORY_PARKED` post-`AUDIT 4` after human chronic KO Order-3 dissolved). Neural residual auditing (`choros`/`iXnos`/`Riboformer`) moved to `weft-audit`.
- **Salvaged Designs:** `Track U3` orthogonal Amari split ($\operatorname{KL}_{\text{codon}} = \operatorname{KL}_{\text{AA}} + \operatorname{KL}_{\text{syn}\mid\text{AA}}$) and the `27/28/29/30 nt` read-length-shift **Artifact Guillotine**.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-microbe`](weft-microbe.md) | `weft-microbe` `3A` (`Rend-seq` jitter) + `3B` (`ΔTE_NusA` ACF `N_dev = 201`) killed `weft-ribo`'s downstream `+12..+36 nt` premise pre-execution. | `[VERIFIED]` |
| [`weft-hillclimb__triage_graveyard`](weft-hillclimb__triage_graveyard.md) | Triage kill #8 (`05_weft_ribo` `+12..+36` drop) locked downstream off and unlocked `-6..0` codon success in `RiboTriad`. | `[VERIFIED]` |
| [`weft-audit`](weft-audit.md) | Absorbed `choros` / `iXnos` / `Riboformer` residual auditing into Habitat #6. | `[VERIFIED]` |
| [`MonoPep`](MonoPep.md) | `Track U3` (`6`-class vs `20`-AA) and `Z_20 -> {0,1}` charge-erasure prevention mirror `MonoPep`'s `Hs_DPP4` mixed-scale lessons (`L06`). | `[VERIFIED]` |
