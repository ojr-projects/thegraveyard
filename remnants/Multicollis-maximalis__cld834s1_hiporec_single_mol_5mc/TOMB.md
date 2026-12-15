# `TOMB.md` — `Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.2` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld834s1_hiporec_single_mol_5mc`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld834s1_hiporec_single_mol_5mc` (spinoff from `cld834_witness_concatemer_panel`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c` (`v0.1` commit `3d60bfc`)
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at `v0.2` on `DEV`)
- **Original Footprint:** `3,706,097` bytes (`~3.53 MB`; `15` Go files `~268 KB`, manifest TSV `~2.35 MB`, `v0.1`/`v0.2` reports & JSON `~1.03 MB`)
- **Vault Status:** `VAL_DEV (1,057 nuclei) & VAULT_FINAL (1,094 nuclei) = 100% SEALED, UNINGESTED & UNTOUCHED` (`QEC-08` untouched)
- **Harvested Kernel (`P-193` `Caliper-DeAtten`):** Extracted intact outside workspace to `kernels/go/p193_caliper_deatten/caliper_deatten.go` (`NOVEL_METHOD_COUNTER 3/5 -> 4/5`)
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Initial Premise & Phase-0 Option B Pivot:** Originally conceived to test `5mC` epistasis/coordination on ligated distal CREs inside single ONT `HiPore-C` (`GSE202539`) concatemers; Phase-0 audit revealed `GSE202539` processed `5mC` calls are `chr8`-only (no *trans* `m_W`) without basecalls/SNVs. With O.J.R.'s approval, pivoted (`Option B`) to genome-wide single-nucleus `sn-m3C-seq` (`GSE130711`, Human PFC `BA10`) testing whether contacting autosomal genomic bins (`C = 1` vs `C = 0`, `200 kb–2 Mb` at `10/25/50 kb`) carry within-cell-type `mCG` or `mCH` coupling beyond single-locus depth, contact degree, and chromosome methylation drift ($m_W$).
- **Exact `v0.2` Anti-Mirage Mathematics (`P-193` `Caliper-DeAtten`):**
  1. **Joint Methylome Clustering & Leave-Bin-Out `chr m_W` Residualization (`R3_Joint`):** `35` joint `100 kb` PCs (`20 mCH + 15 mCG`, `K = 36`) + fixed Neuron/Glia threshold (`0.01650`) + Ridge leave-bin-out chromosome drift.
  2. **1:1 4D Caliper Matching (`(logCovA, logCovB, zDeg, zGmc)` inside `(Cluster, Donor)`):** `E2_Pair_025` (`|dLogCov| <= 0.25, |dZ| <= 0.75`) and `E2_Pair_012` (`|dLogCov| <= 0.12, |dZ| <= 0.50`).
  3. **Hat-Matrix DoF Shot-Noise De-Attenuation (`Delta_Corr_Bio`):** Uses exact trace $\operatorname{tr}(H)$ from `solveRidgeBetaAndTrace` so residual binomial sampling noise $(1 - \operatorname{tr}(H)/N)\, p(1-p)/\text{cov}$ is subtracted from both `C=1` and `C=0` sample variances (`LogVarBioRatio`).
  4. **Synchronized Cell-Rank Pair-Flip Randomization:** `100` shared-cell-preserving permutations for exact `NullMean ≈ 0`.
- **Falsification Gate (`v0.2`):** Candidate `25 kb Loop OE2` (`mCG` / `mCH`) signals must survive tight `0.12` 4D caliper + `HighCov` stratification + fail to fire in negative-control `Glia` loops and `O/E <= 1` `Glia` background.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Cohort (`GSE130711`, Luo/Lee et al. 2019, `hg19`, `N = 4,238` PFC `BA10` nuclei across donors `UMB5577` 21yo `2,761` & `UMB5580` 29yo `1,477`, batches `181218 / 190305 / 190315`):**
  - `DEV`: **`2,087`** nuclei (`49.2%`: `1,358` `UMB5577`, `729` `UMB5580`) streamed directly into binary `.sm3c.gz` shards (`12.72 GB`, `0` ASCII intermediates; **`2,087/2,087` `100%` QC pass** at `mCCC < 3%`, `cis>=10kb >= 5,000`, `CG_cov >= 100k`).
  - `VAL_DEV`: **`1,057`** nuclei (**SEALED, UNINGESTED**); `VAULT_FINAL`: **`1,094`** nuclei (**SEALED, UNINGESTED**).
