# Corpse Interaction Profile — `Multicollis-maximalis__07_twinpeaks` (`ABSORPTION_TWINPEAKS`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md`](../../remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md)
- **Parent Status:** `EXCLUDED_PARTIAL_TRACK` (`Multicollis-maximalis` stays active; `Pool B VAL_DEV` & `VAULT_FINAL` 100% sealed)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`Pool A DEV` + `go_probe/` `351c01c`):**
  - Rank-2 monotone global epistasis (`MonoRank2-HardOrtho` / `Rank2-BoltzmannLSE-Gauge`) failed both `Epistasis-dd` and `GSL-Manifold`: `LANTERN-RBF` beat `MonoRank2` `10/10` (`CH65_MA90`) & `9/10` (`CR9114_h1`); `Jenga_AnisoGP` swept **`5/5`** `sparse N = 500` (`R² = 0.8604–0.9814`) and won/tied `6/7` $d \le 3 \to d \ge 5$ extrapolation tasks (`Rank-2` won only `1/7`); Rank-2 `R² = 0.95` demixing collapsed to **`R² = 0.11–0.12`** against measured `CR9114_exp` (`[T07-S3]` circularity against `MoCHI-3S` latents).
  - Uncovered two general theorems/audits: (1) **`P-01`** multi-triad parity capacity bound ($m \approx 70$ real 3D contacts $\gg r=2$ manifold rank); (2) **`test1c_asymmetric_floor_null`**: comparing `CR9114 H1` (`2.6%` floored) vs `H1_cens89` (`89%` floored) fired **`51` BH false positives** (`max|z|=30.02`, `17` on uncensored rows; `MoCHI2S=45`, `MoCHI3S=43`, `NaiveOLS=46`).
  - Established pure-**Go (`go1.24`)** benchmark advantage: **`16.21 min` (`399.9 s` compute)** vs `137–264 min` in Python (**`8.5×–16.3×` speedup**).
- **Salvaged Primitives:** **`PRIM-12`** (Go harness template), **`PRIM-13`** (`89%` asymmetric-floor null), **`P-01`** multi-triad capacity bound.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`MonoPep`](MonoPep.md) + [`weft-audit`](weft-audit.md) | **Cornerstone of [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md):** `07_twinpeaks`'s `89%`-floor null (`PRIM-13`), `P-01` stress test, and `8.5–16.3×` Go speed combine directly with `MonoPep` (`Theorem G7b`, `PRIM-02`) and `weft-audit` (`Floor 1A` QR + `STEER_31`). | `[SYNTHESIS — UNTESTED]` |
| [`01_nhanes_extremal`](Multicollis-maximalis__01_nhanes_extremal.md) | `PRIM-13` floor-censoring symmetry check prevents lab imputation / limit-of-detection gaps from triggering fake `S01` ICU tail edges; `PRIM-12` Go engine speeds `eglearn` bootstraps. | `[SYNTHESIS — UNTESTED]` |
| [`weft-epidemiology`](weft-epidemiology.md) | `Rv0678 × mmpL5` `floor = 0.95–1.00` drug-censoring collapse is the bacterial GWAS twin of `H1_cens89`. | `[VERIFIED]` |
| [`weft-qec`](weft-qec.md) | Both proved native compiled engines (`go1.24` vs `C99 u64 POPCNT`) beat Python wrappers by `~10×`. | `[VERIFIED]` |
