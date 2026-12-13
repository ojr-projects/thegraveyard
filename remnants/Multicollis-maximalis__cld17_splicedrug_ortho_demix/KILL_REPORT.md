# Kill Report — `cld17_splicedrug_ortho_demix` (`ELP1` 5'SS Splicing-Drug MPSA)

- **Track:** `cld17_splicedrug_ortho_demix` (`C1/C5-Unification`: `P-01` `MonoRank2-HardOrtho` × `ishigami_kinney2024_5ss_splicedrug_mpsa`, upgrading `BANK_SPLICEDRUG_DD`)
- **Final Verdict:** **`DROPPED` — Fast-Killed at `v0.1` Falsification Gate (`NO_HEADROOM` on `ELP1`)**
- **Date:** 2026-12-12
- **Vault Split:** `CLD17_ISHIGAMI2024_5SS_V1` (`DEV = 16,133` variants / `128` 4-site anchor clusters; `VAL_DEV = 7,970` and `VAULT_FINAL = 8,141` **100% SEALED UNTOUCHED**)
- **Provenance (`results/v01_falsification_gate.json`):** `git_sha=a1a103652045caae1b8ab2cbad90a8f31a6e1f1e` (`workspace_dirty=true`), `eval_harness_sha256=6a1bd34670bb4763c3adb0d7def02671d4d024d2d06e2658048bce1d00a644b4` (`OK`), `elapsed_sec=886.47s` (`14m46s`, `21:45:36Z` → `22:00:22Z`, `449,596 KB` max RSS).

---

## 1. Executive Summary & Biological Root Cause

`cld17_splicedrug_ortho_demix` is decisively falsified on `ELP1` exon 20 (`GSE221868_elp1_psi.csv.gz`) at the `v0.1` gate (`DEV` only):

1. **Zero Learnability on the Primary Differential Drug Target (`rg - nvs`):**
   - Because *ELP1* exon 20 carries an ultra-weak upstream 3' splice site (Wong et al. 2018), **`97.7%` of all `16,133` `DEV` 5'SS variants sit at `PSI <= 1%`** across `DMSO`, `risdiplam` (`rg`), and `branaplam` (`nvs`). Only **`138` (`0.86%`)** variants occupy `[1%, 99%]` simultaneously in `rg` and `nvs`.
   - Across libraries (`lib1` vs `lib2`), the differential selectivity target `rg - nvs` has **near-zero cross-library replicate signal**:
     - `scale_psi` (`[0.01, 0.99]`): `R^2_rep(all, N=9,935) = 0.0287`, **`R^2_rep(union_active, N=218) = 0.0062`**.
     - `scale_log10` (`[-3.0, 0.0]`): `R^2_rep(all, N=9,935) = 0.0005`, **`R^2_rep(union_active, N=539) = 0.0016`**.
   - More than `99%` of the active `rg - nvs` variance in `ELP1` `DEV` is measurement noise; no model family can extract differential risdiplam-vs-branaplam biology from this target.

2. **All `v0.1` Method & Epistasis Gates Fail:**
   - **No Rank-2 Advantage Over 1D `SIM`:** On held-out sequence clusters, `MonoRank2_MLP_HardOrtho` ties `MonoRank1_MLP_SIM` within 95% cluster-bootstrap CIs on **`5/6`** `(condition × scale)` cells (`nvs psi` barely `dSIM = [+0.0028, +0.0338]`), and **`0/6`** cells clear the `switch_gap >= 0.12` non-monotone regime check (`max = +0.0149` on `nvs log10`).
   - **Differential Selectivity Prediction (`rg - nvs`):** `MonoRank2_HardOrtho_diff` loses heavily to `MonoRank1_SIM_diff` (`r2_union_active = -0.2780` vs `-0.0847` on `psi`, `-0.1511` vs `-0.0714` on `log10`).
   - **Blind Extreme-Ray Demixing:** Recovers only the basal splicing (`DMSO`) axis (`|r_A| = 0.4993` `rg` / `0.5075` `nvs` on `psi`, `0.5910` `rg` / `0.6030` `nvs` on `log10`), while the orthogonal ray has **`|r_B| <= 0.0496`** against `rg - nvs` across both scales (`cone = 80.8°–86.0°`).
   - **Differential Epistasis (`dd` `rg vs nvs`):** **`0` BH `q < 0.05` hits** across all 4 tested pipelines (`Naive_RawY_OLS`, `Unmatched_TobitScore_G7b`, `CommonSupport_MatchedMask_SIM_G7b`, `CommonSupport_MatchedMask_HardOrtho_G7b`) on both `psi` (`ComSIM/HO N=126`, `min_pval = 0.3599 / 0.4026`) and `log10` (`ComSIM/HO N=191`, `min_pval = 0.0472 / 0.3674`).

