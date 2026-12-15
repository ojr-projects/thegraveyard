# Kill Report — `cld874_rlbase_rloop_deconv` (`v0.05` Fastest Falsifier)

- **Track ID:** `cld874_rlbase_rloop_deconv` — Spike-In-Free Physical Inverse Deconvolution & Proximal Causal Debiasing of Multi-Assay Genome-Wide R-Loop Tracks
- **Status:** **`DROPPED (v0.05 KILLED)`** (`2026-12-15`)
- **Vault Integrity:** **`VAL_DEV` (`chr1,chr3,chr10,chr14,chr18,chr20`, 29.0% bp), `VAULT_FINAL` (`chr12,chr13,chr17,chr19,chr22`, 15.3% bp), and unseen cell lines (`U2OS`, `HCT116`) remain `100% SEALED UNTOUCHED`.** All measurements come strictly from the 3-chromosome `DEV` panel (`chr11, chr16, chr21`, `2,721,348` 100-bp bins, `2,564,282` non-N valid bins) locked in [`splits/SPLIT_PROTOCOL.md`](splits/SPLIT_PROTOCOL.md).

---

## 1. Executive Summary of `v0.05` Falsification

The Phase 0 `v0.05` Go falsifier ([`scripts/go_v005/cmd/v005/main.go`](scripts/go_v005/cmd/v005/main.go), `158.66s` runtime; all 4 synthetic oracle-fail unit tests passed in `0.011s`) cleanly **falsified** the multi-operator deconvolution hypothesis on held-out **non-`QmRLFS`, low-GC-skew (`|GC-skew| < 0.10`)** external ground-truth loci:

1. **Physical `5-RE` Restriction Discontinuity (`A_RE`) Is Weak/Absent in `RLBase` BigWigs (`DATA_QC.md`):**
   - `Cut / Shifted-Null` jump ratios across `5-RE DRIP-seq` were `0.938x–1.023x` (`hela_drip_r1=1.008x`, `hela_drip_r2=0.938x`, `hek_drip_top1ctrl=1.023x`, `k562_drip_r1=0.951x`, `k562_drip_r2=0.983x`, `nt2_drip_r1=0.980x`), with `Cut / Interior` `< 1.0x` (`0.767x–0.997x`), only reaching `1.106x` in `hek_drip_5re` and `1.203x` in `nt2_drip_r3`.
   - Because `RLBase` `5-RE DRIP` tracks have smooth post-IP sonicated/fragmented read profiles rather than sharp step functions at restriction boundaries, applying `P-197` fragment-averaging inversion (`y_f = (1/L_f) sum_{b in f} x_b`) **degraded** sub-fragment localization below raw `5-RE DRIP` (`B1_RawDRIP`) on every benchmark:
     - `1_HeLa_qDRIP_Target` (`NON_QMRLFS_LOW_GSKEW`): `B1_RawDRIP` AUPRC `0.1351 [0.1120, 0.1620]` vs `P197_SingleDRIP` `0.0722 [0.0550, 0.0897]`.
     - `2_HeLa_DRIPc`: `B1_RawDRIP` AUPRC `0.2255` vs `P197_SingleDRIP` `0.1449`.
     - `4_HEK293_FragDRIP`: `B1_RawDRIP` AUPRC `0.0251` vs `P197_SingleDRIP` `0.0167`.
     - `5_K562_sDRIP`: `B1_RawDRIP` AUPRC `0.1940` vs `P197_SingleDRIP` `0.0265`.

2. **Trivial Sequence/Expression/Accessibility (`B0_SeqExprChrom`) and Naive Consensus (`B3_NaiveConsensus`) Outperform Deconvolution on Non-`QmRLFS` Targets:**
   - On `3_HEK293_2HBD_DRIPc` (`NON_QMRLFS_LOW_GSKEW`): **`B0_SeqExprChrom`** achieved AUROC `0.8770 [0.8590, 0.8938]`, AUPRC `0.1901 [0.1601, 0.2225]`, beating **`P60_PARAFAC2`** (`0.8126 / 0.1672`), **`P50_JointOE`** (`0.7925 / 0.1617`), and **`P197_SingleDRIP`** (`0.8079 / 0.0984`).
   - On `4_HEK293_FragDRIP`: **`B0_SeqExprChrom`** (`0.6960 / 0.0514`) and **`B3_NaiveConsensus`** (`0.6981 / 0.0472`) beat **`P50_JointOE`** (`0.6703 / 0.0436`).
   - On `6_K562_sBLISS_ETO` (the DSB target): **`B0_SeqExprChrom`** (`0.7517 / 0.1250 [0.1067, 0.1401]`) beat **`B1_RawDRIP`** (`0.7051 / 0.0639`), **`P50_JointOE`** (`0.7107 / 0.0652`), and **`P26_PCI_OOF`** (`0.4812 / 0.0257`).
   - On `1_HeLa_qDRIP_Target` and `2_HeLa_DRIPc`: **`B3_NaiveConsensus`** (`0.8299 / 0.1397` and `0.9216 / 0.3073`) beat **`P50_JointOE`** (`0.7940 / 0.0865` and `0.8981 / 0.2230`).
   - In `HEK293`, `P-50` `DoF_s` stratification inverted (`High-DoF_s AUPRC = 0.0702` vs `Low-DoF_s = 0.2041`) because `R-ChIP` gave high `DoF_s` at promoters whereas `2HBD-DRIPc` peaks span broader transcribed regions.
   - `P-26` `PCI` collapsed on real data (`K562 sBLISS` AUROC `0.4812`, `HeLa qDRIP` `0.5519`, Spearman `~0.00`) due to collinear/weak negative-control proxies (`WKKD` / `Input` / `ATAC`) inflating 2SLS `beta_A` (`3.4–3.9` vs naive `0.07` in `K562`, sign flip `-0.29` in `HeLa`).
   - `8_NT2_SMRF_Amplicons` only covered `143` bins (`4` positives; `22` bins / `1` positive in `NON_QMRLFS_LOW_GSKEW`) across `chr11, chr16, chr21`, insufficient as a non-G-skew benchmark.

