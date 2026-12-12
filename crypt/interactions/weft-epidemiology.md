# Corpse Interaction Profile — `weft-epidemiology`

- **Source Tomb:** [`tombs/weft-epidemiology/TOMB.md`](../../tombs/weft-epidemiology/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`1.88 MB` local / `HEAD 4b6644c`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings:**
  - Tobit-LMM + `K_LRO` + per-shape Cholesky + `HC3` + `eff_clades` + `top2_clade_var_frac` failed `Gate 1`: `GISP` `M = 500` raw FWER = **`0.538`** (vs post-quarantine `0.000`); **`oracle2_iid_perm = 0.2286 <= 0.50`**; only **`7 / 100`** neutral *M. tuberculosis* panels existed because WHO AMR resistance loci span **`> 80%`** of the genome within `±100 kb`.
  - Clonal blocking & drug censoring aborted `0/5` GISP and `4/7` *M. tb* traits, leaving **`0 / 3`** Gate-3 biological controls usable (`Rv0678 × mmpL5` `eff_clades = 0.483–0.488`, `floor = 0.95–1.00`; `eis × KAN` `n_11 = 2`).
- **Salvaged Primitives:** `eff_clades`, `top2_clade_var_frac`, `oracle2_iid_perm`, and genome-wide LD-reach depletion check (`> 80%` span audit).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`chromatin-repair`](chromatin-repair.md) | Both proved **cluster-blocked splitting kills effective sample size (`L05`)**: `eff_clades = 0.483` (*M. tb*) mirrors `N_eff = 7.12` donors (`SBS13 vs SBS2`). | `[VERIFIED]` |
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | `Rv0678 × mmpL5` suffered `floor = 0.95–1.00` censoring — the exact extreme regime of `07_twinpeaks`'s `89%` asymmetric floor trap (`L01`). | `[VERIFIED]` |
| [`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md) | Directly anchors kill rule `XH5` (do not reopen clonal/MIC bacterial GWAS epistasis tracks without non-clonal recombination rates). | `[VERIFIED]` |