---

## 2. Quantitative `v0.1` Scorecard (`DEV` Only, `N = 16,133`, `128` Clusters)

### A. Single-Condition Sequence-Cluster Generalization (`results/results.tsv`)

| Condition | Scale | Interior `N` | `switch_gap` | `MonoRank1_MLP_SIM` (`R2_all / R2_unc`) | `MonoRank2_MLP_HardOrtho` (`R2_all / R2_unc`) | `dSIM_all` 95% CI | `MonoRank2_Sill_HardOrtho` (`R2_all / R2_unc`) | `JointMultiCond_Rank3_HardOrtho` (`R2_all / R2_unc`) | `DenseAllPairs_Ridge` (`R2_all`) |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| `dmso` | `psi` | `249` | `-0.0076` | `0.6177 / 0.2040` | `0.6179 / 0.2215` | `[-0.0199, +0.0162]` | `0.6474 / 0.1757` | `0.6333 / 0.2789` | `0.2289` |
| `nvs` | `psi` | `228` | `-0.0179` | `0.6473 / 0.1072` | `0.6626 / 0.1632` | `[+0.0028, +0.0338]` | `0.6840 / 0.2674` | `0.6829 / 0.2441` | `0.2311` |
| `rg` | `psi` | `205` | `-0.0133` | `0.6085 / 0.0507` | `0.6167 / 0.0659` | `[-0.0011, +0.0172]` | `0.6734 / 0.0977` | `0.6581 / 0.1655` | `0.2239` |
| `dmso` | `log10` | `415` | `+0.0062` | `0.5366 / -0.7954` | `0.5491 / -0.6956` | `[-0.0090, +0.0466]` | `0.5778 / -0.6417` | `0.5391 / -0.7576` | `0.2560` |
| `nvs` | `log10` | `674` | `+0.0149` | `0.5451 / -0.0858` | `0.5549 / -0.0383` | `[-0.0029, +0.0244]` | `0.6018 / +0.0452` | `0.5715 / -0.0082` | `0.2784` |
| `rg` | `log10` | `400` | `+0.0131` | `0.5859 / -0.4011` | `0.5958 / -0.3245` | `[-0.0199, +0.0455]` | `0.6068 / -0.2674` | `0.6112 / -0.2722` | `0.2960` |

### B. `rg - nvs` Selectivity, Blind Demixing & Differential Epistasis (`v01_falsification_gate.json`)

| Metric | `scale_psi` (`[0.01, 0.99]`) | `scale_log10` (`[-3.0, 0.0]`) |
|---|---|---|
| `rg - nvs` Cross-library `R^2_rep` (`all` / `union_active`) | `0.0287` / `0.0062` | `0.0005` / `0.0016` |
| `MonoRank1_SIM_diff` (`r2_all` / `r2_union_active`) | `-0.1634` / `-0.0847` | `-0.0517` / `-0.0714` |
| `MonoRank2_HardOrtho_diff` (`r2_all` / `r2_union_active`) | `-0.4484` / `-0.2780` | `-0.1936` / `-0.1511` |
| `JointMultiCond_R3_HardOrtho_diff` (`r2_all` / `r2_union_active`) | `-0.0121` / `-0.0063` | `-0.0058` / `-0.0353` |
| `BlindDemix_RG` (`cone`, `|r_DMSO|`, `|r_(RG-NVS)|`, `n`) | `81.02°`, `0.4993`, `0.0496`, `333` | `84.44°`, `0.5910`, `0.0465`, `883` |
| `BlindDemix_NVS` (`cone`, `|r_DMSO|`, `|r_(RG-NVS)|`, `n`) | `80.77°`, `0.5075`, `0.0164`, `333` | `85.98°`, `0.6030`, `0.0385`, `883` |
| `dd_rg_vs_nvs` `n_bh_05` (`Naive / Unmatched / ComSIM / ComHO`) | `0 / 0 / 0 / 0` (`Com N=126`, `minP=0.3599`) | `0 / 0 / 0 / 0` (`Com N=191`, `minP=0.0472`) |
| `dd_rep_20draws_bh05_counts` (`Naive / Unmatched / ComSIM`) | `0 / 0 / 1` | `0 / 2 / 0` |
| `dd_asym_floor_null` real `n_bh_05` | `0 / 0 / 0 / 0` (`Com N=205`) | `0 / 0 / 0 / 0` (`Com N=400`) |

