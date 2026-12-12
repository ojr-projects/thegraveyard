# Corpse Interaction Profile — `weft-scalefree` (`WEFT-ScaleFree` Unified `v0.8`)

- **Source Tomb:** [`tombs/weft-scalefree/TOMB.md`](../../tombs/weft-scalefree/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`8.30 MB` local / `HEAD 76ab3b0`, `PARKED_ARCHIVED` `v0.8`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Confirmatory & Post-`AUDIT 3` Findings (`b831fb5` / `0edd535`):**
  - Confirmatory pipeline went **`5/7` on `VAL_DEV`** (`F4 APOBEC3A` `SBS13 2/4`, `F7 PSERM` `+0.00472 < 0.006` retired) and **`3/5` on `VAULT_FINAL`** (`F3 Wong` `N=969..998` calibration PASS, `F6 Omicron ACE2` `perm_min_p=0.96813` PASS, `F5 CR9114` PASS yet `SIM-k2 0.97482` tied `MoCHI-3S 0.97500` across all splits; `F1 BCWGA` `ACM=1, WEFT_ANOVA_raw=9 < 30` FAIL; `F2 HARPE` `2/7` matched interior pairs FAIL).
  - **`U-S34` Wall 1 (`Binary3WayConjointProjector`):** Marginal 8-cell parity dominance averages over $2^{L-3}$ backgrounds, tests $\binom{L}{3}$ per-triad links rather than one global link, and misses $|\delta| < a/2$. Thus *"95–100% of comparator calls are curvature artifacts"* was refuted (`MoCHI-2S` calls `11.04 Å` & `SIM-k3` `12.34 Å` vs background `16.76 Å` on `4FQI.pdb`).
  - **`U-S37` `eqFP` Sub-Replicate Collapse (`v0.8`):** `trial1` `[F143S, A174L, Y197R]` (`t_dr = 10.45, gap = 0.00657`) died under `floor=0.25` clamping (`p = 0.4545`), `log10(blue)` (`0/286`), and biological **`trial2` (`0/286`, `gap_dr = -0.00172, p = 1.0`)**.
  - **`U-S33` Differential Missingness (`Omicron`):** `CB6` (`50.4%`), `CoV555` (`60.6%`), `REGN10987` (`72.3%` missing) fabricated `[G446S, Q493R, G496S]` (`p = 0.026` → `t = 0.0, p = 1.0` under uniform floor/drop).
  - **Two-Salt Intersection Trap:** Intersecting `01` & `04` salts crushed `Wong VAULT_FINAL` to **`6.25%` (`N ~ 969`)** and `HARPE` to `22,495` rows (`vs 274,482 DEV`).
- **Salvaged Primitives:** Exact `K=6,660` `4×4` strict additive cones + C/OpenMP PAVA (`conjoint.py`), DR-AIPW Amari entropy balancing (`entropy_balance_weights`), Pythagorean CMI `5`-regime (`skeleton.py`), atomic `O_CREAT|O_EXCL` `vault_guard.py`, `GOVERNANCE_LESSONS_WEFT_SCALEFREE.md` `Option 1`, and `v08` adversarial suites.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | **Direct Ancestor → Descendant:** `weft-scalefree`'s Wall 2 (Rank-1 `SIM` `CR9114` tie with `MoCHI-3S`; `eqFP` `0.6223` vs `0.9559`) literally spawned `07_twinpeaks` Rank-2, which then proved `LANTERN-RBF`/`Jenga_AnisoGP` already sweep combinatorial DMS (`L04`). | `[VERIFIED]` |
| [`MonoPep`](MonoPep.md) + [`weft-audit`](weft-audit.md) | Combines with `MonoPep` (`Theorem G7b`), `07_twinpeaks` (`89%` floor null), and `weft-audit` (`Floor 1A`) in **[`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)**, adding `v08` biological-replicate noise ceilings ($R^2_{\text{rep}}$) & differential-missingness sweeps! | `[SYNTHESIS — UNTESTED]` |
| [`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md) | `weft-scalefree` `F7` excluded `PSERM Rep 1` jackpots (`U-S10`), yet `Rep 2` alone still missed `+0.006` (`+0.00472`, `N = 2,523`). | `[VERIFIED]` |
| [`weft-epidemiology`](weft-epidemiology.md) & [`weft-microbe`](weft-microbe.md) | `F1 BCWGA` (`SIM-k1 R² = 0.0424` vs `Psph 0.394`) showed cross-phylum applicability shift mirrors bacterial GWAS LD cliffs (`weft-epidemiology`). | `[VERIFIED]` |
