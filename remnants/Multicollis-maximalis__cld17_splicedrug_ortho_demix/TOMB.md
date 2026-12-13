# TOMB — `Multicollis-maximalis` / `cld17_splicedrug_ortho_demix` (`P-01` × `ELP1` 5'SS MPSA)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `870ccd03501b09daeff2ec540244eb11d29b8368`) |
| **Source Subpath** | `workspaces/cld17_splicedrug_ortho_demix/` (`v0.1`, pure Go `go_engine/`) |
| **Kill Date** | `2026-12-12` (`886.47 s` = `14m 46s` run, `21:45:36Z` -> `22:00:22Z`, `449,596 KB` max RSS) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` / `PROBED_KILL` at `v0.1`, AvsB `S3_PROBED / NO_HEADROOM`) |
| **Vault / Split Status** | **`VAL_DEV` (`63` clusters / `7,970` vars) & `VAULT_FINAL` (`65` / `8,141`) = 100% SEALED UNTOUCHED** (`go test` PASS `3.934 s`, FD err `<= 4.83e-10`; `eval_harness.go` SHA256 `6a1bd346...a644b4`; clean audit `892be984`) |
| **Source Footprint** | `474,371` bytes (~`463 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld17_splicedrug_ortho_demix/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-01` `MonoRank2-HardOrtho` + Two-Sided Tobit + `DemixExtremeRays`)
In Ishigami, Kinney & Krainer's (*Nat. Commun.* 2024) combinatorial *ELP1* exon 20 5'SS MPSA across `DMSO`, risdiplam (`rg`), and branaplam (`nvs`), test whether:
1. Two-sided `[0, 1]` Tobit likelihood (`TobitNLL` + `TobitObservedExpectation`) + exact differentiable $\Sigma_Z$-orthonormal Gram–Schmidt projection (`MonoRank2-HardOrtho`) + coordinate-monotone link $G(\phi_1, \phi_2)$ ($\partial G/\partial\phi_m \ge 0$) + extreme-ray cone `DemixExtremeRays` blindly demixes basal U1 recognition ($\phi_1$) from small-molecule drug activation ($\phi_2$) without Jordan parity cheating.
2. Differential drug epistasis (`dd`, `rg vs nvs`) exists beyond a 1D monotone `SIM`, `RNAfold`, and dense-all-pairs baselines under `CommonSupport_MatchedMask` (`cdir_rg == 0 & cdir_nvs == 0` + `Theorem G7b` guard).
- **Kill Triggers:** `R^2_rep(rg - nvs)` noise collapse, `MonoRank2` failing to beat `MonoRank1_SIM` on unseen clusters, non-monotone `switch_gap >= 0.12`, or `0` calibrated `dd` BH hits.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Primary Dataset:** `GSE221868_elp1_psi.csv.gz` (`SHA256: 8a2ae5f790423bbb340676e7a5dcd6a035f2f3ac3eb09bfabb62ce5805a30d18`), `N = 32,244` 9-nt 5'SS variants of *ELP1* exon 20 (`ANNN/GYNNNN`, positions `[-3,-2,-1,+1,+2,+3,+4,+5,+6]`, `+1=G`, `+2 in {T,C}`, normalized `U -> T`).
- **Untouched Companion Datasets in `GSE221868`:** `GSE221868_smn2_psi.csv.gz` (`65 KB`, `285` *SMN2* exon 7 variants) and `GSE221868_exon_skipping.filtered.psi.csv.gz` (`22 MB`, `189,087` endogenous HeLa exons across `2,521` 5'SS motifs under `DMSO`, `rg`, `nvs`).
- **Epistatic-Anchor Split (`CLD17_ISHIGAMI2024_5SS_V1`):** `cluster_id = (ss[-3], ss[-1], ss[+4], ss[+6])` (`256` clusters), preserving full `DEV` rank for `Z1` (`22` cols), `Z2` (`232` cols / `28` pairs), and `Z3mer` (`256` cols):
  - `DEV` (`bucket in {0,1}`): `128` clusters, `16,133` variants (5-fold cluster CV; sorted ID SHA256 `0283de71...55f590`).
  - `VAL_DEV` (`bucket==2`): `63` clusters, `7,970` variants (**SEALED**; SHA256 `eefbe532...f927`).
  - `VAULT_FINAL` (`bucket==3`): `65` clusters, `8,141` variants (**SEALED**; SHA256 `738b33fd...ada1`). Line-1 `SplitOf` guard enforced in all parsers.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Engine (`go_engine/`):**
  - `monorank.go` (`1,981L`): `GramSchmidtSigma`, `GramSchmidtSigmaVJP`, `MLPModel`, `SillModel`, `JointMultiCondModel`, `spectralInitRank2`.
  - `math_opt.go` (`588L`): `TobitNLLAndGrad`, `TobitObservedExpectation`, L-BFGS solver.
  - `demix.go` (`213L`): `DemixExtremeRays`, `EvaluateTwoRayMatching`.
  - `dd_epistasis.go` (`827L`): `TobitScoreResiduals`, `computeArmSitePairBlocks`, `RunDDCompare`, `MakeAsymCensoredCopy`, `RunSyntheticAsymNull200`.
  - `baselines.go` (`680L`), `data.go` (`445L`), `eval_harness.go` (`242L`), `main.go` (`653L`), `engine_test.go` (`598L`, synthetic blind demix `|r_A|=0.9877, |r_B|=0.9965`).
  - Companion QC: `scripts/data_qc.go` (`602L`), `scripts/compute_rnafold.py` (`133L`).
- **Non-Obvious Traps Disclosed in Audit `892be984` & `DATA_QC.md`:**
  1. **Severe replicate dropout:** `elp1_dmso_lib1_rep1` `85.5%` NA, `elp1_nvs_lib2_rep1` `90.0%` NA (`0` consensus at `13,979 / 15,422` `dmso` means).
  2. **`RunSyntheticAsymNull200` df bug:** `ComSIM` gave `0.75` (`150/200`) FWER because conditioning on small `nCom` vs `21–24` nuisance columns lacked small-sample F/bootstrap df adjustment over HC3 `1/(1-h_i)`, and `ds.Z1[:800]` took alphabetically `-3='A'`-sorted rows.
  3. **`IshigamiBiophys` Tobit $\sigma$ blowup (`R² = -5.02..-6.08`):** Under `97.7%` left-censoring, `dLogSigma = MillsRatio(z)*z < 0` drove `sigma` upward (plus `[-25,25]` fit vs `[-18,18]` predict mismatch). Invalidated comparator not used for kill.
  4. `ConvergedDenseMLP_H24` over-regularized at `l2=1e-2`; `data_qc.go` used mean vs `data.go` `medianValid`; `blind_demix` correlated ray 2 against `RG - NVS` noise floor rather than `RG - DMSO`/`NVS - DMSO`.

---

## 5. Verified Quantitative Results & Audit Ledger (`v0.1` `DEV` Only)

- **Floor & Common Support Collapse (`ELP1 DEV`, `N = 16,133`):**
  - `97.7%` of variants sit at `<= 1%` PSI in **all three arms** (`dmso` `15,068/15,422`, `rg` `15,525/15,885`, `nvs` `14,695/15,048`), due to *ELP1* exon 20's ultra-weak upstream 3'SS (Wong et al. 2018).
  - Common interior `[1%, 99%]` for `rg & nvs` = **`138` (`0.86%`)** (`105` all-3 interior; `p = 210 > N = 138` rank-deficient).
  - Cross-library replicate ceiling `R²_rep(rg - nvs)`: **`0.0287`** (`all`, `N=9,935`) / **`0.0062`** (`union_active`, `N=218`) on `psi`; **`0.0005`** / **`0.0016`** (`N=539`) on `log10` → **`>99%` of active `rg - nvs` variance is noise**.
- **6-Cell Sequence-Cluster Generalization (`MonoRank1_SIM` vs `MonoRank2_HardOrtho`, `R2_all / R2_unc`):**
  - `dmso psi` (`249`): `0.6177/0.2040` vs `0.6179/0.2215` (`dSIM [-0.0199,+0.0162]`, `gap=-0.0076`)
  - `nvs psi` (`228`): `0.6473/0.1072` vs `0.6626/0.1632` (`[+0.0028,+0.0338]`, `gap=-0.0179`)
  - `rg psi` (`205`): `0.6085/0.0507` vs `0.6167/0.0659` (`[-0.0011,+0.0172]`, `gap=-0.0133`)
  - `dmso log10` (`415`): `0.5366/-0.7954` vs `0.5491/-0.6956` (`[-0.0090,+0.0466]`, `gap=+0.0062`)
  - `nvs log10` (`674`): `0.5451/-0.0858` vs `0.5549/-0.0383` (`[-0.0029,+0.0244]`, `gap=+0.0149`)
  - `rg log10` (`400`): `0.5859/-0.4011` vs `0.5958/-0.3245` (`[-0.0199,+0.0455]`, `gap=+0.0131`)
  - `switch_gap <= 0.0149 << 0.12` (`0/6`); `MonoRank2` ties `MonoRank1` on `5/6`.
- **`rg - nvs` Selectivity, Demixing & `dd`:**
  - `MonoRank1_SIM_diff` (`r2_union_active` = `-0.0847` psi / `-0.0714` log10) beats `MonoRank2_HardOrtho_diff` (`-0.2780` / `-0.1511`).
  - `BlindDemix`: recovers basal `DMSO` (`|r_A| = 0.4993 / 0.5075` psi, `0.5910 / 0.6030` log10), noise-floor ray 2 (`|r_B| <= 0.0496`, `cone = 80.77°–85.98°`).
  - **`dd_rg_vs_nvs`:** **`0 / 0 / 0 / 0`** BH05 hits across `Naive / Unmatched / ComSIM / ComHO` on both `psi` (`Com N=126`, `minP=0.3599`) and `log10` (`Com N=191`, `minP=0.0472`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Primary Assay Trap (`POISONED_TRAP`):** *ELP1* exon 20's ultra-weak 3'SS pins `97.7%` of all `32,244` 5'SS sequences to `<= 1%` PSI, leaving `138` overlapping interior variants and `R²_rep(rg - nvs) <= 0.0062`. Do **not** revisit `GSE221868_elp1_psi.csv.gz` (and *SMN2* `N=285` is underpowered + saturated by Ishigami's 351-param Bayesian model, `LLR=117.4`).
- **Kernel Salvage:** Verified pure-Go Tobit + `MonoRank2-HardOrtho` + Extreme-Ray Cone + G7b HC3 engine (`workspaces/cld17_splicedrug_ortho_demix/go_engine/`, no new `P-XX` minted since `P-01` already existed).

---

## 7. Resurrection Conditions & First Steps

Only resurrect via the **100% untouched companion endogenous HeLa RNA-seq** `GSE221868_exon_skipping.filtered.psi.csv.gz` (`22 MB`, `189,087` exons × `2,521` 5'SS motifs, flagged in `BANK_SPLICEDRUG_DD` / `NARROW_WEDGE`):
1. Freeze a fresh gene/chromosome-clustered `50/25/25` split completely independent of `ELP1`.
2. Run a 15-min QC checking whether hg38 exon coordinates and raw `IJC/SJC` counts are recoverable AND whether cross-replicate `R²_rep >= 0.25` holds on within-5'SS allelic-manifold residuals (`PSI_drug - PSI_hat(PSI_DMSO; E_5'SS)`) in responsive strata (`E > 1.5`).
3. Kill immediately if `rMATS` low-count binomial noise dominates residuals; validate externally on public risdiplam/branaplam SMA RNA-seq if passing.