---

## 3. Clean-Context Internal Integrity Audit & Mandatory Disclosures

An independent clean-context Code & Data Integrity Reviewer subagent (`892be984`) audited all scripts, `go_engine/*`, `EVAL_HARNESS.sha256`, and `v01_falsification_gate.json` before lock:

1. **Vault & Test Integrity — PASS:** Line-1 `DEV`-only guards verified in `scripts/data_qc.go`, `scripts/compute_rnafold.py`, and `go_engine/data.go`; zero `VAL_DEV`/`VAULT_FINAL` outcome data anywhere; `EVAL_HARNESS.sha256` matches (`OK`); `go test -count=1 -v ./...` passes (`3.934s`, FD max rel err `<= 4.83e-10`); `GOMAXPROCS=1` vs `6` deterministic.
2. **Disclosed Comparator & Implementation Caveats (Non-Decision-Altering):**
   - **Synthetic `200`-Rep Null Calibration (`dd_epistasis.go`):** `RunSyntheticAsymNull200` showed `0.75` (`150/200`) FWER for `CommonSupport_MatchedMask_SIM_G7b` (and `0.21` `naive` / `0.23` `unmatched`) because conditioning on `cdAH == 0 && cdBH == 0` yields small `nCom` relative to `21` nuisance columns (`24` in full `DEV`) without a small-sample F/bootstrap df adjustment on top of HC3 `~1/(1-h_i)`, and `ds.Z1[:800]` took alphabetically sorted rows starting with `-3='A'`. Not repaired because `ELP1` already had `0` `dd` hits on real `DEV` and near-zero `R^2_rep(rg - nvs)`.
   - **`IshigamiBiophys_1Mode/2Mode` (`baselines.go`):** Did not properly calibrate under Tobit left-censoring (`97.7%` floored rows pushed `sigma` upward via `dLogSigma = MillsRatio(z)*z < 0`, yielding `R^2_all = -5.02` to `-6.08` on `psi` and L-BFGS stall at `21–39` iters on `log10`), alongside a minor clamp discrepancy (`[-25, 25]` fit vs `[-18, 18]` predict). Disclosed as an invalid unconverged comparator; our kill relies on raw `R^2_rep` and `MonoRank1` vs `MonoRank2`, not `IshigamiBiophys`.
   - **`ConvergedDenseMLP_H24`:** Raising L2 to `1e-2` heavily regularized this baseline (`R^2_all = 0.0063`–`0.1710`).
   - **`rg_minus_nvs` Mask & `blind_demix` Target B (`main.go`):** `ComputeMetrics` masked `cdDiff = -1` out of `r2_union_active`, whereas `unionAct` (used for `delta_union_vs_sim`) included `(1,1)` / `(1,-1)` / `(-1,1)` rows; and `blind_demix` correlated ray 2 against `RG - NVS` (noise floor `R^2_rep <= 0.0062`) rather than `RG - DMSO` / `NVS - DMSO`.
   - **Summary Estimator Difference:** `data_qc.go` used arithmetic mean across valid replicates while `go_engine/data.go` used `medianValid` (`minReps = 1`).

---

## 4. Two-Minute Salvage Sweep (`META_REVIEW_LESSONS.md`)

1. **Reusable Code & Method Infrastructure Verified:** Pure-Go Tobit + Gram–Schmidt `MonoRank2-HardOrtho` + Extreme-Ray Cone + G7b HC3 suite (`workspaces/cld17_splicedrug_ortho_demix/go_engine/`, `go test` verified `< 5e-10` FD gradient parity). No new `P-XX` primitive was minted (`P-01` reused directly).
2. **Dataset Trap Documented (`L2_PROBED`):** Quantified why *ELP1* combinatorial 5'SS MPSA (`GSE221868_elp1_psi.csv.gz`) is `POISONED_TRAP` for differential drug-epistasis mapping (`97.7% <= 1%` PSI, `N_common = 138`, `R^2_rep(rg - nvs) <= 0.0062`), saving future splicing-drug waves from repeating this assay.
3. **Untouched Higher-Dynamic-Range Follow-Ons in `GSE221868`:** Both companion datasets in the same GEO series avoid *ELP1*'s extreme basal 3'SS floor and remain **100% untouched**:
   - `GSE221868_exon_skipping.filtered.psi.csv.gz` (`22 MB`, `189,087` endogenous HeLa exons across `2,521` `5'SS` motifs under `DMSO`, `rg`, `nvs`).
   - `GSE221868_smn2_psi.csv.gz` (`65 KB`, `285` *SMN2* exon 7 `5'SS` variants).

