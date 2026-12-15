# Track Kill Report — `cld834s1_hiporec_single_mol_5mc` (`DROPPED` at `v0.2`, `DEV` Only)

- **Verdict:** **`DROPPED` (`v0.2` Fast-Kill)** on `2026-12-15` after exhaustive `DEV` anti-mirage stress-testing across all `2,087 / 2,087` `DEV` Human PFC (`BA10`) `sn-m3C-seq` nuclei (`GSE130711`).
- **Vault Hygiene:** `VAL_DEV` (`1,057` nuclei) and `VAULT_FINAL` (`1,094` nuclei) remained **100% sealed, uningested, and untouched** (`manifest_gse130711_split.tsv` SHA256 `95e5ade57aaaa8970ba72711dfe5eb71c91b6b9734c4b5b46a7fd9904e7b00f7`).
- **`QEC-08` Guardrail:** Zero contact with `encode_k562_crispri_porec_and_merfish` (`POISONED_TRAP`).

---

## 1. Track Arc (`Phase 0 -> v0.05 -> v0.1 -> v0.2`)

1. **Phase 0 & Option B Pivot:** Opening literature harvest (`LITERATURE_INDEX.md`) identified two fatal ceilings in `HiPore-C` (`GSE202539`) processed files: read-level `5mC` calls are `chr8`-only (no *trans* `m_W`) and lack basecalls/SNVs for allele phasing (`SHARPEN / PIVOT NEEDED`). With O.J.R.'s approval, the track pivoted to **Option B** — genome-wide single-nucleus `sn-m3C-seq` (`GSE130711`, `4,238` PFC nuclei across `UMB5577` & `UMB5580`) — streaming all `2,087` `DEV` nuclei into binary `.sm3c.gz` shards (`12.72 GB`, `100%` QC pass, zero disk ASCII intermediate).
2. **`v0.05` & `DATA_QC` (`results/DATA_QC.md`, `results/v005_summary.json`):** `DEV` QC exposed strong within-cell `50 kb` MNAR coupling between `log1p(CG_cov)` and `log1p(contact_degree)` (**median `r = 0.3980`, mean `r = 0.3798`**) and donor `mCH` shift (`UMB5577 = 0.0307` vs `UMB5580 = 0.0175`). `v0.05` top distal pairs were null at `50 kb` (`mCG` `EmpZ = +0.16..+0.89`) and showed an unexpected negative product shift in `100 kb Neuron` (`mCG E1 = -5.82 Z, E2 = -3.05 Z`).
3. **`v0.1` Diagnostic Dissection (`go_snm3c/cmd/v01_dissect`, commit `3d60bfc`, `163.7s`, `4.14 GiB` RSS):**
   - Proved the `v0.05` `100 kb` anomaly was a compound artifact: *(a)* `E2` `1:8` without-replacement matching saturated at high contact rates and 1D `permBuckets` failed to equalize exact `(covA, covB)` binomial shot noise (`LogVarRatio = -0.18..-0.56`, `EmpZ = -15..-55`), flipping `Neuron mCH Delta_Prod` to `-9.62 Z` while `Delta_Corr` stayed positive (`+5.43 Z`, inflated by Spearman attenuation); and *(b)* `100 kb mCG` anti-correlation (`-13.81 Z`) resided almost exclusively in `100–250 kb` adjacent/1-gap bins, replicated identically in **`Glia` (`-12.31 Z`)**, and disappeared completely at `> 250 kb` (`EmpZ = -0.34, -0.70`).
   - Surfaced a provisional regulatory hit at `25 kb` (`ExpC_25kb_U2_Loop_OE2`): `mCG` `E2 Delta_Prod = +3.65 Z`, `Delta_Cov = +3.38 Z`, `Delta_Corr = +2.93 Z` and `mCH E2 Delta_Corr = +3.13 Z` (`UMB5577` & `UMB5580` both `+`, vs `25 kb U2_Bg_OE1` null `-1.13..-1.32 Z`), gated explicitly on surviving an exact anti-mirage caliper stress-test (`v0.2`).