3. **What *Did* Work (`P-196` Yield-Collapse Scaler — Insufficient Standalone Margin Over `B0`/`B1`/`B3`):**
   - `DATA_QC` confirmed `+RNH / -RNH` intergenic CPM background inflation (`1.544x` HeLa qDRIP, `2.106x` NT2 sDRIP; `P75 2.72x–3.42x`; `1.776x` HeLa qDRIP DRB/DMSO).
   - `P-196` recovered $\hat\gamma_{\text{DRB/DMSO}} = 0.7825$ (close to Crossley et al. 2020 `dmso`/`drb` spike-in ratio `~0.835`) and consistently beat naive `1:1` `+RNH` subtraction (`B2_NaiveRNH`) on all 4 paired lines in `NON_QMRLFS_LOW_GSKEW`:
     - `2_HeLa_DRIPc`: AUROC `0.6539 -> 0.7373`, AUPRC `0.0673 -> 0.0946`, Spearman `0.1809 -> 0.2494`
     - `3_HEK293_2HBD_DRIPc`: AUROC `0.5718 -> 0.6118`, AUPRC `0.0268 -> 0.0373`, Spearman `0.0640 -> 0.0947`
     - `5_K562_sDRIP`: AUROC `0.7804 -> 0.7917`, Spearman `0.2955 -> 0.3086`
     - `7_NT2_RNaseT1III_sDRIP`: AUROC `0.9659 -> 0.9791`, AUPRC `0.6446 -> 0.6711`, Spearman `0.3978 -> 0.5063`
   - However, because subtracting noisy bin-level `+RNH` counts degrades SNR and `+RNH` controls cover a minority of `RLBase` studies, `P-196`-scaled tracks still lagged `B1_RawDRIP`, `B3_NaiveConsensus`, and `B0_SeqExprChrom` on external orthogonal benchmarks (`0.61–0.79` vs `0.87–0.92` AUROC).

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Question:** *Does what we learned on `DEV` imply anything else about how `RLBase` (`810` tracks) could meaningfully be analysed beyond what was already done?*
- **Grounded `DEV` Observations:**
  1. `RLSeq`'s `QmRLFS` classifier (`prediction == "NEG"`) falsely rejects genuine non-G-skew/splicing-sensitive libraries such as `K562 DRIPc` (`SRX6686232`, `prediction=NEG`), which correlates strongly with `K562 sDRIP` (`AUROC 0.82`). However, `R-loopBase v2.0` (*NAR* 2026, `PMID 42983203`) already re-analyzed 358 datasets across 16 technologies into cell-type-resolved quantitative R-loop maps independent of `RLSeq`, leaving little white space for a standalone "rescue `RLSeq=NEG` libraries" paper.
  2. `P-196` (`+RNH` yield-collapse scaling) cleanly fixes `+RNH` CPM inflation in paired `-RNH/+RNH` libraries without spike-ins, yet subtracting noisy `+RNH` coverage still underperforms raw `-RNH` and multi-assay consensus on bin-level localization, and `RLBase` does not provide raw BAM fragment lengths or spike-in contigs to unlock a sharper physical model.
  3. On `sBLISS` DNA double-strand breaks (`K562 ETO`), `B0_SeqExprChrom` (`ATAC + RNA-seq + GC`) already explains more break variance (`AUPRC 0.125`) than any `RLBase` R-loop track or causal bridge (`0.026–0.065`).
- **Verdict:** **`NO_VIABLE_SPINOFF`** — `R-loopBase v2.0` (2026 *NAR*) + `B0_SeqExprChrom` + naive multi-assay consensus (`B3`) saturate bin-level localization across `RLBase` bigWigs, while physical `5-RE` step boundaries are largely smoothed out in `RLBase` coverage tracks; mark `rlbase_rloop_consensus_atlas` as `L2_PROBED` / `SATURATED_SCOOPED`. (`P-196` remains a clean mathematical primitive for normalizing paired enzymatic-ablation differential contrasts in other domains.)
