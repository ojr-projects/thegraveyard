# TOMB — `weft-scalefree` (Unified `04 + 01 + 06 + WEFT v1`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-scalefree` (`git@github.com:ojr-projects/weft-scalefree.git`) |
| **Local Path** | `/home/oliver/code/weft-scalefree` |
| **Compacted `HEAD` SHA** | `76ab3b01e11971b36838a264b8fcb6a4fe577b9f` (`2026-12-10T00:00:32+00:00`) |
| **Confirmatory Freeze / Park Dates** | Confirmatory ledger closed `b831fb5`; Exploratory `Pre-M1` audit `5210533` (`U-S32..S40`), `v0.8` `0edd535`, **Parked/Archived at `v0.8`** (`2026-12-08/10`) |
| **Kill Category** | `PARKED_ARCHIVED` (Superseded flagship merge; confirmatory `all_primary_pass = False`, post-`AUDIT 3` claims withdrawn in `v0.8` -> absorbed into `07_twinpeaks`) |
| **Vault / Split Status** | **`VAL_DEV` CONSUMED** (`VAL_DEV_OPENED.lock`) & **`VAULT_FINAL` CONSUMED** (`VAULT_FINAL_OPENED.lock` + `VAULT_FINAL_F1_RERUN_OPENED.lock`); Pool B systems untouched |
| **Source Footprint** | `8,700,265` bytes (~`8.30 MB`) |
| **Tomb Archive Footprint** | `tombs/weft-scalefree/TOMB.md` + `AUDIT_STATE.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Unified Architecture (`src/weft_scalefree/`)
Merged `WEFT v1` Layer-0 discrete Amari/IPF with three `AUDIT 1`-cleared pillars (`04_weft_scalefree`, `01_weft_skeleton`, `06_weft_protdd`):
1. **Conjoint Cones & LD-Balancing (`conjoint.py`, `_acm_pava_{4x4,3way}.c`):**
   - Exact **`K = 6,660`** strict additive order cones on `4×4` + `8/12/37-var` Scott LPs + C/OpenMP Chan/Welford PAVA (`ACM4x4Projector`, `ACM3WayProjector`).
   - Exact `2^3` binary marginal conjoint (`4-var` additive / `7-var` pairwise, 56-face `Binary3WayConjointProjector` testing even-parity sorted cell means vs odd-parity sorted cell means).
   - **Doubly-Robust (AIPW) WEFT Entropy Balancing (`entropy_balance_weights`):** Convex dual Amari I-projection (`D @ lam + 0.5 * ridge * ||lam||^2`, weight cap `max(0.15, 5/n)`) matching confounder means across cells.
2. **Skeleton 5-Regime & `WEFT-Secant` (`skeleton.py`, `layer0_ipf.py`):**
   - Pythagorean CMI decomposition $I(i; j \mid k) = \Delta_{ij \mid k}^{(2)} + D_3$, `BASIS_CHAIN_3WAY` (27-dim chain subspace), Rank-$K$ KL-NTF `WEFT-Secant`, conditional-binomial `dd`.
3. **Sequential Single-Index Model (`sim_ho.py`, `incumbents.py`):**
   - `fit_oof_sim` (I-spline monotone $g(\eta)$) + `run_ge_weft`, benchmarked OOF against `MoCHI-2S`, `MoCHI-3S Joint`, and `vcregression` (`fwht`).

### Confirmatory Funnels (`E1..E7`)
Conjugate `all_primary_pass` across **`7` families** (`F1 Arm-1B`, `F2 HARPE`, `F3 Wong`, `F4 APOBEC3A`, `F5 CR9114`, `F6 Omicron ACE2`, `F7 PSERM`), moving `DEV -> AUDIT 1 -> VAL_DEV -> AUDIT 2 -> VAULT_FINAL -> AUDIT 3`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Strict Two-Salt Intersection Bug (`F2 HARPE`, `F3 Wong`):** Intersecting Track `01` and Track `04` salts compressed `Wong` `VAULT_FINAL` to **`6.25%` (`N ~ 969–998`)** and `HARPE` `VAULT_FINAL` to **`22,495` rows** (`vs 274,482 DEV`).
- **Remaining 5 Families:** `F1` (`Psph DEV` `15k/20k` → `DC3000 VAL_DEV` → `B. cereus BCWGA VAULT_FINAL`), `F4` (`PCAWG APOBEC3A` odd `DEV` / even+X `VAL_DEV` / `validation/` retired), `F5` (`CR9114` `N=65,536`, `bucket % 4`), `F6` (`Omicron BA.1 ACE2`, `N=32,768`), `F7` (`PSERM` `Rep 2` only — `Rep 1` excluded for jackpots).
- **Mandatory Vault Guards (`vault_guard.py`):** `O_CREAT | O_EXCL | O_NOFOLLOW` atomic locks, clean-tree git check, exact runtime module SHA256 check, env-var override block, `HARPE` `+17/+35` junction vs `+18..+34` interior audit (`weft-audit Steer 31`).
- **Pool B Left Untouched:** `CR6261`, `FAS` exon 6, *Azoarcus*, `GRB2-SH3`, `PSD95-PDZ3`, `GB1`/`TrpB`, *Yeast tRNA*.

---

## 4. Decompression Blueprint & The Two Mathematical Walls

Why post-`AUDIT 3` claims (`v0.5–v0.7`) collapsed in `Pre-M1` (`5210533`, `U-S32..S40`) and `v0.8`:
1. **Wall 1 — Marginal 8-Cell Parity Dominance Trap (`Binary3WayConjointProjector`, `U-S34`):**
   - Expecting $g$ over $2^{L-3}$ genetic backgrounds does NOT preserve whole-landscape monotonicity (`E[g(η)]` ≠ `g(E[η])`).
   - Testing `t=0` per triad allows $\binom{L}{3}$ separate warps (never tests *one* global link $g$).
   - Requires $|\delta| > a/2$ (`>50%` of main effect!) to reject; thus *"95–100% of comparators' calls are curvature artifacts"* was false (`CR9114` `SIM-k3`-only calls sat at `12.34 Å` & `MoCHI-2S`-only at `11.04 Å` vs background `16.76 Å` on `4FQI.pdb`).
2. **Wall 2 — Rank-1 Ceiling vs Multi-State Rank-2 Biophysics:**
   - Real proteins/RNAs have 2 latent traits ($\Delta G_{\text{fold}}, \Delta G_{\text{bind}}$; `eqFP` `red` `0.8296` / `blue` `0.9559` vs `combined` `0.6223`; *Tetrahymena* `P1ex/P10` `0.2986/0.2750`). Fitting 1D `SIM` spills multi-state nonlinearity into fake epistasis.
3. **Critical Implementation Notes:** `fit_oof_sim` returns `'yhat_oof'` (not `'y_oof'`); `MoCHI-3S` requires `max_iter >= 15000` (`U-S15(d)`) & positive ridge `{1e-5..1e-3}`; `CH65 SI06` `3order_biochem.txt` indexes `1..15` on `N52H=1` subset (`git show 9f6b657`); `MOESM8` uses MSB-first (`nr - 1`) WH mapping.

---

## 5. Verified Quantitative Results & Audit Ledger

### Closed Confirmatory Record (`b831fb5`, `all_primary_pass = False`)
- **`VAL_DEV` (`5 / 7` PASS):** `F1, F2, F3, F5, F6` passed; **`F4 APOBEC3A` failed** (`SBS13` `2/4` core, `0/6` shadow — retired) and **`F7 PSERM` failed** (`Harm28 ΔLL = +0.00472 < 0.006` despite `20/20+`, `z = 3.24` — retired).
- **`VAULT_FINAL` (`3 / 5` PASS):**
  - **`F3 Wong` PASS:** `FixedLink [18, 15, 13]` vs `ScaleFree [0, 0, 0]`, `R4 = [0, 0, 0]`, `0` hierarchy violations (`N = 969..998`).
  - **`F6 Omicron ACE2` PASS:** Permutation `perm_min_p = 0.96813`, `0` false calls (`N = 8,114`).
  - **`F5 CR9114` PASS (`E5.1, E5.2`, yet strategically tied):** `N = 16,343`; `SIM-k2 OOF R² = 0.97482` beat `MoCHI-2S` (`0.96500`, `+0.00982`, `5/5+`), `SIM-k3 = 0.98092` beat `vcregression` (`0.95301`, `+0.02791`, `5/5+`), **but `SIM-k2` tied 2-trait `MoCHI-3S Joint` (`0.97500`, `Δ = -0.00018`, `2/5+` folds)** across all 3 splits; `[VH65, VH82, VH83]` replicated DR-AIPW (`p_dr = 0.000999, t_dr = 80.86`, `14.08 Å`).
  - **`F1 Arm-1B BCWGA` FAIL (`E1 = False`):** Initial crash (`N=0`, `NZ_CP034551.1` vs `NC_004722.1`); `U-S24.6` rerun (`N = 20,000, 231` pairs): `ACM_L2_envelope = 1 <= 1` (calibrated), yet `WEFT_ANOVA_raw = 9 < 30` failed applicability inequality (different phylum *Firmicutes*, `SIM-k1 R² = 0.0424` vs `0.394–0.400` in *P. syringae*).
  - **`F2 HARPE` FAIL (`E2.1 = False, E2.2 = True`):** `VAL_DEV` matched `6/7`, `VAULT_FINAL` matched **`2/7`** frozen interior pairs (`ACM` interior `12 → 5`, raw ANOVA interior `32 → 37`).

### Post-`AUDIT 3` Exploratory Falsifications (`v0.8`, `U-S32..S37`)
- **`eqFP` Sub-Replicate Collapse (`v0.8`):** `MOESM7` `trial1` `[F143S, A174L, Y197R]` (`t_dr = 10.45, p = 0.0040`, tiny cell gap `0.00657`) died when clamped at `0.25` (`p = 0.4545`), `log10(blue)` (`0/286`, `p = 0.4206`), and in biological `MOESM8` **`trial2` (`0/286`, `gap_dr = -0.00172, p = 1.0`)**.
- **`Omicron` Differential Missingness (`U-S33`):** `CB6` (`50.4%`), `CoV555` (`60.6%`), `REGN10987` (`72.3%` missing, `67%` with `Q493R` vs `11%`) fabricated `[G446S, Q493R, G496S]` (`p = 0.026`), which collapsed to `t = 0.0, p = 1.0` under uniform floor/drop rules.
- ***Tetrahymena* Seed Instability (`U-S32`):** At `n_boot = 200`, `R4` (`30°C vs 37°C`) swung from `2 -> 0` to `1->1, 2->4, 2->3` across seeds.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Governance Upgrades (`GOVERNANCE_LESSONS_WEFT_SCALEFREE.md` `Option 1`):** (1) Single split salt from Day 0; (2) `>= 80%` matched-`N` shadow-vault check *before* `AUDIT 1`; (3) Pre-`AUDIT 1` `M4-pre` payoff gate against strongest converged baseline (`MoCHI-3S`); (4) Sanctioned `VAL_DEV` → `SANDBOX v2` reorientation; (5) Schema-only contig pre-flight helper + `3×` optimizer headroom.
- **High-Value Salvage (`src/weft_scalefree/`):** Exact `K=6,660` `4×4` cones + OpenMP PAVA C extensions (`conjoint.py`), DR-AIPW Amari entropy-balancing (`entropy_balance_weights`), Pythagorean CMI `5`-regime decomposition (`skeleton.py`), atomic `O_CREAT|O_EXCL` `vault_guard.py`, and empirical replicate/floor/missingness benchmark suite (`v07`/`v08`).

---

## 7. Resurrection Conditions & First Steps

Do **not** resurrect `weft-scalefree` directly (its Rank-2 evolution was already tried and killed in [`Multicollis-maximalis__07_twinpeaks`](../../remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md) when `Jenga_AnisoGP` / `LANTERN-RBF` swept `DEV`). Only harvest `vault_guard.py`, `conjoint.py` (`ACM 4×4`), `entropy_balance_weights`, and the `v08` floor/replicate adversarial tests into cross-assay audit suites (`S03`).