---

## 2. Definitive `v0.2` Falsification (`go_snm3c/cmd/v02_caliper`, `results/v02_caliper.md`)

`v0.2` (`142.2s`, `2.85 GiB` max RSS across all `2,087` `DEV` shards, `100` synchronized cell-rank pair-flip nulls) deployed four simultaneous debiasing controls:
1. **Joint Clustering & Leave-Bin-Out Chromosome Drift (`m_W`):** `35` joint `100 kb` PCs (`20 mCH + 15 mCG`, `R3_Joint` `K=36`) and fixed Neuron/Glia boundary `0.01650` (`R2_Fix`: `1,067` Neu / `1,020` Gli; `R3_Joint`: `1,054` Neu / `1,033` Gli), recovering Cluster 11 low-mCH neurons, plus Ridge leave-bin-out `chr m_W` residualization in `R3_Joint`.
2. **Exact 1:1 4D Caliper Matching (`(logCovA, logCovB, zDeg, zGmc)` within `(Cluster, Donor)`):** `E2_Pair_025` (`|dLogCov| <= 0.25, |dZ| <= 0.75`) and tighter `E2_Pair_012` (`|dLogCov| <= 0.12, |dZ| <= 0.50`), collapsing `MeanInvCovDiff` **`~210×`** (`-1.11e-2 -> -5.29e-5`) and `LogVarRatio` **`~7.4×`** (`-0.195 -> -0.026`).
3. **Hat-Matrix DoF-Corrected Binomial Shot-Noise De-Attenuation (`Delta_Corr_Bio`):** Uses exact `tr(H)` from `solveRidgeBetaAndTrace` so residual shot noise `(1 - tr(H)/N) * p(1-p)/cov` is subtracted from both `C=1` and `C=0` sample variances (`Delta_Corr_Bio`, `LogVarBioRatio`).
4. **Synchronized Cell-Rank Pair-Flip Randomization:** Preserves shared-cell / shared-anchor cross-pair covariance in `NullSD` with exact `NullMean ≈ 0`.

### Evidence Killing Every Apparent Signal

