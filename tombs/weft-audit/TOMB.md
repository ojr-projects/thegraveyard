# TOMB — `weft-audit`

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-audit` (`WEFT-Audit`) |
| **GitHub Remote** | `git@github.com:ojr-projects/weft-audit.git` |
| **Compacted `HEAD` SHA** | `66a6621c1830de507f3a666f2e7a8caef36cbb36` (`2026-12-04T09:05:48+00:00`) |
| **Upstream Lineage** | Built on frozen `WEFT v1.0.0` (`/home/oliver/code/WEFT`, `0` Rust forks); consolidated `weft-forensics`, `weft-ribo`, and `weft-rna` (`2026-12-02`) |
| **Kill Date** | `2026-12-04` |
| **Kill Category** | `FAST_KILL_CP1` (`CP1-T1` Tier-1 Gate B `1 of 3` + Steer 31 attribution; local WSL2 `$0.00` AWS spend; `0` Stage-2 Rust LOC) |
| **Vault / Split Status** | **`VAL_DEV` = 100% SEALED** \| **`VAULT_FINAL` = 100% SEALED** (`24/24` SHA256 manifests verified in Pass 7; `0` `GSE296340` or Tier-2 files staged) |
| **Frozen Calibration Reference** | `src/weft_audit/cluster_test.py` frozen at `4ea8151` (`CP0b` `GATE_A_PASS: true`) |
| **Local Source Footprint** | `1,898,642,393` bytes (~1.77 GB / 1.8G `du -sh`) |
| **Tomb Archive Footprint** | `tombs/weft-audit/TOMB.md` + `KILL_REPORT.md` (~26 KB; ~73,000× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Does fixed-offset **Sequential 4-Floor Residual Decomposition (`Floors 0 → 1A → 1B → 2 → 3`)** + paired **`dd-audit`** (`dd-loss`, `dd-resid`) routinely uncover practical ($\Delta R^2 \ge 0.005$ or $\Delta\text{LL} \ge 0.002$ bits/site), transferable sequence blind spots inside modern held-out DNA/RNA predictive models?

### Formal Mathematical Specification (`docs/FOUR_FLOOR_SPEC.md`, `src/weft_audit/`)
1. **Strict `CAL` vs. `DEV` Isolation:** Floors 0, 1A, 1B, and 2 are fitted **strictly on `CAL`** (`glm_floors.py`) to preserve block-level permutation exchangeability on `DEV` (avoiding $(I - H)$ hat-matrix coupling).
2. **Canonical Tier-1 GLM Families (`glm_floors.py:79-116`):**
   - `gaussian` (+ optional `se`): $\mu = \eta$, $\tau = \sigma^2 + \text{se}^2$, $u = (y-\mu)/\tau$, $w = 1/\tau$.
   - `bernoulli` (logit): $\mu = \text{clip}(\sigma(\eta), 10^{-6}, 1-10^{-6})$, $u = y-\mu$, $w = \mu(1-\mu)$.
   - `nb` (log link): $\mu = \exp(\eta)$, $\tau = 1 + \alpha_{\text{nb}}\mu$, $u = (y-\mu)/\tau$, $w = \mu/\tau$.
3. **Sequential Floors (`0 → 1A → 1B → 2 → 3`):**
   - **Floor 0:** Isotonic / spline link recalibration on `CAL` model score $\hat{f}_i$.
   - **Floor 1A (`composition_basis_12df`):** Degree-3 polynomial (`z, z², z³`) in 4 window features `[GC%, G-count, AT%, distinct 3-mer count / min(64, L-2)]` (12 df, standardized on `CAL`). *Crucial defense:* Floor 1A sits inside the symmetric order-2/3 subspace, preventing the `weft-microbe` Arm 1B bulk-G-count mirage.
   - **Floor 1B:** Regional genomic covariates (1-Mb GC%, replication timing, CpG island context; or block-local `100-kb × alt_slot` stratum centering in Habitat #2).
   - **Floor 2 (`_block_scores_order1`, `3 df/pos`):** Within-stratum weighted-centered order-1 bases `(A, C, G vs T)` projected orthogonal to Floor 1A's `C_12df` via weighted QR (`Q_1a`).
   - **Floor 3 (`_block_scores_order2`, `9 df/pair`):** Outer product of centered main effects `Phi2` projected orthogonal to `[order-1, C_12df]` via weighted QR (`Q1`, eliminating all finite-sample `CAL` refit error in `DEV` permutations!).
4. **Cluster-Sandwich Studentized Rademacher Wild Cluster Bootstrap (`_hotelling_wild_bootstrap`):**
   - Given per-block score tensor $G \in \mathbb{R}^{M \times C \times D}$ ($M$ cells, $C$ independent blocks, $D \in \{3, 9\}$ df):
     $$S_m = \sum_{c=1}^C g_{m,c} g_{m,c}^\top + \varepsilon I, \quad q_{\text{obs},m} = g_{\text{obs},m}^\top S_m^{-1} g_{\text{obs},m}, \quad T_m = \frac{(C - D)\, q_{\text{obs},m}}{C - q_{\text{obs},m}}$$
   - Draws `B = 500` Rademacher sign vectors $\xi \in \{-1, +1\}^C$, computes Westfall–Young max-$T$ FWER p-values `p_adj_wy` and median inflation $\hat\lambda = \text{median}(T_{\text{obs}}) / \chi^2_{D, 0.5}$.
5. **Contiguous-Block Nested-CV Sparse Residual Booster & `MDE_80%` (`booster_and_power.py`):**
   - Finite-cluster `c_eff`-adjusted `ncf` `MDE_80%` (`1 - lam80*(1/c_eff - 1/C)` attenuation correction).
   - True inside-fold cluster screen (`nested_cv_sparse_booster`, upgraded in Steer 29 to contiguous-block CV folds) computing held-out `ΔR²` or `ΔLL` (bits/site) strictly above Floors 0+1A+1B (or 0+1A+2 in #3).

### Pre-Registered Gate A (`CP0b`) & Gate B (`CP1-T1`)
- **Gate A (`CP0b`):** $R=200$ replicates per cell across `REAL` and `SEMI-SYNTHETIC` hostile null suites: every cell $k \le 16/200$ ($\hat p \le 0.080$), pooled $\hat p \le 0.065$, $\hat\lambda \in [0.95, 1.08]$, all broken oracles fail, Check 8 `MDE_80%` power in `[0.70, 0.90]` with `>=25 pp` drop at `0.5 × MDE_80%`.
- **Gate B (`CP1-T1` Tier-1):** Require `>= 2 of 3` Primary Gating Habitats (#1, #2, #3) to satisfy ALL 4 conditions: (1) `R²_CAL >= 0.15` (or `ΔLL_CAL >= 0.002`), (2) `N_eff` / `W_eff >= 2,000` (`top10_conc <= 0.15`), (3) `Floor1_share < 0.90` + FWER `p_adj <= 0.05` (Floor 3 or `dd` required for #3 synthetic HARPE!), and (4) Nested-CV Booster `ΔR² >= 0.005` (#1, #3) or `ΔLL >= 0.002 bits/site` (#2). `1 of 3` triggers **`NARROW / PIVOT`**.

---

## 3. Datasets, Accessions & Split/Vault Protocol

| Habitat (Role) | Dataset & Source | Split Axis & Unit | `CAL` | `DEV` | `VAL_DEV` (SEALED) | `VAULT_FINAL` (SEALED) | Excluded (`IN-SAMPLE`) |
|---|---|---|---|---|---|---|---|
| **#1 RNA Splicing** (`PRIMARY`) | **GTEx v8 4-Tissue SpliceMap** (Wagner 2023; Brain, Heart, Liver, Testis) + demoted MFASS (`N_eff=161.2`) | Intact-gene `2-Mb` block (`blk2mb`; `1,792` Ensembl v116 paralog-free genes) | `chr1` (`101` blks) | `chr3, chr5` (`127/128` blks; `8,511` `5'ss`, `8,592` `3'ss`, restated `N_eff=4,877 / 4,644`) | `chr7` | `chr9` | `chr2,4,6,8,10–22,X,Y` (`SpliceAI`/`Pangolin` train) + `3,964` paralog genes |
| **#2 Germline Mutation** (`PRIMARY`) | **1000G 30× rare non-coding accessible SNVs** (`AC=1..2`, `site × alt_allele`) vs `Baymer ODD.nfe_min_ac_2` (`Roulette v5.2` `IN-SAMPLE` ref) | `100-kb` block (`blk100kb`) + block-local `× alt_slot` centering | `chr16` | `chr22` (`353` blks, `25.24M` sites, `W_eff=458,176`) | `chr18` | `chr20` | Odd autosomes + `X,Y` (`Baymer ODD` train); `chr2,4,6,8,10,12,14` unallocated |
| **#3 Core Promoters** (`PRIMARY` + Secondary) | **HARPE DPR synthetic** (`GSE139635`, Vo Ngoc 2020) + Secondary **ENCODE K562 PRO-cap** (`ENCSR261KBX`) | Exact Hamming `<=3` on 19-nt DPR (4-block pigeonhole) / chrom arms | `10%` (`500` blks total; `N_dev=121,930`) / `chr10` | `40%` / `chr8` (`N=1,078`, `118` `1-Mb` blks) | `20%` / `chr9p` | `30%` / `chr9q` | `chr1–7,11–22,X,Y` (`Puffin` train) |
| **#5B Control** (`NON-GATING`) | Basu 2021 Loop-seq Random Library (`DNAcycP` vs `DNAcycP2`) | `>=70%` seq cluster | `10%` | `40%` (`N=5,029`) | `20%` | `30%` | Basu Tiling (`IN-SAMPLE`) |
| **#4, #5A, #6** (`DEFERRED/LOCKED`) | Tier-2 `Enformer/Borzoi/Malinois`, `GSE296340`, `Ribonanza`, `Ribo-seq` | Never touched / staged in Stage 1 | — | — | — | — | `0` files downloaded (`24/24` `splits/SHA256SUMS.txt` OK) |

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Repository Map
- `src/weft_audit/glm_floors.py` (13 KB): `encode_seqs`, `composition_basis_12df`, `order1_design`, `glm_residuals_weights`, `_fit_ridge_glm_offset`, `make_quantile_strata`.
- `src/weft_audit/cluster_test.py` (16 KB, frozen at `4ea8151`): `_hotelling_wild_bootstrap`, `_block_scores_order1` (with `Q_1a` Floor-1A QR projection), `_block_scores_order2` (with `[order1, C_12df]` QR projection), `dd_loss_wild_bootstrap`.
- `src/weft_audit/booster_and_power.py` (11 KB): `solve_ncp_80`, `compute_mde_80`, `compute_power_certificate`, `nested_cv_sparse_booster`, `_nb_loglik_bits`.
- `pilot/cp0a_*`, `pilot/cp0b_run_nulls.py`, `pilot/cp1_habitat{1,2,3}_*.py`, `pilot/cp1_habitat3_steer31_attribution.py`, `pilot/cp1_gate_b_summary.py`.

### Critical Non-Obvious Engineering & Statistical Traps Solved
1. **MFASS Power Mirage & Adjacent-Gene Correlation:** Paralog-free MFASS collapsed to `N_eff = 161.2` (`<< 2,000`), forcing replacement with GTEx v8 SpliceMap. On SpliceMap `chr1`, Suite 7a revealed lag-1..3 adjacent-gene spatial correlation (`Tr(S_5Mb)/Tr(S_gene) = 1.085 vs 0.956`), resolved by unifying into intact-gene `2-Mb` blocks (`blk2mb`).
2. **Floor-1A Leakage into Floor 2 (`suite1_bernoulli = 21/200`):** Fixed at `4ea8151` by projecting Floor-2 `Phi_c` orthogonal to `C_12df` via weighted QR (`project_floor1a=True`).
3. **Random-Fold Leakage inside Nested-CV Booster (Steer 29):** Block-shuffled folds leaked spatially correlated residuals; contiguous-block CV folds calibrated `R=50` null (`gaussian -0.000508` vs leaky oracle `+0.000104`, `t=4.132`).
4. **Habitat #2 Block-Local Centering (`100-kb × alt_slot`):** Avoids cross-block coupling while removing smooth megabase mutation-rate domains; `1.69e-14` parity verified.
5. **Synthetic Plasmid Junction + Domain-Shift Mirage (Steer 31):** `dd-Booster` initially pooled features across models creating an `eta0` pool leak; clean 1-feature `dd-pred` (`+0.00021 / +0.00095`) + decomposition into `B0..B4`, junctions (`+17/+35`), and interior (`+18..+34`) exposed the artifact.

---

## 5. Verified Quantitative Results & Audit Ledger

### Gate A Calibration (`results/cp0b_null_suites_final.json`, `4ea8151`)
- **`GATE_A_PASS: true`** (`0` `R=500` expansions):
  - `REAL` nulls (`11/11` PASS): `102 / 2,200 = 0.0464`, pooled median `λ̂ = 1.0178`, `7/7` broken oracles failed.
  - `SEMI-SYNTHETIC` nulls (`12/12` PASS): `101 / 2,400 = 0.0421`, pooled median `λ̂ = 1.0076`, `12/12` broken oracles failed.
  - `Check 8` `MDE_80%` (`6/6` PASS at `R8=200`); `Steer 29` Booster null (`STEER_29_PASS: true`).

### Gate B Primary & Control Outcomes (`results/cp1_t1_gate_b_summary.json`, `DEV` Only)
| Arm | `R²_CAL` / `ΔLL_CAL` | `DEV` Residual & Booster Outcome | Verdict |
|---|---|---|---|
| **#1 GTEx SpliceMap (`5'ss` / `3'ss`)** | `Pangolin` `0.4066 / 0.5385` | `Pangolin` Booster `ΔR² = 0.00000 / -0.00005` (`±20 bp`); `-0.00028 / -0.00016` (`±100 bp`). Paired `dd-loss`: `Pangolin > SpliceAI` `+0.0457 / +0.0569` | **`FAIL`** (`Cond 3/4`: locally saturated) |
| **#2 1000G Germline (`Baymer`, `chr22`)** | `+0.01279 bits/site` | Floor 2/3 FWER `p = 0.0005` (`17` / `16` hits); `v2` 6-class Booster **`+0.000557 bits/site`** (`+14,058` OOF bits, `floor1_share = 0.2077`) | **`FAIL`** (`0.000557 < 0.002` bar) |
| **#3 HARPE DPR (`Puffin` vs `ProCapNet`)** | `0.2213 / 0.1737` | Floor-3 flags `78/171` & `86/171`; Booster above `B0`: `+0.03425 / +0.03874`; `chr8` PRO-cap (`N=1,078`): `0` Floor-2 hits | **`PASS` rule, FAILS Steer 31** |
| **#5B Basu Loop-seq** (`N=5,029`) | — | `DNAcycP2` Floor-2 flags `pos 0, 20`; paired `dd-resid` flags `10` pos (`p=0.0005`) | **Inconclusive / suggestive** |

### Steer 31 HARPE DPR Attribution (`results/cp1_habitat3_steer31_attribution_dev.json`, `N = 121,930`)
| Component | `Puffin` | `ProCapNet fold_3` | Ensemble | Finding |
|---|---:|---:|---:|---|
| `R²_DEV` at `B4` (`Order-1 + 15 pos-indep dinuc + cubic`) | `0.29040` | `0.28220` | `0.29174` | ~22–25% of raw pair residual is composition + link |
| Pair Booster above `B4`: **All `sep<=4` (`66` pairs)** | `+0.02681` | `+0.03199` | `+0.02652` | — |
| **Junction ONLY (`+17` or `+35`, `8` pairs)** | `+0.01172` | `+0.01096` | `+0.01193` | **~40% sits on plasmid backbone junctions** |
| **Strictly Interior (`+18..+34`, `58` pairs)** | `+0.01591` | `+0.02121` | `+0.01548` | `corr(pair_cov_int) = 0.9588` (**96%+ shared identically**) |
| Clean 1-feat `dd-pred` (other model's `eta0`) | `+0.00021` | `+0.00095` | — | Minimal model-specific rescue |
| **Endogenous Transfer (`chr8` K562 PRO-cap, `N=1,078`)** | **`r = -0.0620`** (`ΔR² = -0.00066`) | **`r = -0.0449`** (`ΔR² = -0.00040`) | — | **Zero positive transfer to real genomic promoters** |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Cause (Standing Rule 10 Scope Lesson):** Modern in-domain convolutional/deep sequence models (`Pangolin`, and structurally `Enformer`/`Borzoi`/`ChromBPNet`/`Malinois`) already saturate local fixed-offset nucleotide and short-range pair syntax near the noise floor when trained on large endogenous data. Fixed-offset residual scanning only fires strongly on constrained lookup tables (`Baymer`, rare SNV base rates cap bits/site below `0.002`), cross-domain synthetic plasmid assays (`HARPE`), or head-to-head model contrasts (`dd-audit`).
- **Reusable Assets:** `src/weft_audit/` (`cluster_test.py` @ `4ea8151`, `glm_floors.py`, `booster_and_power.py`) is an audited, `23/23` calibrated Stage-1 cluster-sandwich + QR-orthogonalized + contiguous-CV Booster statistical library usable for any future genomic residual diagnostic.

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** shifting from fixed-offset `(pos_i, pos_j)` residual scanning to:
1. **Translation-invariant motif cooperativity / spacing grammar** or **long-range distal enhancer attenuation** (`1–100 kb`), **or**
2. **Allelic variant effect directionality (`eQTL` / `MPRA` alt-vs-ref)** or **cross-assay / cross-cell-type domain-shift attribution** (e.g., plasmid MPRA vs endogenous chromatin).

### First Steps to Reconstruct
1. Import `src/weft_audit/` (`4ea8151`) as the calibrated cluster-sandwich + QR-orthogonalization inference backend.
2. Replace fixed-offset `(pos_i, pos_j)` design matrices in `order1_design`/`_block_scores_order2` with translation-invariant motif-pair or variant-contrast features while keeping strict `CAL`-fit / `DEV`-test separation and Steer 31 endogenous cross-transfer checks.
3. Preserve all `VAL_DEV` and `VAULT_FINAL` seals in `splits/SPLIT_PROTOCOL.md` (currently 100% intact).
