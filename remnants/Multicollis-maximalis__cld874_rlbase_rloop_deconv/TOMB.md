# `TOMB.md` — `Multicollis-maximalis__cld874_rlbase_rloop_deconv`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.05` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld874_rlbase_rloop_deconv`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld874_rlbase_rloop_deconv`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld874_rlbase_rloop_deconv` (`P-196` `+RNH` Scaler + `P-197` `5-RE` Deconv + `P-50` + `P-60` + `P-26` `PCI`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c` (`572b688` pre-extraction lock)
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at Phase 0 `v0.05` Fastest Falsifier)
- **Original Footprint:** `408,826` bytes (`~399.2 KB`; `11` Go files `~92 KB`, `3` Python scripts `~43 KB`, `4` split files `~102 KB`, results/QC/docs `~171 KB`)
- **Vault Status:** `VAL_DEV (6 chroms, 29.0% bp), VAULT_FINAL (5 chroms, 15.3% bp), & Unseen Cell Lines (U2OS 61 tracks, HCT116 12 tracks) = 100% SEALED UNTOUCHED`
- **Salvage Classification:** `NO_VIABLE_SPINOFF` (`rlbase_rloop_consensus_atlas` marked `L2_PROBED` / `SATURATED_SCOOPED`; `P-196` noted as reusable mathematical operator only outside `RLBase`)
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise:** Deconvolve `RLBase` (`810+` genome-wide R-loop bigWigs) into calibrated base-resolution RNA:DNA hybrid profiles **without spike-ins**, validated strictly against orthogonal external ground truth (`qDRIP-seq` spike-ins, `SMRF-seq`, `RNaseT1+III` `sDRIP-seq`, `2HBD-DRIPc`, `K562 sBLISS` DSBs) on **non-`QmRLFS`, low-GC-skew (`|GC-skew| < 0.10`)** loci (`NON_QMRLFS_LOW_GSKEW`) using 5 candidate operators:
  1. **`P-196` (`+RNH` Yield-Collapse Scaler):** Solve intergenic/null-region ratio $\hat\gamma$ between paired `+RNH` (`RNaseH`-treated negative control) and `-RNH` libraries to remove CPM closure inflation before subtraction (`max(0, x_- - \hat\gamma x_+)`).
  2. **`P-197` (`5-RE` Restriction-Fragment Inversion):** Invert `5`-restriction-enzyme forward averaging $y_f = \frac{1}{|I_f|}\sum_{b \in I_f} x_b$ across canonical restriction intervals (`ForwardA`, `DeconvolveIntervals`).
  3. **`P-50` (`SolveBlockRodgers` / `SolveTiledRodgers`) & `P-60` (`FitParafac2` Shifted PARAFAC2):** Multi-assay non-negative matrix/tensor decomposition across modalities.
  4. **`P-26` (`FitProximalBridge` `PCI`):** Proximal causal inference using negative-control proxies (`WKKD` / `Input` / `ATAC`) to predict `sBLISS` DSBs & `qDRIP`.
- **Pre-Registered Confirmatory Gates:** Deconvolution methods must beat trivial local feature regression (`B0_SeqExprChrom`: sequence + expression + chromatin accessibility), raw single-assay `-RNH` DRIP (`B1_RawDRIP`), naive `1:1` `+RNH` subtraction (`B2_NaiveRNH`), and naive cross-assay consensus (`B3_NaiveConsensus`) across `NON_QMRLFS_LOW_GSKEW` targets.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Live Streaming & Ground Truth (`65` tracks audited on `chr11, chr16, chr21`, `352.7 s`):**
  - `s3://rlbase-data/coverage/` (`827` live bigWig tracks: `613` `hg38`, `105` `mm10`), `hg38.fa.gz`, `gencode.v46.basic.annotation.gtf.gz`.
  - Orthogonal targets (`DEV` `2,721,348` 100-bp bins, `2,564,282` non-N valid, `6.26%` `QmRLFS` flagged):
    - `1_HeLa_qDRIP_Target`, `2_HeLa_DRIPc`, `3_HEK293_2HBD_DRIPc`, `4_HEK293_FragDRIP`, `5_K562_sDRIP`, `6_K562_sBLISS_ETO` (DSBs), `7_NT2_RNaseT1III_sDRIP`, `8_NT2_SMRF_Amplicons` (sparse: only `143` bins / `4` pos; `22` bins / `1` pos in `NON_QMRLFS_LOW_GSKEW`).