| Hypothesis / Arm (`200 kb–2 Mb` unless noted) | `E1_Ref` (`Bio Z`) | `E2_Pair_025` (`Cov Z` / `Corr Z` / `Bio Z`) | `E2_Pair_012` (`Cov Z` / `Corr Z` / `Bio Z`) | Verdict |
|---|---:|---:|---:|---|
| **`Res_25kb_R3_U2_Loop_OE2_mCG`** (`2,999` pairs) | `+1.76` | `+2.14` / `+1.19` (`p=0.257`) / **`+1.11`** (`p=0.307`) | **`-1.00` / `-1.77` / `-0.94`** (`p=0.317`) | **KILLED (flips negative at tighter caliper)** |
| `Strat_25kb_Loop_LowCov_mCG` (`1,500` pairs) | `+1.29` | **`+2.98`** / `+1.91` / `+1.48` | `+0.64` / `-0.42` / `-0.09` | Signal isolated purely to low-cov tail |
| **`Strat_25kb_Loop_HighCov_mCG`** (`1,499` pairs) | `+1.14` | **`-0.15` / `-0.03` / `+0.22`** | **`-1.63` / `-1.40` / `-0.77`** | **Exact zero in well-sampled bins** |
| **`Strat_25kb_Loop_MinCovHi_mCG`** (`cov>=10`, `2,974`) | `+1.50` | `+0.90` / `+0.62` / `+0.46` | **`-1.55` / `-1.79` / `-0.70`** | **Zero once `cov < 10` tail excluded** |
| `Res_10kb_R3_U2_Loop_OE2_mCG` (`2,981` pairs) | `+2.37` | `+0.51` / `+0.66` / **`-0.86`** | `+0.32` / `+0.92` / `+0.42` | **KILLED (`E1` mirage)** |
| `Res_50kb_R3_U2_Loop_OE2_mCG` (`2,998` pairs) | `+0.02` | `-0.33` / `-0.52` / **`+0.09`** | `+0.28` / `+0.34` / `+0.82` | **KILLED (pure null)** |
| **`Res_25kb_R3_U2_Loop_OE2_mCH`** (`Neuron`, `2,999`) | `+3.44` (`Corr +4.53`) | `+2.18` / `+1.75` / `+1.71` (`p=0.089`) | **`+1.39` / `+0.85` (`p=0.396`) / `+0.85` (`p=0.406`)** | **KILLED (collapses under `0.12` caliper)** |
| `Strat_25kb_Loop_HighCov_mCH` (`1,499` pairs) | `+2.24` | `+1.97` / `+1.67` / `+1.78` | **`+0.33` / `+0.39` / `+0.65`** (`p=0.525`) | **Null in well-sampled `mCH` bins** |
| `Res_10kb_R3_U2_Loop_OE2_mCH` (`2,998` pairs) | `+7.14` | `+4.10` / `+4.88` / `+3.62` | `+3.23` / `+2.07` / **`+0.71`** (`p=0.436`, `D5580=-0.018`) | **Sparse-bin (`10 kb`) 1-fragment bleed** |
| **`Ctrl_25kb_Glia_OwnLoops_OE2_mCH`** *(Neg Ctrl)* | `+3.36` | **`+2.41` / `+3.79` / `+2.86`** (`p=0.0099`) | **`+2.04` / `+4.26` / `+3.10`** (`p=0.0099`) | **SMOKING GUN: Glia >> Neuron!** |
| **`Ctrl_25kb_Glia_OwnBg_OE1_mCH`** *(Non-Loop Neg Ctrl)* | `+2.47` | `+1.81` / `+1.46` / **`+2.61`** (`p=0.0099`) | **`+1.87`** (`Prod +2.27`) / `+1.60` / **`+2.20`** (`p=0.0495`) | **SMOKING GUN: `O/E <= 1` Glia bg positive!** |
| **`Ctrl_25kb_Glia_at_NeuronLoops_mCH`** *(Neg Ctrl)* | `+2.81` | `+1.96` / `+2.76` / `+2.27` | `+1.45` / **`+3.26` / `+2.16`** (`p=0.0396`) | **No Neuron or loop specificity** |

### Physical / Statistical Anatomy of the Three Killed Mirages
1. **`mCG` Coupling Was a Pure Coverage / `LowCov` Artifact:** Before 4D matching, `C=1` cells had systematically higher bin coverages (`MeanInvCovDiff = -1.11e-2`) and compressed variance (`LogVarRatio = -0.195`). Tight `0.12` caliper matching and exclusion of low-coverage pairs (`HighCov` / `MinCovHi`) reduced `25 kb mCG` `Delta_Corr_Bio` to `-0.94 Z`, `+0.22/-0.77 Z`, and `+0.46/-0.70 Z`.
2. **`mCH` Coupling Was Bisulfite Non-Conversion on Chimeric Reads:** Glia possess negligible biological `mCH` (`~0.6–1.0%`, dominated by bisulfite non-conversion floor vs Neurons at `3–10%`). Yet Glia showed **far stronger** `E2_Pair_012` `Delta_Corr_Bio` (`+3.10 Z`, `Delta_Corr = +4.26 Z`) than Neurons (`+0.85 Z`), and even **Glia non-loop `O/E <= 1.0` background** hit `Bio = +2.61 Z` (`025`) / `+2.20 Z` (`012`). Whenever a single incompletely bisulfite-converted chimeric 3C fragment bridges bins `(A, B)`, it deposits correlated unconverted cytosines into both anchors simultaneously — inflating `Cov(r_A, r_B | C=1)` loudest against Glia's `~0.7%` baseline and at sparse `10 kb` bins (`E2_Pair_012 Delta_Cov = +3.23 Z` while `Bio = +0.71 Z`). Note also `Res_50kb_R3_U2_Loop_OE2_mCH E2_Pair_012` (`Bio = +2.21 Z` vs `025 Bio = +1.32 Z`, while `50 kb Bg` reaches `+1.33/+1.06 Z`), consistent with the same low-rate chimeric bisulfite read-sharing without biological loop specificity.
3. **Minor First-Order `Delta_Mean1st` (`~0.01–0.2%`):** Contacting bins show small positive `mCG` (`+1.92e-3` at `25 kb`, `flipping negative -4.86e-3` at `10 kb`) and small negative `mCH` (`-1.09e-4`) shifts that also appear in Glia (`Ctrl_25kb_Glia_OwnLoops_OE2_mCG E2_025 M1 = +3.35 Z`, `mCH M1 = -2.61 Z`) and `50 kb` background (`M1 = +4.29 / -3.10 Z`), reflecting `DpnII`/open-chromatin cut-site accessibility rather than distal epigenomic coupling.

