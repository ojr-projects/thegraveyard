# Kill Report (`KILL_REPORT.md`) — `cld834_witness_concatemer_panel` (`DROPPED at v0.1`)

- **Track ID:** `cld834_witness_concatemer_panel` (`P-192` `Witness-SPRITE` / `Witness-Concatemer`)
- **Final Status:** `DROPPED` (Fast-Kill in `SANDBOX v0.1`, `2026-12-15`)
- **Held-Out Vault Integrity:** `100% SEALED` (`VAL_DEV` & `VAULT_FINAL` never unsealed or read across all 4 split axes; `QEC-08` `encode_k562_crispri_porec_and_merfish` never touched).
- **Harvested Reusable Kernel:** [`kernels/go/p192_witness_schur/`](../../kernels/go/p192_witness_schur/) (exact/saddlepoint lattice-continuity-corrected `2^3` Schur LRT, fixed-width `k_W` bitplane stratification preserving `k_W == 0`, and distant-chromosome TF-IDF randomized LSI `Z_W` vector witness).

---

## 1. Why `cld834` Was Killed (Hard Empirical Anatomy Across `v0.05` + `v0.1`)

`v0.1` (`136.72s`, Peak RSS `2454.8 MB`, [v01_summary.json](results/v01_summary.json)) proved that the mathematical collider-control engine works as advertised on split-pool mega-clusters—**yet failed both biological orthogonal payoff gates across every tested cohort**:

1. **Statistical Collider Victory (`RD-SPRITE` Split-Pool Mega-Clusters):**
   - Extending `k_W` absolute bins up to `2048+` paired with distant-chr compartment × RNA-body `Z_W` and discrete-lattice continuity-corrected exact/saddlepoint `2^3` Schur LRT crushed *trans* null FWER (`alpha=0.05`):
     - `H1 DNA-SPRITE` (`1.55M` clusters + `SON TSA-seq`/`LMNB1 DamID` masks): **`0.000`** non-speckle (`vs 0.228 Pooled`, `0.240 2/(k-1)`, `0.304 Hyperloop`) and **`0.010`** high-speckle decoys (`vs 0.330 Pooled`, `0.340 Hyperloop`).
     - `mESC DMSO` (`3.91M` clusters): **`0.012`** (`pos=0.000`) down from `0.200` in `v0.05`, vs **`1.000`** (`Pooled`, `Chromunity`, `Hyperloop`, `Cicero`), `0.932` (`2/(k-1)`), and `0.796` (`SelfK`).
     - Depth-matched `DMSO (651,745)` -> `ACTD (651,745)` uncoupled cis PolII ablation (`720` triplets): Top-50 `ZW_Schur` hubs (`mean theta DMSO_sub = 8.37`) dropped to `mean Theta_ACTD = -0.667 [-1.036, -0.205]` (`74%` abolished `theta <= 0`) vs `Pooled = -0.163 [-0.562, +1.490]` (`62%`) and `2/(k-1) = +0.676` (`26%`).

2. **Biological Falsification — Why `3-Way Schur | Z_W` Lost Downstream Functional Payoff:**
   - **Path 2 (`13.73M` `mESC` clusters, `403` `DEV 5EU` genes `n_111 >= 5` -> `10min 5EU` nascent splicing):**
     - `ZW_Schur_ExactSP` controlled the *trans*-gene null cleanly (`0.000` vs `Pooled=0.576`, `2/(N-1)=0.120`), **but lost decisively on gene-level residualized splicing efficiency**: `ZW_Schur_ExactSP = -0.0330` (chr 95% CI **`[-0.0741, -0.0126]`**, `rho = -0.121`), whereas Bhat et al. (*Nature* 2024)'s simple pairwise **`2/(N-1) DNA–snRNA`** speckle proximity score won cleanly at **`+0.0753` (`[+0.0442, +0.1137]`, `rho = +0.243`)**, followed by `InvCard_RNA_snRNA` (`+0.0472`, `rho = +0.220`) and `Hyperloop` (`+0.0708`, `rho = +0.174`).
     - **Root biological mechanism:** In Bhat (*Nature* 2024), **nuclear speckle proximity (`DNA–snRNA` pairwise contact density) itself IS the causal mediator** accelerating co-transcriptional splicing. Conditioning away `k_W` + `rRNA` and isolating *pure 3-way synergy over and above pairwise `DNA–snRNA` & `RNA–snRNA`* strips away the exact pairwise biological signal!
   - **Module A (`NeurIPS 2021 BMMC Multiome`, `21,196` nuclei, `5` donors, `21` cell types, `1,000` cis `(E1, E2, P)` triplets):**
     - Unsupervised `ZW_Schur_ExactSP` (`rank=8, K=10` distant-chr LSI × `k_W`) left *trans* null FWER at **`0.108`** (even ground-truth `Oracle_CT_KW` got `0.084`), AND once BMMC cell-type composition is controlled (`WithinCT`), every method's cis 3-way `(E1, E2, P)` -> same-nucleus `scRNA` boost collapsed around/below zero (`ZW_Schur = +0.0083`, donor CI **`[-0.0184, -0.0005]`**, `1/5` donors; `all_triplets = 0.0074`).
   - **Pruned in `v0.05`:**
     - `4DN GAM` (`335` mESC NPs): zero cross-protocol concordance (`rho = -0.074`) with `mESC DMSO RD-SPRITE` and minimal collider (`Pooled = 0.040`).
     - `HiPore-C GM12878_FC1` (`6.81M` DEV reads): narrow concatemer order (`88.2%` `k_W==0`), negative finite-fragment polymer interaction (`mean H1 theta = -0.352`), only `3/467` cis `1 Mb` calls, and `2/k` slightly led `H1` concordance (`0.368` vs `0.327`).
     - `Fiber-seq` (`PRJNA1233341`, `STALLED_BULKY`) & `CHARM` (`GSE303006`, `BULKY_SPARSE`) pruned in Stage-2B.

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