- **Single-Salt Chromosome + Cell-Line Holdout (`splits/SPLIT_PROTOCOL.md`):**
  - **Immutable Salt:** `REPO_SALT = "cld874_rlbase_rloop_deconv_v1"`, sorting `chr1..chr22` by `sha256(REPO_SALT + ':' + c)`:
  - **`DEV` (`11` chroms, `55.7%` bp, `SHA256 c9551e15...`):** `chr2,4,5,6,7,8,9,11,15,16,21` (anchors: `HeLa`, `HEK293`, `K562`, `NT2`; `v0.05` `DEV` panel sampled `chr11, chr16, chr21`).
  - **`VAL_DEV` (`6` chroms, `29.0%`, `b15aec90...`):** `chr1,3,10,14,18,20` (**SEALED**).
  - **`VAULT_FINAL` (`5` chroms, `15.3%`, `7df99e1c...`):** `chr12,13,17,19,22` (**SEALED**).
  - **Unseen Cell-Line Holdouts (SEALED):** `U2OS` (`61` tracks), `HCT116` (`12` tracks). Seed `[874, 20261215]`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python Setup & Streaming (`scripts/`):** `phase0_inventory.py` (`fetch_s3_keys`), `make_splits.py` (`score_chrom`), `extract_dev_panel.py` (`enforce_vault_guard`, `stream_bw_track`, `stream_sbliss_lifted`, `stream_smrf_lifted`).
- **Pure-Go Falsifier (`scripts/go_v005/`, `4/4` synthetic oracle tests PASS `0.011 s`, `v005` runtime `158.66 s` with 200-rep `1 Mb` block bootstrap):**
  - `panel/loader.go` (`VaultGuard`), `baselines/baselines.go` (`FitPredictRidgeChromCV` = `B0`), `eval/metrics.go` (`ComputeMetrics`, `BlockBootstrapMetrics`).
  - `p196/p196.go`, `p197/p197.go`, `p50/p50.go`, `p60/p60.go`, `p26/p26.go`, `cmd/data_qc/main.go`, `cmd/v005/main.go`.

**Non-Obvious Physical & Statistical Traps Exposed (`DATA_QC.md` + `v0.05`):**
1. **`RLBase` BigWigs Smoothed Away `5-RE` Restriction Steps:** In `RLBase`, `5-RE DRIP-seq` bigWigs have post-IP sonicated/fragmented smooth coverage (`Cut / Shifted-Null = 0.938x–1.023x`; `Cut / Interior = 0.767x–0.997x < 1.0x`), NOT sharp restriction-site step discontinuities (`1.106x–1.203x` at best). Applying `P-197` deconvolution therefore creates pure ringing noise below raw DRIP!
2. **`+RNH` Intergenic Inflation (`1.544x–2.106x`) vs Raw-Track SNR:** Adding `+RNH` enzymatic ablation compresses library composition and inflates intergenic background (`P75 2.72x–3.42x`; `DRB/DMSO = 1.776x`). While `P-196` accurately recovers $\hat\gamma_{\text{DRB/DMSO}} = 0.7825$ (vs Crossley spike-in `~0.835`), subtracting noisy bin-level `+RNH` reads degrades localization SNR below raw `-RNH` (`B1`).
3. **`P-26 PCI` Collinearity Explosion & `P-50` Promoter Inversion:** Collinear negative-control proxies (`WKKD`/`Input`/`ATAC`) blew up `2SLS` `beta_A` to `3.4–3.9` (vs `0.07`, flipping to `-0.29` in HeLa), while promoter-biased `R-ChIP` gave high `P-50 DoF_s` (`0.0702`) where transcribed `2HBD-DRIPc` sits (`Low-DoF_s = 0.2041`).