- **Split & Vault Protocol (`splits/SPLIT_PROTOCOL.md`):**
  - **Immutable Salt:** `"cld834s1_snm3c_single_nuc_5mc_v1"`
  - **Manifest:** `splits/manifest_gse130711_split.tsv` (`SHA256 95e5ade57aaaa8970ba72711dfe5eb71c91b6b9734c4b5b46a7fd9904e7b00f7`).
  - **Assignment Rule:** `uint64_be(sha256(SALT + ":" + gsm_id)[0:8]) % 4` -> `{0,1} -> DEV`, `2 -> VAL_DEV`, `3 -> VAULT_FINAL`; chromosome axis partitioned (`11 DEV / 7 VAL_DEV / 6 VAULT_FINAL`) with fatal `os.Exit(2)` guard on any sealed nucleus.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Architecture (`go_snm3c/`, zero Python pipeline):**
  - `pkg/shard/shard.go` (`ParseALLCStream`, `ParseContactsStream`, `WriteShardAtomically`) + `pkg/splitguard/splitguard.go` (`AcquireExclusiveLock`).
  - `cmd/ingest_dev`, `cmd/data_qc`, `cmd/v005_probe`, `cmd/v01_dissect` (`163.7 s`, `4.14 GiB` RSS), `cmd/v02_caliper` (`142.2 s`, `2.85 GiB` RSS; extracted to `kernels/go/p193_caliper_deatten/caliper_deatten.go`).

**Three Non-Obvious Mirages Exposed (`v0.05 -> v0.1 -> v0.2`):**
1. **Within-Cell `CG_cov × Contact_Degree` MNAR (`median r = 0.3980`, mean `0.3798`):** Open chromatin yields both denser `5mC` coverage and higher 3D contact counts, shrinking shot noise in `C = 1` bins (`MeanInvCovDiff = -1.11e-2`, `LogVarRatio = -0.195`) and manufacturing fake `E1`/`E2` `mCG` correlation until matched `210×` by `E2_Pair_012` (`LowCov` only).
2. **`v0.1` `100 kb` Anti-Correlation (`-13.81 Z`) = Adjacent-Bin (`100–250 kb`) Bleed + Unmatched Shot Noise:** Disappeared completely `> 250 kb` (`EmpZ = -0.34, -0.70`) and replicated identically in `Glia` (`-12.31 Z`); Spearman ties/shot-noise variance bias flipped `Delta_Prod` (`-9.62 Z`) opposite `Delta_Corr` (`+5.43 Z`).
3. **Chimeric Bisulfite Non-Conversion Fragment Bleed (Smoking Gun):** Glia carry near-baseline biological `mCH` (`~0.6–1.0%` vs `3–10%` Neurons), **yet Glia showed much stronger `E2_Pair_012 mCH Bio Z` (`+3.10 Z`, `Corr +4.26 Z`) than Neurons (`+0.85 Z`), even on non-loop `Glia O/E <= 1.0` background (`+2.61 / +2.20 Z`)!** Cause: a single incompletely bisulfite-converted chimeric 3C fragment ligated across bins `(A, B)` deposits unconverted C's simultaneously into both endpoints!

---

## 5. Verified Quantitative Results & Audit Ledger

### Definitive `v0.2` Caliper & Negative-Control Matrix (`results/v02_caliper.md`, `DEV` `2,087` Nuclei)

