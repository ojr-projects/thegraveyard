# TOMB — `weft-epidemiology` (`WEFT-Epidemiology`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-epidemiology` (`WEFT-Epidemiology`) |
| **GitHub Remote** | `git@github.com:ojr-projects/weft-epidemiology.git` |
| **Compacted `HEAD` SHA** | `4b6644cfa5f435a6255ce8e6515a145844d9d97a` (`2026-12-02T19:14:50+00:00`) |
| **Upstream Lineage** | Built on frozen `../WEFT` @ `587df09` (`WEFT v1.0.0`, read-only; `0` Rust forks) |
| **Kill Date** | `2026-12-02` |
| **Kill Category** | `FAST_KILL_CP0` (`CP0` Gate 1 calibration `FAIL` + `CP0` power/abort cascade; `0` `CP1` discovery runs; `0` Stage-2 Rust LOC) |
| **Vault / Split Status** | **`VAULT_FINAL` = SEALED — NEVER OPENED** (`M. tb` vault genotypes `3,758` used solely for MIC-blind `<=50`-SNP atomic component assignment with `0` phenotypes/MICs read; *N. gonorrhoeae* non-US `2,837` IDs never phenotyped/tested) |
| **Local Source Footprint** | `1,969,174` bytes (~1.88 MB / 2.2M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/weft-epidemiology/TOMB.md` + `KILL_REPORT.md` (~16 KB; ~120× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Detect pairwise antimicrobial-resistance (AMR) epistasis across bacterial genomes (`CRyPTIC` *M. tuberculosis*, `GISP` *N. gonorrhoeae*, *S. pneumoniae*) on interval-censored MIC phenotypes using **Pillar 1 (`LMM-Residual WEFT`)**: Leave-Resistome-Out (`K_LRO`) Tobit-LMM null residuals + per-shape Cholesky main-effect projection + HC3 sandwich Wald test + decomposed kinship-wild Westfall–Young max-$T$ calibration.

### Formal Mathematical Engine (`pilot/weft_epi_core.py`, 570 LOC)
1. **Leave-Resistome-Out Kinship & Tobit-LMM Null (`build_kinship_lro`, `fit_tobit_lmm_null`):**
   - Standardizes core SNP matrix $G_{\text{core}}$ outside resistome loci: $K_{\text{LRO}} = \frac{1}{M} G G^\top = U \Lambda U^\top$.
   - IRLS/Laplace-REML loop on interval-censored MIC bounds $[a_i, b_i]$: computes exact Tobit conditional score $s_i$ and Fisher information weight $w_{\text{raw},i} \in [0, \sigma_e^{-2}]$ via normal hazard ratios (`log_ndtr`), floored at `w_min = 1e-4`.
   - Forms working phenotype $y_{\text{eff}} = \mu + s / w_{\text{floor}}$, working covariance $V_W = \hat{\sigma}_g^2 K_{\text{LRO}} + \text{diag}(1/w_{\text{floor}})$, and uncensored covariance $V_I = \hat{\sigma}_g^2 K_{\text{LRO}} + \hat{\sigma}_e^2 I$, extracting $V_W^{-1/2}$ and $V_I^{-1/2}$.
2. **Per-Shape Cholesky Projection & Dual Effective-Rank (`_project_and_hc3`):**
   - For loci pair $(i, j)$ with $q_i, q_j \in \{2, 3, 4\}$, constructs additive main-effect matrix $X_S$ (`1 + (q_i-1) + (q_j-1)` cols) and pure interaction $Z_S$, plus unweighted bipartite cycle rank $\beta_1 = n_{\text{nonempty}} - (r_{\text{used}} + c_{\text{used}} - n_{\text{comp}})$.
   - Whitens $(\tilde{y}, \tilde{X}_S, \tilde{Z}_S) = V_W^{-1/2}(y_{\text{eff}}, X_S, Z_S)$ and $(\tilde{X}_{S,I}, \tilde{Z}_{S,I}) = V_I^{-1/2}(X_S, Z_S)$.
   - Projects orthogonal to $\tilde{X}_S$ via Cholesky; keeps singular vectors of $\tilde{Z}_{\perp,W}$ with $\sigma_k \ge \tau \sigma_0$ ($\tau = 0.10$, $\sigma_0 = \|\tilde{Z}_{\perp,I}\|_2$) defining `df_int_eff` and `rho_info = sigma_min_kept / sigma0`.
   - Computes HC3 sandwich statistic $T_{\text{HC3}} = u^\top \Sigma_{\text{HC3}}^{-1} u$ using hat diagonals $h_i = \text{clip}(\|Q_{f,i}\|^2, 0, 0.99)$ (`r_full / (1 - h_diag)`).
3. **Phylogenetic Quarantine Certificates (`compute_eff_clades`, `compute_censoring_certs`, `compute_top2_clade_var_frac`):**
   - `eff_clades = min_{c != (0,0)} 1^T (K_{cc} + 1e-3 I)^{-1} 1` (quarantine if `< 3.0`).
   - `top2_clade_var_frac = max(0, 1 - T^{(-g1,-g2)} / T)` (quarantine if `> 0.85`).
   - Censoring bounds: quarantine if `cell_ceil_frac_max >= 0.50` or `cell_floor_frac_nonbase_max >= 0.90`; **abort at `CP0`** if `>= 0.80` / `>= 0.90`.

### Pre-Registered `CP0` Gates
- **Gate 1 Calibration:** `P >= 100` disjoint neutral synonymous *M. tb* panels (`FWER <= 0.065`, upper CI `<= 0.090`), `M_syn = 500` independent-trait synthetic GISP stress test (`FWER <= 0.065`, upper CI `<= 0.080`), AND all 5 toggle-off oracles (`--no-kinship`, `--iid-perm`, `--no-main-projection`, `--gaussian-mvn`, `--no-identifiability-gate`) inflate to `FWER > 0.50`.
- **Gate 3 (`CP0` Power / Abort Rules):** Retain primary *M. tb* masking controls (`Rv0678 × mmpL5` BDQ/CFZ, `eis` KAN), negative control (`rpoB × rpoC` RIF), and *N. gonorrhoeae* GISP arms with `MDE_80%` (`dil <= 1.5`, `ΔR² <= 0.015`, `ME <= 0.010`), non-empty cells, and unsaturated censoring.

---

## 3. Datasets, Accessions & Split/Vault Protocol

### Verified Datasets (`results/cp0_dataset_verification.md`)
1. **CRyPTIC *M. tuberculosis* (`Zenodo 15679731`, DOI `10.5281/zenodo.15679731`, `4,588.69 MB` across 19 files):**
   - `VARIANTS.csv.gz` (`2,893.18 MB`, `md5:577b2641...`): `406,710` whole-genome non-PE/PPE SNPs across `12,494` isolates.
   - **Atomic `<=50`-SNP single-linkage clade-blocked site/country split:** `DEV = 6,311` (`50.5%`), `VAL_DEV = 2,425` (`19.4%`), `VAULT_FINAL = 3,758` (`30.1%`, IDs only, `0` cross-split pairs `<=50` SNPs).
2. ***N. gonorrhoeae* (GISP + External):**
   - `Zenodo 2618836` (`gcgs.tree.nw` + `gcgs-contigs.tar.gz`, `691.98 MB`), `github.com/c2-d2/rase-db-ngonorrhoeae-gisp`, `github.com/gradlab/mtrD-resistance`.
   - Split: `DEV = 882` (GISP BAPS clusters, `>=20`-SNP separation), `VAL_DEV = 218`, `VAULT_FINAL = 2,837` (external non-US IDs, sealed).
3. ***S. pneumoniae* (Conditional):** `Figshare 14091179` + `pathogenwatch-oss/spn-resistance-pbp` — **DROPPED at `CP0`** (no `<15 GB` packaged core-SNP + MIC bundle).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Module Map (`pilot/`)
- `weft_epi_core.py` (22 KB): `build_kinship_lro`, `fit_reml_null`, `tobit_score_and_weight`, `fit_tobit_lmm_null`, `_build_order2_design`, `_project_and_hc3`, `compute_eff_clades`, `compute_censoring_certs`, `compute_top2_clade_var_frac`, `eval_order2_pair`, `scan_panel_binary_wild_maxT`.
- `cp0_power_core.py`, `cp0_splits_and_power.py`, `cp0_null_panel.py`, `cp0_baselines.py`, `cp0_verify_datasets.py`, `cp0_verify_parity.py`, `cp0_mtb_genotypes.py`.

### Critical Non-Obvious Findings & Traps
1. **Unidentifiability of `P = 100` Disjoint *M. tb* Neutral Panels:** WHO AMR resistance loci span `>80%` of the *M. tb* genome within `±100 kb`, leaving only `457` qualifying synonymous SNPs → **`7` panels** instead of `100`!
2. **Raw Tobit-LMM FWER Explosion (`0.538`):** Under independent-trait synthetic GISP (`N=882`, `M=500`) with genotype-dependent variance / unbalanced clones, raw Tobit-LMM inflated to `0.538` (`Gaussian LMM = 0.876`, `HC3 LMM = 0.686`) — only *post-quarantine* collapsed to `0.000` (and `0.0286` on real *M. tb* panels vs `0.1714` raw).
3. **Why `oracle2_iid_perm` Failed to Inflate (`0.2286 <= 0.50`):** `7` panels × `5` drugs had too little kinship structure inside sparse neutral panels relative to HC3 working-weight variance to exceed `0.50` under `iid_perm`.
4. **Censoring & Clonal Collapse on Real Clinical Pairs:** Even in `CRyPTIC` (`N_dev=6,311`), `Rv0678 × mmpL5` BDQ/CFZ had `eff_clades = 0.483–0.488` and `cell_floor_frac = 0.95–1.00` (maximum possible `(1,1)` major-error drop `0.51% / 0.49%` < `1.0%` clinical gate); `eis × KAN` had `n_11 = 2` (`MDE = 10.336` dilutions!); `rpoB × rpoC` RIF had `ceil = 0.951`.

---

## 5. Verified Quantitative Results & Audit Ledger

### Gate 1 Calibration & Oracles (`results/cp0_null_panel.json`, `cp0_baselines.md`)
| Check | Pre-Registered Bar | Pillar 1 Observed | Gaussian LMM | HC3 LMM | Verdict |
|---|---|---|---|---|---|
| Real *M. tb* neutral (`P=7 × 5` drugs) | `P >= 100`, FWER `<= 0.065` | Raw `0.1714` `[0.057, 0.286]`; Post-quarantine `0.0286` | `0.0857` | `0.5714` | **`NOT EVALUABLE`** (raw `FAIL`) |
| Synth GISP (`M=500`, `N=882`) | FWER `<= 0.065` (UB `<= 0.080`) | Raw **`0.5380`** `[0.494, 0.581]`; Post-quarantine `0.0000` | `0.8760` | `0.6860` | **`FAIL`** |
| Oracle 1 (`--no-kinship`) | `> 0.50` | `0.6857` | — | — | `PASS` |
| Oracle 2 (`--iid-perm`) | `> 0.50` | **`0.2286`** | — | — | **`FAIL`** |
| Oracle 3 (`--no-main-projection`) | `> 0.50` | `1.0000` | — | — | `PASS` |
| Oracle 4 (`--gaussian-mvn` bimodal) | `> 0.50` | `0.9700` | `0.9800` | `0.8700` | `PASS` |
| Oracle 5 (`--no-identifiability-gate`) | `> 0.50` | `1.0000` | — | — | `PASS` |

### `CP0` Split & Power Abort Cascade (`results/cp0_splits_and_power.md`)
- ***M. tb* (`4/7` aborted, `0/3` primary Gate-3 controls survived):**
  - `Rv0678 × mmpL5` BDQ (`N=5,137`, `n_11=26`, `eff_clades=0.483`, `floor=0.950`, `MDE_dil=1.969`) → **`ABORT`**
  - `Rv0678 × mmpL5` CFZ (`N=5,096`, `n_11=25`, `eff_clades=0.488`, `floor=1.000`, `MDE_dil=1.617`) → **`ABORT`**
  - `eis prom × LoF` KAN (`N=5,686`, `n_11=2`, `eff_clades=3.245`, `floor=1.000`, `MDE_dil=10.336`) → **`ABORT`**
  - `rpoB × rpoC` RIF neg. control (`N=5,430`, `n_11=1,197`, `eff_clades=51.75`, `ceil=0.951`) → **`ABORT`**
  - Survivors (`3/7` secondary only): `embB × embA/ubiA` EMB (`eff_clades=111.3`), `inhA × katG` INH (`31.1`), `gyrA × gyrB` LEV (`29.9`).
- ***N. gonorrhoeae* GISP (`0/5` survived, `1` Gate 2 unidentifiable):** `porB × mtrR` CRO/CFX (`MDE_dR2=0.0199/0.0154`), `penA × mtrR` CRO (`eff_clades=2.05, MDE_dil=1.583`), `pbp2 × porB` CRO (`eff_clades=2.24, MDE_dR2=0.0156`), `gyrA × parC` CIP (`n_01=0`), `mtrp × mtrD` AZI (`n_10=0`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Causes:** (1) Clonal bacterial AMR datasets fail honest clade-blocked identifiability/censoring power even at `N = 6,311` (`CRyPTIC`), and (2) unquarantined Tobit-LMM score tests blow up (`0.538`) under heteroscedastic/clonal genotype variance.
- **Reusable Primitives:** `pilot/weft_epi_core.py` (interval-censored Tobit REML + `eff_clades` + `top2_clade_var_frac` + dual-rank `df_int_eff`/`rho_info`) and atomic `<=50`-SNP single-linkage splitting (`cp0_splits_and_power.py`).

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** (1) an experimental **transposon/CRISPRi or dense synthetic allelic-exchange AMR library** (breaking clonal linkage disequilibrium and MIC censoring boundaries) is used instead of observational clonal isolates, **or** (2) evaluating continuous growth-rate/fitness assays without floor/ceiling saturation alongside a heteroscedasticity-robust wild-bootstrap `Tobit-LMM` calibrated with quarantine built into the primary test statistic.

### First Steps to Reconstruct
1. Reuse `pilot/weft_epi_core.py` (integrating quarantine checks directly into the primary p-value pipeline rather than post-hoc).
2. Replace observational `CRyPTIC`/`GISP` primary gates with experimental multi-background MIC assays or continuous time-kill curves.
3. Preserve all `VAULT_FINAL` seals in `splits/SPLIT_PROTOCOL.md` (currently 100% untouched).