---

## Post-Kill Dataset Salvage & Spinoff Reflection

> **Mandatory Question:** *"Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

1. **Ingested `ELP1` MPSA (`GSE221868_elp1_psi.csv.gz`) — `NO_VIABLE_SPINOFF` (`POISONED_TRAP`, `VAL_DEV`/`VAULT_FINAL` 100% Sealed):**
   - `ELP1` `DEV` (`N = 16,133`, `128` clusters) is structurally floor-crushed across all three arms (`97.7% <= 1%` PSI in `dmso`, `rg`, and `nvs`; `138` common interior `[1%, 99%]` variants; `105` all-3 interior) with severe replicate dropout (`85.5%` NA `dmso_lib1_rep1`, `90.0%` NA `nvs_lib2_rep1`, `rep_r2_lib2 = 0.0`).
   - Beyond `rg - nvs` (`R^2_rep = 0.0287` all / `0.0062` active on `psi`; `0.0005` / `0.0016` on `log10`), `rg vs dmso` and `nvs vs dmso` show symmetric boundary turnover (`120` Floor→Interior vs `118` Interior→Floor for `rg`; `136` vs `122` for `nvs`). Small `R^2_all` gains from `JointMultiCond_Rank3_HardOrtho` (`+0.025–0.050` on `rg`/`nvs`) reflect sample-size pooling across the `~200–250` basal-active variants (`R^2_unc <= 0.244`, `switch_gap <= 0.0149`, `BlindDemix |r_B| <= 0.0496`). Qualitative `ANGA/GUHDNN` & `NAGA/GUNNNN` enrichment in `ELP1` was already reported by Ishigami et al. (*Nat. Commun.* 2024, Fig. S2), and `SMN2` (`N = 285`) is both underpowered and `SATURATED_SCOOPED` by their 351-parameter Bayesian model (`LLR = 117.4`).

2. **Untouched Companion Endogenous RNA-seq (`GSE221868_exon_skipping.filtered.psi.csv.gz`, `189,087` exons × `2,521` 5'SS motifs) — `WEAK_OR_NARROW_WEDGE` (`PARTIALLY_SCOOPED / NARROW_WEDGE`):**
   - **Why `cld17` points here:** `ELP1` collapsed because its single ultra-weak 3'SS pinned `97.7%` of 5'SSs to zero. The untouched HeLa RNA-seq table spans natural 3'SS/context strengths (`S`) across identical 10-nt 5'SS strata (`NNNN/GUNNNN`) under `DMSO`, `rg`, and `nvs`. Ishigami et al. (2024, Fig. 2E) assumed drug effect `E(5'SS)` is invariant to flanking context, yet explicitly observed *"statistically significant deviation from their inferred allelic manifold, implying that sequence context outside the 10 bp 5'ss can, at least in some cases, impact drug effect."*
   - **Reframed Target & Literature Status (2023–2026):** Predict within-5'SS-motif allelic-manifold residuals (`PSI_drug - PSI_hat(PSI_DMSO; E_5'SS)`) and differential `rg - nvs` residuals from cis-features outside the 10-nt 5'SS (3'SS/branchpoint strength, exon/intron length, RNA structure, RBP/ESE/ESS motifs). `splicekit` (Rot et al., *Bioinformatics Adv.* 2024) tests marginal drug-regulated motifs/RBPs without 5'SS-manifold residualization, and `SpliceAI`/`Pangolin`/`TrASPr` model untreated splicing—leaving this specific 5'SS-matched drug-residual axis `CLEAR_SPACE` on target, though `NARROW_WEDGE` overall given count-noise risk (`rMATS` binomial variance in low-coverage exons) and potentially small responsive exon count.
   - **Cheapest `v0.05` Probe & Split Hygiene:** Before any solver, run a 15-min QC on `GSE221868_exon_skipping.filtered.psi.csv.gz` (completely independent of `ELP1` `DEV`; freeze a new single-salt **gene/chromosome-clustered** `50/25/25` split) verifying: *(i)* hg38 exon coordinates and raw `IJC/SJC` counts are recoverable, and *(ii)* cross-replicate `R^2_rep >= 0.25` on within-5'SS allelic-manifold residuals in drug-responsive strata (`E > 1.5`). Kill immediately if residuals are dominated by `rMATS` low-count noise; externally validate on independent public risdiplam/branaplam RNA-seq (e.g., SMA fibroblasts / SH-SY5Y).
