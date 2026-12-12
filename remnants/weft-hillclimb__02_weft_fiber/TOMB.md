# TOMB — `weft-hillclimb` / `02_weft_fiber` (`WEFT-Fiber`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `weft-hillclimb` (`git@github.com:ojr-projects/weft-hillclimb.git`, `HEAD` `a886e646ad5eb59778b1853a74384a9b490afa80`) |
| **Source Subpath** | `workspaces/02_weft_fiber/` (`v0.2`) |
| **Park Date** | `2026-12-06` (portfolio prioritization; `ON HOLD AT v0.2`) |
| **Kill / Archive Category** | `PARKED_SUBTRACK` (Clean `v0.1` theory + `v0.2` `DEV` PCR-`DAF-seq` pilot; never submitted to `AUDIT 1`) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNTOUCHED** (`splits/split_manifest.json` SHA256 `31886730...`, `0` files downloaded) |
| **Source Footprint** | `1,132,182` bytes (~`1.08 MB`) |
| **Remnant Footprint** | `remnants/weft-hillclimb__02_weft_fiber/TOMB.md` + `STATUS.md` |

---

## 2. Scientific Premise, Formal Math & Theorems

### Core Premise
Detect $2^3$ three-way combinatorial transcription-factor / regulatory-element chromatin cooperativity ($\theta_{123} = \log\frac{P_{111} P_{100} P_{010} P_{001}}{P_{110} P_{101} P_{011} P_{000}}$) along single chromatin fibers (`DAF-seq` / `SMF`) using exact non-asymptotic conditional permutation inference + `u64` hardware `POPCNT` scanning (`weft_fiber_core.py`, `bitplane_popcnt.c`).

### Verified Formal Engines & Exact Theorems (`v0.1_boltzmann_results.json`)
1. **Safeguarded Cubic $2^3$ IPF & Hardware `u64 POPCNT` (`bitplane_popcnt.c`):** Solves $(n_7+d)(n_4+d)(n_2+d)(n_1+d) = (n_6-d)(n_5-d)(n_3-d)(n_0-d)$ via Newton-bisection in $O(1)$ per cell, scanning **`19,600` triplets at $N = 10,000$ in `2.43 ms`**.
2. **Exact Stratified Conditional $2^3$ Fisher + Bidirectional Exponential Tilting:** Convolution down to $p = 10^{-289}$ without float64 underflow, plus exact $2 \times 2^3$ & $2 \times 2^2$ `dd` tests.
3. **Strictly External Fixed-Width Value-Space Stratification (`compute_flank_strata`, `method='fixed_width'`):** Bins external chromatin openness $\bar m_r \in [0,1]$ in uniform width `1 / n_strata` (`S = 20`) — *never* equal quantiles, which straddle the bimodal `NN-RMSE` valley on heterogeneous enzymes!
4. **Alternating-Sign Nucleosome Theorem (`v0.1`):** Exact alternating Möbius sign flips verified to machine precision across orders $k=2$ (`+2.39790`, `err = 8.88e-16`), $k=3$ (`-2.39790`, `4.44e-16`), $k=4$ (`+2.39790`, `0.0`), alongside a `200 bp` array wave (`ACF = -0.97, +0.96, -0.94`).
5. **Sliding-Nucleosome Leakage Theorem (`v0.1`):** Moving footprint separation across nucleosome span induces an exact sign reversal ($\theta_{123} = -0.2747$ at `50 bp` → $+0.0417$ at `90 bp` → $+0.1662$ at `160 bp`, `err <= 9.16e-16`) and creates an outer-flank collider cavity trap (`+0.72 k_B T / 69% FPR`).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **PRJNA1203351 (`DAF-seq`):** Disjoint genomic loci (`split_manifest.json`):
  - **`DEV` (Used):** `NAPA`, `WASF1`, `C1`, `C2` (`15` SRR runs).
  - **`VAL_DEV` (100% SEALED):** `C3`, `C4`, `TCL1A` (`6` SRR runs).
  - **`VAULT_FINAL` (100% SEALED):** `C5`, `NDP`, `UBA1`, `SLC39A4` (`19` SRR runs).

---

## 4. Decompression Blueprint & Bottlenecks Found

1. **Extreme PCR Amplification Collapse in Targeted `DAF-seq`:** Natural-deamination deduplication dropped `K562_C2` from `N_raw = 5,027` to `N_uniq = 976` (and across `DEV`: `N_uniq = 242–1,388`), starving 4,000-triplet blind scans (`MDE_80% = 1.14–1.78 k_B T`, triggering the standalone track analysis in `10_weft_dupguard` and shallow-`Fiber-seq` kill #6 in `triage_graveyard`).
2. **Mixture Sensitivity:** `07_weft_radon`'s `T07-S1` + the observed `200 bp` nucleosome phase wave (`-0.97, +0.96, -0.94`) proved any real $2^3$ chromatin claim requires 4th-site / latent-2-state mixture controls.

---

## 5. Verified Quantitative Results (`DEV` `v0.2`, `v02_survivors_and_mde.json`)

- **3-Way Survival (`DEV`):** Only **`1`** 3-way hub survived (`GM12878 NAPA` `[1950, 2750, 3450 bp]`, `min_sep = 700 bp`, `N_uniq = 1,388`, `t_obs n111 = 226` vs `mu0 = 206.94`, `theta_cmle = +1.0742`, `z_exact_lto = 4.501`, **`p_two = 7.34e-6`**, strand-replicated `CT +0.852 / p=0.0226` & `GA +1.263 / p=1.19e-4`, `oof_delta_ll = +0.69 nats`, regime `SYNERGY_3BODY`, CTCF+TBX21 motif).
- **2-Way `dd2` (`GM12878 vs K562`):** **`3`** replicated hits (`WASF1` `p = 3.34e-11` & `p = 1.57e-5`; `NAPA` `400 bp` `p = 8.34e-6`, `dtheta_12 = 1.402`, strand-replicated).
- **Competitive Crowding:** Pairwise CRE co-accessibility & `DAF-seq` UMI dedup were already published by Sönmezer (2021), Kreibich (2023), Stergachis (*Nat Biotech* 2025), and Boulanger & Krebs (*Mol Cell* 2026).

---

## 6. Post-Mortem & Reusable Salvage

- **Why Parked:** PCR dedup starved `DEV` depth (`N_uniq = 242–1,388`), leaving only 1 surviving 3-way hub while crowding from 2025–2026 single-molecule papers made PCR-`DAF-seq` non-viable vs `RiboTriad` and `weft-repair`.
- **High-Value Salvage:**
  - `scripts/weft_fiber_core.py` + `scripts/bitplane_popcnt.c` (`2.43 ms` `u64` POPCNT, exact tilted Fisher, `fixed_width` external-flank binning — *already inherited directly by `12_weft_qec` / `weft-qec`!*).
  - Exact Alternating-Sign & Sliding-Nucleosome Leakage Theorems (`+0.72 k_B T / 69% FPR` outer cavity trap).

---

## 7. Resurrection Conditions & First Steps

Reopen **only** on **unamplified** `ONT-SMF` (`E-MTAB-14663`, ~150–200 MB `chr2L` `S2` & `OSC`), anchored strictly on open CRE peaks (`> 500 bp` apart), requiring `>= 5` replicate-reproducible multi-CRE hubs surviving 4th-site / latent-2-state mixture controls (`T07-S1` / `S04`) and positive held-out $\Delta\text{LL}_3 > 0$.