---

## 5. Verified Quantitative Results & Audit Ledger

### `NON_QMRLFS_LOW_GSKEW` (`|GC-skew| < 0.10`) Benchmark Summary (`v0.05`, `158.66 s`)

| Target Benchmark (`chr11, chr16, chr21`) | Best Baseline (`B0` / `B1` / `B3`) AUROC / AUPRC | Tested Primitives (`P-197` / `P-50` / `P-60` / `P-26` / `P-196`) | Outcome |
|---|---|---|---|
| `1_HeLa_qDRIP_Target` | **`B3_NaiveConsensus` `0.8299 / 0.1397`** (`B1` `0.1351`) | `P50 0.7940 / 0.0865`, `P197 0.0722`, `P26 AUROC 0.5519` | **FAIL** |
| `2_HeLa_DRIPc` | **`B3_NaiveConsensus` `0.9216 / 0.3073`** (`B1` `0.2255`) | `P50 0.8981 / 0.2230`, `P197 0.1449`, `P196 0.7373 / 0.0946` | **FAIL** (`P196 > B2 0.6539`) |
| `3_HEK293_2HBD_DRIPc` | **`B0_SeqExprChrom` `0.8770 / 0.1901`** | `P60 0.8126 / 0.1672`, `P50 0.7925 / 0.1617`, `P197 0.8079 / 0.0984`, `P196 0.6118 / 0.0373` | **FAIL** (`B0` sweeps all) |
| `4_HEK293_FragDRIP` | **`B3` `0.6981 / 0.0472`**, **`B0` `0.6960 / 0.0514`** (`B1` `0.0251`) | `P50 0.6703 / 0.0436`, `P197 0.0167` | **FAIL** |
| `5_K562_sDRIP` | **`B1_RawDRIP` AUPRC `0.1940`** | `P197 0.0265`, `P196 0.7917` (vs `B2 0.7804`) | **FAIL** |
| `6_K562_sBLISS_ETO` (DSBs) | **`B0_SeqExprChrom` `0.7517 / 0.1250`** (`B1` `0.7051 / 0.0639`) | `P50 0.7107 / 0.0652`, **`P26_PCI_OOF 0.4812 / 0.0257`** (`r_s ≈ 0`) | **FAIL** (`ATAC+RNA+GC` wins `2×`) |
| `7_NT2_RNaseT1III_sDRIP` | `B2_NaiveRNH` `0.9659 / 0.6446` (`r_s 0.3978`) | `P196` `0.9791 / 0.6711` (`r_s 0.5063`) | `P196` beats `B2`, trails unsubtracted consensus |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Why Killed:** Every biophysical/statistical model (`P-197`, `P-50`, `P-60`, `P-26`, `P-196`) fell short of simple `B0_SeqExprChrom` (`ATAC + RNA + GC`), single-track `-RNH` (`B1`), or `B3_NaiveConsensus` on non-`QmRLFS`, low-GC-skew loci—while **`R-loopBase v2.0` (*NAR* 2026, `PMID 42983203`)** already re-processed `358` datasets across `16` modalities into cell-type-resolved maps independent of `RLSeq`'s `QmRLFS` filter (`NO_VIABLE_SPINOFF`).
- **`P-196` Mathematical Note:** Yield-collapse scaling ($\hat\gamma_{\text{DRB/DMSO}} = 0.7825$) accurately removes compositional background inflation in paired enzymatic-ablation differential contrasts (`+0.011 to +0.083` AUROC over naive `1:1` `+RNH`), useful outside `RLBase` when subtraction is strictly required.

---

## 7. Resurrection Conditions & First Steps

Do **not** resurrect on `RLBase` summary bigWigs (`NO_VIABLE_SPINOFF`). Resurrect physical `5-RE` or `P-196` R-loop modeling only if working directly from **raw unsonicated `5-RE` BAM fragment intervals + external spike-in contigs** absent from `RLBase` coverage bigWigs.
