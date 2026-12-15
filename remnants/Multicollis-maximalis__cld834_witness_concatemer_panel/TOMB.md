# `TOMB.md` — `Multicollis-maximalis__cld834_witness_concatemer_panel`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.1` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld834_witness_concatemer_panel`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld834_witness_concatemer_panel`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld834_witness_concatemer_panel` (`P-192` `Witness-SPRITE` / `Witness-Concatemer`, `AvsB A+A syn150`: `P-05 + P-140`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c`
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at `SANDBOX v0.1`)
- **Original Footprint:** `1,871,336` bytes (`~1.78 MB`; `17` Go files `~206 KB`, `9` Python scripts `~59 KB`, `results/` `~1.54 MB`, docs `~35 KB`, `12` split manifests)
- **Vault Status:** `VAL_DEV & VAULT_FINAL = 100% SEALED UNTOUCHED` across all `4` split axes (`QEC-08` `encode_k562_crispri_porec_and_merfish` never touched)
- **Harvested Primitive (`P-192`):** Extracted intact outside this workspace to `kernels/go/p192_witness_schur/` (`schur.go`, `witness.go`, `zwitness.go`, `p192_test.go`)
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise (`P-192` `Witness-SPRITE`):** Detect genuine **3-way cooperative higher-order chromatin/RNA hubs** $(A, B, C)$ in multi-way split-pool (`RD-SPRITE` / `DNA-SPRITE`), concatemer (`HiPore-C`), slice (`4DN GAM`), and single-cell multiome (`NeurIPS BMMC`) data by removing global nuclear-body collider confounding (`speckles`, `LADs`, `nucleoli/rRNA`, cell types, cluster cardinality $k = |C|$) without conditioning on collider vertices:
  1. **Distant Witness $k_W$ Stratification:** Count cluster cardinality strictly on **distant *trans*, non-speckle, non-LAD (`SON TSA-seq` / `LMNB1 DamID`-masked) genomic bins + distant RNAs** inside fixed-width bins up to `2048+`, explicitly preserving `k_W == 0`.
  2. **Latent Vector Witness $Z_W$:** Randomized TF-IDF LSI (`rank = 8`, `K = 10`) over distant chromosomes × RNA bodies.
  3. **Discrete-Lattice Exact/Saddlepoint $2^3$ Schur Profile LRT:** Exact log-linear 3-way odds ratio `Theta` and continuity-corrected $2^3$ Schur profile likelihood ratio test stratified over `(k_W, Z_W)`.
- **Pre-Registered Payoff Gates (`v0.1`):**
  1. Suppress *trans* null FWER (`alpha = 0.05`) near nominal across mega-clusters where `Pooled`, `2/(k-1)`, `Chromunity`, `Hyperloop`, and `Cicero` inflate to `0.23–1.00`.
  2. Predict downstream biological function: (`Path 2`) `mESC 10min 5EU` nascent splicing efficiency beyond Bhat et al. (*Nature* 2024) `2/(N-1)` speckle proximity, and (`Module A`) within-cell-type cis 3-way `(E1, E2, P) -> scRNA` enhancement in `NeurIPS Multiome`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Cohorts Audited (`DEV` Only, Line-1 Excluded):**
  - `H1 hESC DNA-SPRITE` (`GSE247833`): `3,090,232` total / `1,552,293` `DEV` clusters (`chr2 k_W==0 = 89.90%`, `53` `DEV` triplets `>=5`).
  - `mESC DMSO / ACTD RD-SPRITE` (`GSE151515` + `5EU`): `13,731,634` clusters (`3.91M` `DEV`; `28.34% rRNA/snRNA`; `403 DEV 5EU` genes `n_111 >= 5`; `DMSO 651,745` vs depth-matched `ACTD 651,745`).
  - `NeurIPS 2021 BMMC Multiome` (`GSE194122`): `21,196` `DEV` nuclei across `5` donors (`21` cell types, `1,000` cis `(E1, E2, P)` triplets).
  - **Pruned in `v0.05`:** `H1 hESC RD-SPRITE` (`GSM8173720`, `0/2300` `chr22` triplets `>=5`), `4DN GAM` (`4DNFIWCHRXDV` `404` / `4DNFIR8UXNK2` `352` / `4DNFIIYMLBGX` `335` NPs, `0%` `k_W==0`, `med 933 windows/NP`, `rho = -0.074` vs SPRITE), `HiPore-C` (`GSE202539` `GM12878_FC1` `6.81M` `DEV` reads, `88.2%` `k_W==0`, finite-fragment `mean H1 theta = -0.352`, only `3/467` cis 1 Mb calls); `Fiber-seq` (`PRJNA1233341`) & `CHARM` (`GSE303006`) pruned in Stage-2B.
