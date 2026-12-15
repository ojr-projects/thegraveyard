# Corpse Interaction Profile — `Multicollis-maximalis__cld823s1_tahoe_survival_deconfound` (`Tahoe-100M` Stage 1)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld823s1_tahoe_survival_deconfound/TOMB.md`](../../remnants/Multicollis-maximalis__cld823s1_tahoe_survival_deconfound/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`480.3 KB` track dir / `HEAD b271c58`, `FAST_KILL_SUBTRACK` Stage 1 Hard-Gate)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`23.91 s` pure-Go `go_stage1/`, `5/5` tests PASS; `VAL_DEV`/`VAULT_FINAL` & Stage-2 scRNA shards 100% untouched):**
  - **Plate-Depth Bias Fixed, Drug Potency Weak, Line Interaction Zero (`L03`/`L05`):** Removed `r = 0.998` `log2(WellTotal)` plate confounding (`M1 0.008 / M2 0.219`). Coarse drug-level potency correlated at **`r = 0.555`** (`PRISM 24Q2`), **but per-(drug, cell-line) interaction failed**: `PRISM 24Q2` (`135` active drugs) **`r_int = 0.019 [-0.026, +0.069]`**, `rho_d = 0.016`; `Strict 6-Plate DEV-DMSO` `r_int = -0.006`; `PRISM 19Q4` `0.068`; `GDSC2` `0.245 (<0.25)`, `rho_d = 0.231 (<0.30)`.
  - **Driver & Replicate Collapse:** Canonical `5 uM` controls failed (`EGFR|Gefitinib` `M2 AUROC = 0.543` vs `PRISM 0.931`; `BRAF|Encorafenib` `0.447` vs `0.741`); `plate6 vs plate14` exact replicates hit **`median_drug_r = 0.293`** (`24h` captures pre-death `G1` arrest rather than `72–120h` killing); village-vs-monoculture `Tahoe−GDSC` vs `PRISM−GDSC` `r_int = 0.042` (`NO_VIABLE_SPINOFF`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld823_comp_susie_panel`](Multicollis-maximalis__cld823_comp_susie_panel.md) | Parent track whose `Tahoe-100M` `MOA:Protein synthesis inhibitor` `37`-line depletion motivated `cld823s1`; `cld823s1` proved those extreme drug-level shifts (`r=0.555`) do NOT generalize to calibrated per-line survival (`r_int = 0.019`). | `[VERIFIED]` |
| [`weft-audit`](weft-audit.md) (`HARPE` endogenous crosswalk) & [`cld17_splicedrug_ortho_demix`](Multicollis-maximalis__cld17_splicedrug_ortho_demix.md) | Textbook [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md) / `M4-pre` assay-time mismatch: just as plasmid `HARPE` failed chr8 transfer (`r=-0.062`), a **`24h` scRNA perturbation atlas** (`< 1` cell division) cannot stand in for `72–120h` `GDSC`/`PRISM` cytotoxic survival. | `[VERIFIED]` |
| [`cld721_p79_metabolome_geom`](Multicollis-maximalis__cld721_p79_metabolome_geom.md) | Should survivorship calibration ever run on `>= 72h` pooled screens (`Sci-Plex 72h`, `Day 6–8` CRISPRi), pair `go_stage1`'s `M2_ResistantAnchor` + `2D`-CV orthogonalization with `plate`-depth stratification and **`r = 0.293`-style exact replicate noise ceilings** on Day 0. | `[SYNTHESIS — UNTESTED]` |