| Hypothesis / Control (`200 kb–2 Mb` unless noted) | `E1_Ref Bio Z` | `E2_Pair_025` (`Cov Z / Corr Z / Bio Z`) | `E2_Pair_012` (`Cov Z / Corr Z / Bio Z`) | Verdict |
|---|---:|---:|---:|---|
| **`Res_25kb_R3_U2_Loop_OE2_mCG`** (`2,999` pairs) | `+1.76` | `+2.14 / +1.19 / +1.11` (`p=0.307`) | **`-1.00 / -1.77 / -0.94`** (`p=0.317`) | **KILLED (flips negative)** |
| `Strat_25kb_Loop_HighCov_mCG` (`1,499` pairs) | `+1.14` | `-0.15 / -0.03 / +0.22` | `-1.63 / -1.40 / -0.77` | Exact zero (`LowCov` only) |
| `Strat_25kb_Loop_MinCovHi_mCG` (`cov>=10`, `2,974`) | `+1.50` | `+0.90 / +0.62 / +0.46` | `-1.55 / -1.79 / -0.70` | Zero once `cov < 10` excluded |
| **`Res_25kb_R3_U2_Loop_OE2_mCH`** (`Neuron`, `2,999`) | `+3.44` (`Corr +4.53`) | `+2.18 / +1.75 / +1.71` (`p=0.089`) | **`+1.39 / +0.85 / +0.85`** (`p=0.406`) | **KILLED under `0.12` caliper** |
| `Strat_25kb_Loop_HighCov_mCH` (`1,499`) | `+2.24` | `+1.97 / +1.67 / +1.78` | `+0.33 / +0.39 / +0.65` (`p=0.525`) | Null in well-sampled `mCH` |
| `Res_10kb_R3_U2_Loop_OE2_mCH` (`2,998`) | `+7.14` | `+4.10 / +4.88 / +3.62` | `+3.23 / +2.07 / +0.71` (`p=0.436`) | 1-fragment bleed (`D5580=-0.018`) |
| **`Ctrl_25kb_Glia_OwnLoops_mCH`** *(Neg Ctrl)* | `+3.36` | `+2.41 / +3.79 /` **`+2.86`** (`p=0.0099`) | `+2.04 /` **`+4.26 / +3.10`** (`p=0.0099`) | **SMOKING GUN: Glia >> Neuron** |
| **`Ctrl_25kb_Glia_OwnBg_OE1_mCH`** *(Non-Loop Ctrl)* | `+2.47` | `+1.81 / +1.46 /` **`+2.61`** (`p=0.0099`) | `+1.87 / +1.60 /` **`+2.20`** (`p=0.0495`) | **SMOKING GUN: `O/E<=1` positive** |
| `Ctrl_25kb_Glia_at_NeuronLoops_mCH` *(Neg Ctrl)* | `+2.81` | `+1.96 / +2.76 / +2.27` | `+1.45 / +3.26 / +2.16` (`p=0.0396`) | Zero Neuron/loop specificity |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** Textbook execution of an honest fast-kill: a provisional `+3.65 / +3.13 Z` `25 kb` loop hit in `v0.1` was ruthlessly dismantled in `v0.2` by building a tighter 4D caliper + hat-matrix shot-noise correction + `Glia` negative-control suite.
- **Harvested Salvage (`P-193` `Caliper-DeAtten`, `kernels/go/p193_caliper_deatten/caliper_deatten.go`):** `MatchCaliper1to1`, `SolveRidgeBetaAndTrace`, `ComputeDeAttenStats`, `SyncCellRankPermutations`, `EvalSyncPairFlipNull` (`5` `-race` tests pass).
- **`NO_VIABLE_SPINOFF` on Bisulfite `GSE130711`:** `N = 2` `2019` donors (`hg19`) are saturated at cell-type/DMR level (`Tian et al. Science 2023` `517k` nuclei) and physically poisoned at single-contact resolution by `r = 0.3980` MNAR, `70–90%` binomial shot noise, and chimeric bisulfite non-conversion.

---

## 7. Resurrection Conditions & First Steps

Resurrect single-molecule `3D × 5mC` coordination **only** without bisulfite conversion:
1. Require **native unamplified ONT `HiPore-C` / `Pore-C`** with genome-wide read-level `5mC` + haplotype-resolved SNV calls (absent from `GSE202539` processed files).
2. Deploy **`P-193` `Caliper-DeAtten`** + shared-alignment exclusion (`minimap2` chimeric split-read boundaries) from Day 0.
