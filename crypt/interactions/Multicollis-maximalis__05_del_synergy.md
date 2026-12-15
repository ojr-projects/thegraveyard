# Corpse Interaction Profile — `Multicollis-maximalis__05_del_synergy` (`PORT_DEL_SYNERGY`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__05_del_synergy/TOMB.md`](../../remnants/Multicollis-maximalis__05_del_synergy/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`31.3 KB` track dir / `HEAD b271c58`, `PRE_EXEC_KILL` Phase 0)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`0` outcomes touched, `0` multi-GB Parquets downloaded, `2026-12-15`):**
  - **Incumbent Saturation & Cycle-1 Debiaser Repeat (`L04`):** `deldenoiser` (2020) already solves $2^C$ full+truncated dispersed-Poisson decomposition; `DELi` (2026) & `Faver 2019` standardize binomial $z$-scores; `DEL-Compose` (2024) & `KinDEL` (*ICML* 2025) hit off-DNA `ρ = 0.766` (`MAPK14`) / `0.509` (`DDR1`) vs raw/Poisson (`0.353/0.166`, `0.355/0.441`).
  - **3-Cycle `AB` Truncation Degeneracy (`L03`):** `reacted_{a,b,c}.csv` proved `KinDEL` is a `3`-cycle library (`377 × 1,127 × 190 = 80.73M` compounds), not `2`-cycle. Failed cycle-3 coupling produces truncated `AB` side-products across all `190 C_k` tags, mimicking `XD1` synergy and violating `XD2` cancellation, while `{target}_1M.parquet` selects top-1M independently per target (`ddr1_1M != mapk14_1M`).
  - **`M4-pre` Off-DNA Power Cliff (`L05`):** Only `n = 33` (`MAPK14`) and `n = 49` (`DDR1`) per-target off-DNA validation compounds exist (`~11–16`/vault, `0` paired $K_d$). Salvaged leads (`OPEN_OPPORTUNITY`): `CA-DEL` (`arXiv:2605.07439`, `12,408` ChEMBL $K_i$ + SMINA poses) & `KinDEL` `3.89 GB` poses + `BCA` (`RICH_RESIDUAL`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`idv2_01_hdx_ex2`](Multicollis-maximalis__idv2_01_hdx_ex2.md) & [`cld377_hiphop_moa_sim`](Multicollis-maximalis__cld377_hiphop_moa_sim.md) | Clean Phase-0 Post-Harvest Sense-Check kill: checking `KinDEL` `reacted_{a,b,c}.csv` schema (`3`-cycle vs `2`-cycle) + `n=33/49` off-DNA tables avoided downloading `~24 GB` `.parquet` files into an already-solved corner (`L04`/`L05`). | `[VERIFIED]` |
| [`cld17_splicedrug_ortho_demix`](Multicollis-maximalis__cld17_splicedrug_ortho_demix.md) & [`cld844_pmhub_plant_metabolome`](Multicollis-maximalis__cld844_pmhub_plant_metabolome.md) | Chemical-side-product / adduct mixture parallel: just as failed cycle-3 `AB` intermediates inflate disynthon tags across `190` barcodes in `DEL`, unglycosylated vs glycosylated/acylated isomers leak core chemistry unless modeled explicitly via reaction/fragment composition (`L03`). | `[SYNTHESIS — UNTESTED]` |