- **Split & Vault Protocol (`splits/SPLIT_PROTOCOL.md`, Salt `"cld834_witness_concatemer_panel_v1"`):**
  - `hg38_chrs` (`10 DEV / 6 VAL_DEV / 6 VAULT_FINAL`; distant `k_W` strictly from `DEV_chrs \ {c}`), `mm10_chrs` (`9 / 5 / 5`), `multiome_donors` (`5 / 2 / 3`), `hiporec_flowcells` (`6 / 2 / 3`); all `12` manifest SHA256s preserved; `0` overlaps; `pkg/vault/vault.go` `O_CREAT|O_EXCL|O_NOFOLLOW`; RNG `19220261215`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python Prep (`scripts/`):** `stage2b_triage.py`, `stage2b_followup.py`, `build_splits.py`, `bw_to_tsv.py`, `extract_dev_multiome.py`.
- **Pure-Go Engine (`go_p192/`, `v0.1` `136.72 s`, `2,454.8 MB` Peak RSS):**
  - `pkg/vault/vault.go`, `pkg/witness/witness.go`, `pkg/zwitness/zwitness.go`, `pkg/schur/schur.go` (reused in `kernels/go/p192_witness_schur/`), `pkg/baselines/baselines.go` (`Pooled`, `2/(k-1)`, `SelfK`, `Chromunity`, `Hyperloop`, `Cicero`).
  - `cmd/eval_v01/{main.go, common.go, rdsprite_v01.go, multiome_v01.go}` + `cmd/eval_harness/` (`v0.05`).

**Non-Obvious Structural & Mechanistic Trap (`L06`):**
- **Conditioning Out the True Causal Pairwise Mediator:** In Bhat et al. (*Nature* 2024), pairwise nuclear speckle proximity (`DNA–snRNA` contact density) *is* the causal physical mediator boosting co-transcriptional splicing (`mESC 10min 5EU`). Forcing a `2^3` Schur profile test (`DNA × RNA × snRNA`) conditioned on `(k_W, rRNA)` asks for **residual 3-way synergy strictly above `2`-way `DNA–snRNA`**, throwing away the actual biological signal (`-0.0330` vs `+0.0753`)!

---

## 5. Verified Quantitative Results & Audit Ledger

### 1. Collider Calibration Victory (`v0.1`, *trans* Null FWER at `alpha = 0.05` & PolII Ablation)

| Cohort / Test | `ZW_Schur_ExactSP` (`P-192`) | `Pooled` | `2/(k-1)` | `Hyperloop` / `Chromunity` / `Cicero` |
|---|---:|---:|---:|---|
| **`H1 DNA-SPRITE` non-speckle** (`1.55M`) | **`0.000`** | `0.228` | `0.240` | `Hyperloop = 0.304` |
| **`H1 DNA-SPRITE` high-speckle** | **`0.010`** | `0.330` | `—` | `Hyperloop = 0.340` |
| **`mESC DMSO` `trans` null** (`3.91M`) | **`0.012`** (`pos=0.000`) | `1.000` | `0.932` | `1.000` (`SelfK = 0.796`) |
| **`DMSO -> ACTD` Top-50 PolII hubs** (`720` triplets) | **`Theta_ACTD = -0.667`** (`74% <= 0`) | `-0.163` (`62%`) | `+0.676` (`26%`) | Deep `mean theta = 8.37 -> -0.667` |

