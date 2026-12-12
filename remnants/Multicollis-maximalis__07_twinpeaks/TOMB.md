# TOMB — `Multicollis-maximalis` / `07_twinpeaks` (`ABSORPTION_TWINPEAKS`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `6d5bca559a8bd2081b68b0e77f37ef8b610f5d50`) |
| **Source Subpath** | `workspaces/07_twinpeaks/` (`v0.3` + `go_probe/`, `351c01c`) |
| **Kill Date** | `2026-12-10` (Post-`AUDIT 1` + Pure-Go dual-falsification probe) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`Pool A DEV` falsified across both `Epistasis-dd` and `GSL-Manifold`) |
| **Vault / Split Status** | **`100% SEALED UNTOUCHED`** — `Pool B VAL_DEV` (`CR6261`, `FAS` exon 6, *Azoarcus*) and `VAULT_FINAL` (`GRB2-SH3`, `PSD95-PDZ3`, `GB1`, `TrpB`, *Yeast tRNA*) never downloaded or parsed (`EVAL_HARNESS.sha256` `441687e9...` OK) |
| **Source Footprint** | `3,372,065` bytes (~3.22 MB) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md` + `KILL_REPORT.md` (~12 KB) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Test whether a **Rank-2 monotone global-epistasis manifold (`MonoRank2-HardOrtho` / `Rank2-BoltzmannLSE-Gauge`)** absorbing the Jordan $S_1 S_2 S_3$ symmetric-triad loophole resolves combinatorial DMS interpolation, blind demixing, multi-environment differential epistasis (`Epistasis-dd`), and sparse/extrapolative fitness prediction (`GSL-Manifold`, $d \le 3 \to d \ge 5$, `N=500`).

---

## 3. Datasets & Vault Scope (`Pool A DEV` Only)

- **Pool A (`DEV`):** `CH65` (`MA90`, `SI06`, `G189E`), `CR9114` (`H1`, `H3`, `FluB`, `CR9114_exp`), `Omicron RBD` (`ACE2`, `S309`, `Omicron_exp`), `GB1`/`AAV`/`GFP` subsets for sparse `N=500` & $d \le 3 \to d \ge 5$.
- **Pool B (`VAL_DEV` & `VAULT_FINAL`):** 100% untouched.

---

## 4. Decompression Blueprint & Non-Obvious Traps

1. **Multi-Triad Parity-Absorption Capacity Bound (`P-01`, Parked for `17_weft_mirages`):** Real proteins contain $m \approx 70 \gg r = 2$ compact 3D structural motifs; a Rank-2 manifold (`r = 2`) cannot absorb all real contacts via Jordan parity absorption the way it absorbs 1 isolated triad in synthetic Oracle 4 — AND conversely, when non-Rank-2 couplings exist, they distort curved fits.
2. **TRAP 1 — Asymmetric-Floor False-Positive Storm (`go_probe/probe1_epistasis_dd.go`):** Comparing `CR9114 H1` (`2.6%` censored) vs `H1_cens89` (`89%` floor-censored) triggered **`51` BH false positives** (`max |z| = 30.02`) under `Epistasis_dd_JointG7b` (`17` even on matched uncensored rows; `MoCHI2S = 45`, `MoCHI3S = 43`, `Naive_RawY_OLS = 46`).
3. **TRAP 2 — Demixing Circularity (`[T07-S3]`):** `CR9114` `R² = 0.95` was scored against `MoCHI-3S` latents fitted to the *same* `H1` phenotype; against measured `CR9114_exp`, all Rank-2 models collapsed to **`R² = 0.11–0.12`**.
4. **Go-First Native Velocity Breakthrough:** Pure Go (`go1.24.3`, `go_probe/`) ran `15+` aligned datasets, `8` model families, exact Cholesky GPs, and `2,000` PDB permutations in **`16.21 min` total (`399.9 s` compute)** vs `137–264 min` in Python/C (`8.5×–16.3×` speedup).

---

## 5. Verified Quantitative Results & Audit Ledger

- **`AUDIT 1` (`a63a247`, Pass 1 `NO-GO`):** `1D` baselines (`MoCHI-2S`, `Rank1-MLP`) and `LANTERN-RBF` matched 3D crystal contact enrichment (`p = 1e-15..2.5e-22`, `68–96` hits); `LANTERN-RBF` beat `MonoRank2-HardOrtho` on `10/10` `CH65_MA90` and `9/10` `CR9114_h1` shadow folds.
- **Pure-Go Dual Probe (`351c01c`):**
  - **Candidate 1 (`Epistasis-dd`):** On `Omicron_exp`, single-trait `S309` Rank-2 (`0.3743`) beat `Grassmann_Shared1D` (`0.0191`) and `JointMultiEnv_Full3D` (`0.0842`); on `CH65`, plain `Source_Linear2D` (`0.327–0.368`) beat `Grassmann`/`MoCHI3S`; `51` BH FPs on `CR9114` asymmetric-floor null.
  - **Candidate 2 (`GSL-Manifold`):** Won **`1 / 7`** $d \le 3 \to d \ge 5$ tasks (`CR9114_h1_from0: 0.7545 vs 0.7028`), losing/tying `6 / 7` to `Jenga_AnisoGP`/`VCRegression_GP`/`LinearTobit`; on `sparse N = 500`, **`Jenga_AnisoGP` swept `5 / 5`** (`R² = 0.8604–0.9814` across `7,692–65,030` unseen variants).

---

## 6. Post-Mortem & Reusable Salvage

- **Root Cause:** Between `MoCHI`, `VCRegression`/`Jenga_AnisoGP`, and `LANTERN`, combinatorial DMS interpolation, sparse `N=500` extrapolation, and 3D contact localization are saturated on `DEV`.
- **Salvage:** Pure-Go ML/GP/Tobit harness (`go_probe/` pattern → repo-wide Governance v2.2), asymmetric-floor (`2.6%` vs `89%`) adversarial null test (`test1c_asymmetric_floor_null`), and **Primitive `P-01`** (`m >> r` multi-triad parity absorption bound).

---

## 7. Resurrection Conditions & First Steps

Do **not** revive for combinatorial DMS interpolation/extrapolation. Fold **Primitive `P-01`** + the `89%`-floor null into `S03` (cross-assay domain-shift auditing) and `17_weft_mirages` (`Theorem G7b`).