> *Mandatory question (`AGENTS.md` §3.4): "Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

Grounded strictly in `DEV` observations, `DATA_QC.md`, `v0.05`, and `v0.1` anatomy (zero `VAL_DEV`/`VAULT_FINAL` outcome peeks):

1. **Already Spun Off (`HiPore-C GSE202539`) -> [`cld834s1_hiporec_single_mol_5mc`](../cld834s1_hiporec_single_mol_5mc/TRACK_BRIEF.md):**
   - `1 Mb` contact counting on ONT concatemers fails to differentiate from `2/k` due to narrow `k` (`p90=3`) and finite-slot competition (`theta < 0`). Instead, joining `GM12878_FC1..FC7` alignments to `GM12878_chr8_MethyC_context.txt.gz` directly tests **within-molecule `5mC` coordination across ligated distal CREs**, conditioned on distant/*trans* same-read `5mC` drift (`m_W`) and `NA12878` phased `ASM`. (Clean fresh salt `cld834s1_hiporec_single_mol_5mc_v1` already kicked off.)

2. **High-Value Salvage Lead on `RD-SPRITE` (`GSE247833` + `GSE151515`) -> *2-Way `k_W`-Stratified Speckle-Proximity Estimator (`RICH_RESIDUAL`)*:**
   - **What `v0.1` unexpectedly revealed:** `2/(N-1)` `DNA–snRNA` was the strongest splicing predictor (`+0.0753`, `rho = +0.243`), *while* `2/(N-1)` suffered `12%–24%` *trans* false-positive inflation (`93.2%` on `mESC` DNA) that `k_W`-stratification cleanly reduced (`1.000 -> 0.012`). Notice why `cld834` failed on `5EU`: we forced a **3-way Schur interaction (`DNA × RNA × snRNA`)** that *conditioned out* the 2-way `DNA–snRNA` term!
   - **Concrete spinoff proposal:** Replace the 3-way Schur interaction with a **2-way `k_W`-stratified Mantel-Haenszel / exact-odds `DNA(locus) × snRNA` (and `RNA(gene) × snRNA`) estimator** excluding target-chr & `rRNA` colliders (`k_W` edges up to `2048+`, `k_W == 0` intact), testing whether 2-way `k_W`-stratified speckle proximity beats Bhat 2024's `2/(N-1)` normalization on nascent `5EU` splicing and intron/exon efficiency.
   - **Split hygiene:** Because `cld834` explored `mESC DMSO` (`GSE151515`) `DEV` chromosomes for `5EU`, any follow-up track MUST evaluate on untouched human `H1` / differentiated `MM14` / `HEK293T` (`GSE247833_60hr.all.clusters.txt.gz`) or lock an independent fresh gene/locus holdout salt (`VAL_DEV`/`VAULT_FINAL` on `mm10` were never unsealed).

3. **Methodological Takeaway on `NeurIPS Multiome` (`GSE194122`) & `4DN GAM`:**
   - **`NeurIPS Multiome`:** Binary single-nucleus 3-way `(E1, E2, P)` co-accessibility within cell types carries near-zero super-additive `scRNA` signal (`0.0074`, `1/5` donor concordance); meaningful analysis requires **continuous pseudobulk/metacell dosage, motif-TF mediation, or cell-state trajectory conditioning** rather than sparse binary `2^3` contingency tables (`OPEN_OPPORTUNITY`, not suited to `P-192`).
   - **`4DN GAM`:** **`NO_VIABLE_SPINOFF`** for `1 Mb` 3-way higher-order interaction testing at current NP counts (`335–404` NPs), where large radial NP slice coverage (`median 933 windows/NP`) dilutes `1 Mb` cis 3-way resolution (`rho = -0.074` vs `RD-SPRITE`).