### 2. Biological Falsification (`5EU` Nascent Splicing & `BMMC Multiome`)
- **`mESC 10min 5EU` (`403` `DEV` genes, `n_111 >= 5`):**
  - `ZW_Schur_ExactSP`: *trans* null FWER = **`0.000`**, **yet residualized splicing correlation = `-0.0330`** (chr 95% CI `[-0.0741, -0.0126]`, `rho = -0.121`).
  - `2/(N-1) DNA–snRNA` (Bhat 2024): **`+0.0753`** (`[+0.0442, +0.1137]`, **`rho = +0.243`**); `InvCard_RNA_snRNA = +0.0472` (`rho = +0.220`); `Hyperloop = +0.0708`.
- **`NeurIPS BMMC Multiome` (`21,196` nuclei, `5` donors, `21` cell types):**
  - Unsupervised `ZW_Schur_ExactSP` left *trans* FWER at **`0.108`** (`Oracle_CT_KW = 0.084`). Within cell type (`WithinCT`), every method's cis 3-way `(E1, E2, P) -> scRNA` collapsed around/below zero (`ZW_Schur = +0.0083`, `[-0.0184, -0.0005]`, `1/5` donors; `all_triplets = 0.0074`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** `P-192` is a real statistical breakthrough for split-pool mega-cluster deconfounding (`1.000 -> 0.012` *trans* null), yet died because 3-way `DNA × RNA × snRNA` Schur synergy strips away causal 2-way `DNA–snRNA` speckle mediation, `Multiome` binary `2^3` cis triplets have zero intra-cell-type signal, `4DN GAM` lacks NP resolution (`rho = -0.074`), and `HiPore-C` is `88.2%` `k_W == 0`.
- **Harvested Salvage (`kernels/go/p192_witness_schur/`):** Kept intact outside `workspaces/` (`schur.go`, `witness.go`, `zwitness.go`, `p192_test.go`).
- **Spinoffs:**
  1. `cld834s1_hiporec_single_mol_5mc` (`HiPore-C` `5mC`) — subsequently fast-killed at `v0.2` (see its tomb).
  2. **High-Value Untapped Lead on `RD-SPRITE` (`GSE247833` + `GSE151515`, `RICH_RESIDUAL`):** Replace 3-way Schur with a **2-way `k_W`-stratified Mantel–Haenszel / exact-odds `DNA(locus) × snRNA` (and `RNA × snRNA`)** estimator (`k_W` bins to `2048+`, preserving `k_W == 0`) to test whether it beats Bhat 2024's `2/(N-1)` (`93.2%` *trans* inflation) on nascent `5EU` splicing (`H1`/`MM14`/`HEK293T` untouched).

---

## 7. Resurrection Conditions & First Steps

Resurrect **not** as 3-way Schur on splicing/enhancers, but as the **2-way `k_W`-stratified MH speckle-proximity (`DNA × snRNA`) spinoff**:
1. Reuse `kernels/go/p192_witness_schur/`'s `witness.go` (`k_W` to `2048+` + `rRNA`/chr exclusions) and `zwitness.go` (`Z_W`), swapping `2^3` Schur for 2-way `k_W`-stratified exact log-odds `DNA × snRNA` on untouched `GSE247833` human `H1`/`MM14`/`HEK293T` or fresh `mm10` locus holds (`VAL_DEV`/`VAULT_FINAL` remain sealed).
2. Avoid binary `2^3` `NeurIPS Multiome` co-accessibility and `1 Mb` `4DN GAM` NP slices (`NO_VIABLE_SPINOFF`).