---

## 3. Salvaged Outputs & Institutional Memory

- **Harvested Pure-Go Kernel (`P-193` `Caliper-DeAtten`, `REUSABLE_KERNEL`):** Extracted the standalone debiasing & calibration toolkit into [`kernels/go/p193_caliper_deatten/`](../../kernels/go/p193_caliper_deatten/caliper_deatten.go) (`MatchCaliper1to1`, `SolveRidgeBetaAndTrace`, `ComputeDeAttenStats`, `SyncCellRankPermutations`, `EvalSyncPairFlipNull`, verified by 5 unit/oracle tests with `-race`), registered as `P-193` in [`docs/triage/PRIMITIVES_REGISTRY.md`](../../docs/triage/PRIMITIVES_REGISTRY.md) (`NOVEL_METHOD_COUNTER`: `3 / 5 -> 4 / 5`).
- **Dataset Atlas Upgrade:** Updated [`docs/datasets/cards/sn_m3c_seq_human_pfc_gse130711.md`](../../docs/datasets/cards/sn_m3c_seq_human_pfc_gse130711.md) to `depth: L2_PROBED`, `verdict: SATURATED_SCOOPED` (logging strictly `DEV` findings).

---

## Post-Kill Dataset Salvage & Spinoff Reflection

- **Verdict:** **`NO_VIABLE_SPINOFF`** — `GSE130711` (`N = 2` adult male donors, `2019` `hg19`) is biologically saturated at the cell-type and pseudobulk DMR-loop level (already resolved in Lee *et al.* 2019 and superseded by Tian *et al.* *Science* 2023 `517k`-nuclei human brain `snm3C-seq3` atlases). Within-subtype single-nucleus contact-conditioned `5mC` covariance across autosomal bins is fundamentally blocked by three structural ceilings observed directly in `DEV`: *(1)* strong within-cell open-chromatin `MNAR` coupling between bin depth and contact degree (`median r = 0.3980`), *(2)* extreme per-nucleus single-locus binomial shot noise across `10–50 kb` bins (`70–90%` technical variance), and *(3)* physical single-fragment bisulfite non-conversion co-occurrence on chimeric 3C fragments bridging `(A, B)`, which fakes correlated `mCH` even in non-neuronal Glia and `O/E <= 1.0` background. Any future return to single-molecule `3D × 5mC` biology should skip bisulfite 3C altogether and instead require **native unamplified long-read concatemer sequencing (`HiPore-C` / `Pore-C`) with genome-wide read-level `5mC` + haplotype-resolved SNV calls** (not released in `GSE202539` processed tables) — deploying `P-193` `Caliper-DeAtten` + read-level shared-fragment exclusion from Day 0.
