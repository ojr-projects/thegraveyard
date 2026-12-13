# TOMB — `Multicollis-maximalis` / `cld108_dms_floor_epistasis` (`P-02` × `MaveDB`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `870ccd03501b09daeff2ec540244eb11d29b8368`) |
| **Source Subpath** | `workspaces/cld108_dms_floor_epistasis/` (`v0.05`/`v0.1`, pure Go `go_probe/`) |
| **Kill Date** | `2026-12-13` (`2m 12s` `v0.1` run, `2026-12-13T11:38:17Z` -> `11:40:29Z`; pre-kill integrity audit `5d17d391`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`PROBED_KILL`, AvsB `stage = S3_PROBED`, `reason_code = NO_HEADROOM`) |
| **Vault / Split Status** | **`VAL_DEV` (`90` clusters / `285` sets / `203` human) & `VAULT_FINAL` (`80` / `727` / `448`) = 100% SEALED UNTOUCHED** (`TestVaultIsolation` + `7` unit tests PASS `15.537s`; `cluster_splits.tsv` SHA256 `14e9bbe4...1271caf4`) |
| **Engine / Harness Lock** | `sim_engine.go:dms_models.go` SHA256 `657ce140...2b03e8:6b01742b...a285f462bc`; `eval_harness.go` SHA256 `681a0246...d398f80` |
| **Source Footprint** | `832,193` bytes (~`813 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld108_dms_floor_epistasis/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-02` `WLS-ForwardSIM` + `Tobit-ForwardSIM` + $E_{\text{SN}}$)
Test whether primary `MaveDB` DMS and SGE screens suffer from lower detection / lethality floors (`lod_floor`, `output_count == 0 -> NA` MNAR depositor dropouts), right saturation, and two-component heteroscedasticity
$$y_i = \max(L,\, g(\eta_i + \varepsilon_{b,i}) + \varepsilon_{t,i}), \qquad v_i = \sigma_{\text{rep},i}^2 + \sigma_t^2 + \sigma_b^2\,(g'(\eta_i))^2,$$
such that Neyman-orthogonalized `WLS-ForwardSIM` / `Tobit-ForwardSIM` against $[g'(\eta) X_{\text{add}}, \partial_\alpha g(\eta)]$ plus De la Peña self-normalized $E_{\text{SN}}$ outperforms linear/inverse baselines (`Raw-OLS`, `Rank-INT`, `Box-Cox`, `SynStop-Linear`) AND 2018 unweighted `ForwardSIM` (`Unwt-ForwardSIM`) across:
- **Task A (Multi-Mutant Epistasis):** Calibrated `FWER <= 0.05` on planted floor-censoring nulls AND `>= 5.0%` held-out 5-fold pair-disjoint CV RMSE reduction over `Unwt-ForwardSIM`.
- **Task B (`ClinVar` Cross-Gene Calibration & Single-Mutant Deconvolution):** Strictly beat all baselines (`Raw-Depositor`, `SynStop-Linear`, `Rank-INT`, `Box-Cox`, `Logistic-ForwardSIM`) on out-of-fold `<= 30%`-disjoint `ClinVar` pathogenic/benign AUROC/AUPRC/deviance (`P02-Tobit-EB`, `P02-BoxCox-EB`, `P02-Logistic-SIM`, `P02-CountRescue-BC`), plus `>= +0.02` AUROC on `BRCA1_E3` (`00000003-a-2`) `JointLatentTobitSIM` single-mutant deconvolution.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Sources:** Primary `MaveDB` catalog + raw `/scores` & `/counts` + NCBI `ClinVar` (`122,591` GRCh38 `DEV`-gene rows; verified `1,391/1,391` `100%` `dbIdentifier == AlleleID` on `DEV` `BRCA1`).
- **Union-Find Clustering (`splits/SPLIT_PROTOCOL.md`, immutable salt `multicollis_cld108_mavedb_v1_20261213`):**
  1. All-vs-all `blastp` (`-evalue 1e-2`): merge if `pident >= 30.0%`, `align_len >= 25 aa`, and `align_len / min(qlen, slen) >= 0.50` (`58,503` edges merged).
  2. Same `experimentSetUrn`.
  3. Same gene identifier unioned across **all 5 fields**: `mappedHgncName`, `mapped-genes`, `targetAccession.gene`, `externalIdentifiers` (UniProt/Ensembl/RefSeq), and clean `targetGenes.name`.
- **Partition (`sha256(f"{SALT}:{cluster_id}") % 100`):**
  - `DEV` (`0..49`): `165` clusters / `1,075` score sets / `397` human (`129` targeted sets audited; Task A = `9` sets across `5` clusters `YAP65`, `BRCA1`, `RBD`, `avGFP`, `GB1`; Task B = `31` `ClinVar` human sets across `10` clusters spanning all `5` `dev_fold`s, `22` sets / `8` clusters with `pi_floor > 0.05`).
  - `VAL_DEV` (`50..74`): `90` / `285` / `203` (**SEALED**). `VAULT_FINAL` (`75..99`): `80` / `727` / `448` (**SEALED**). Zero homology/`experimentSetUrn`/gene leaks.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Engine (`go_probe/`, `~5,000` LOC):**
  - `sim_engine.go`: `NewClampedCubicBSpline`, `EvalISplineAndDeriv`, `FitWeightedForwardSIM`, two-component IRLS NNLS `fitTwoVarNNLS` / `FitTwoComponentWLSForwardSIM`, `TobitForwardSIMModel`.
  - `dms_models.go`: `LoadMultiMutantSetDEV`, `LoadClinVarSetDEV`, `FitJointLatentTobitSIM`, `FitLogistic1D`, `ComputeAUROC`/`ComputeAUPRC`.
  - `combiners.go`: `ACATCombine` (clamped at `1e-300`), `ESNSelfNormalized`, `EBHProcedure`, `VWHMPCombine`, `BYFDR`, `HotellingT2P`.
  - `linalg.go`, `dataqc.go`, `splits.go`, `eval_harness.go`, `probe_test.go` (`8/8` tests incl. `TestVaultIsolation`, `TestNeymanOrthogonality`, `TestPlantedFloorOracleFail` where `Raw=RINT=BC=1.000` vs `WLS=0.000, Tobit=0.008, ESN=0.000`).
- **Python Scripts (`scripts/`):** `build_splits.py` (`329L`), `download_dev_slice.py`, `download_dev_targeted.py`, `fetch_mavedb_catalog.py`, `harvest_literature.py`.
- **Non-Obvious Traps Caught (`Audit 5d17d391`):**
  1. Genomic-DNA screens (`TP53` `urn:mavedb:00001213-a-1`) omit `mappedHgncName` while carrying `externalIdentifiers`/`targetGenes.name` — clustering *must* union all 5 gene/accession fields (purged `11` leaked scratch files pre-run).
  2. `ACATCombine` needed `1e-300` clamping to prevent underflow.
  3. Box-Cox `ClinVar` imputation anchors must use unlabeled `MedSynBC`/`FloorBC` rather than labeled sets.
  4. Binary `{0,1}` pathogenicity requires IRLS logistic (`FitLogisticMulti` over `NewClampedCubicBSpline(8)`), not Gaussian MSE.

---

## 5. Verified Quantitative Results & Audit Ledger (`v0.1` `DEV` Only)

### A. Task A — Multi-Mutant Floor Nulls (`200` reps) & 5-Fold Pair-Disjoint CV (`C = 5` clusters)
- **Nulls (`Raw / Rank-INT / Box-Cox` vs `Unwt-SIM / WLS-ACAT / WLS-ESN / Tobit-ACAT`):**
  - `YAP65_WW` (`00000002-a-2`, `N=8000`, `pi_floor=0.244`): `1.000 / 1.000 / 1.000` vs `0.020 / 0.010 / 0.000 / 0.015`; RMSE `0.6621 (Raw) -> 0.5498 (Unwt) -> 0.5477 (WLS) -> 0.5476 (Tobit) -> 0.5203 (JointLat)`; `Contact@50` `0.36 -> 0.26`.
  - `BRCA1_Y2H` (`00000003-b-2`, `N=4758`, `pi=0.084`): `0.000 / 0.000 / 0.000` vs `0.010 / 0.010 / 0.000 / 0.010`; RMSE `0.9432 -> 0.9419 -> 0.9418 -> 0.9418 -> 1.0719 (JointLat +13.8%)`.
  - `RBD_Bind` (`00000044-a-2`, `N=8000`, `pi=0.327`): `1.000 / 1.000 / 1.000` vs `0.025 / 0.020 / 0.000 / 0.020`; RMSE `0.8550 -> 0.6296 -> 0.6219 -> 0.6215 -> 0.6874 (JointLat +9.2%)`.
  - `avGFP` (`00000080-a-2`, `N=8000`, `pi=0.537`): `1.000 / 1.000 / 1.000` vs `0.015 / 0.020 / 0.000 / 0.020`; RMSE `0.2859 -> 0.2350 -> 0.2302 -> 0.2295 -> 0.2217`.
  - `GB1_IgG` (`00000105-a-1`, `N=8000`, `pi=0.428`): `1.000 / 1.000 / 1.000` vs `0.010 / 0.030 / 0.000 / 0.020`; RMSE `0.3667 -> 0.2885 -> 0.2833 -> 0.2926 -> 0.2324`; `Contact@50` `0.18 -> 0.14`.
- **Verdict:** 2018 `Unwt-ForwardSIM` already captures **`97.7%–99.99%`** of fixed-`eta` RMSE reduction (`WLS`/`Tobit` gain `0.01%–2.33% < 5.0%` bar).

### B. Task B — Unseen `ClinVar` Target Clusters (`<= 30%`-Disjoint)
- **Common Support (`10` clusters, `N = 3,706`):** `Box-Cox` (`AUROC 0.7402`, `AUPRC 0.7910`, `Dev 1.2159`), `Rank-INT` (`0.7397 / 0.7841 / 1.2551`), & `Raw-Depositor` (`0.7350 / 0.7841 / 1.2143`) beat **`P02-BoxCox-EB`** (`0.7156 / 0.7332 / 1.2820`), `Logistic-ForwardSIM` (`0.6973 / 0.7425 / 1.3345`), `SynStop-Linear` (`0.6904 / 0.7433 / 1.4658`), **`P02-Logistic-SIM`** (`0.6636 / 0.6969 / 1.3754`), & **`P02-Tobit-EB`** (`0.6192 / 0.6777 / 1.4862`).
- **Floored `pi > 0.05` (`8` clusters, `N = 3,510`):** `Box-Cox` (`0.6732 / 0.6987 [ΔAUPRC +0.0024..+0.0709] / Dev 1.3411 [Δ -0.1223..-0.0102]`) significantly beats `Raw-Depositor` (`0.6514 / 0.6560 / 1.3934`), whereas all three `P-02` variants trail (`0.5183–0.6300`).
- **Full Coverage incl. `MNAR 0-out NA` (`10` clusters, `N = 3,826`):** `BoxCox-ImputeMed` (`0.7297 / 0.7845 / 1.2311`) beats `P02-CountRescue-BC` (`0.7142 / 0.7186 / 1.3020`; `MeanGeneAUC` `0.8110` vs `BoxCox-ImputeMin` `0.8103` & `Raw-ImputeMed` `0.7991`).
- **`BRCA1_E3` (`N=85`, `39 P/LP, 46 B/LB`):** `Raw` `AUROC 0.8250 / AUPRC 0.8525` vs `JointLatentTobitSIM` `0.8317 (+0.0067 < +0.02) / 0.8372 (-0.0153)`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Both Hypotheses Falsified Cleanly:** `Unwt-ForwardSIM` (Otwinowski et al. *PNAS* 2018) *already solves* MaveDB multi-mutant floor censoring at `FWER <= 0.025`, while pooled cross-gene `ClinVar` calibration is degraded by `syn-stop` span heterogeneity across genes (simple within-assay `Box-Cox` wins).
2. **`P-02` Status:** Now **`0 / 3`** across yeast (`Bloom`, `Costanzo`) and human DMS (`MaveDB`). No primitive increment minted.
3. **MaveDB Data-Hygiene Discoveries:**
   - Primary `/counts` expose `6.9%–19.3%` `MNAR output_count == 0 -> NA` depositor omissions (`F9` `00001200`, `LMNA` `00001333`, `BRCA1 Y2H` `00000003-b-*`), though simple min-imputation reproduces the `MeanGeneAUC` nudge without `ForwardSIM`.
   - Post-kill spinoff audit (`mave_multiax_oddspath`, `research 4e7f9113`) found `Angle 1` (`Lilace` *Genome Biol* Jan 2026) and `Angle 2A` (`ExCALIBR`, `MaveMD`, `IGVF CVFG Pillar`, `ClinMAVE`) **crowded/scooped**, and `41.9%` of Task B `DEV` sets lack `/counts`; O.J.R. passed (`PASSED — CROWDED CONSORTIUM WEDGE`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen single-assay DMS calibration or `P-02` (`WLS-ForwardSIM`) on `MaveDB`. The only narrow unscooped angle remaining in `MaveDB` (`PASS`ed by O.J.R. here) is correlated multi-assay covariance discounting (`ClinGen SVI` non-double-counting) + bidirectional `GoF`+`LoF` mixtures (`GCK`, `KCNQ1`, `LMNA`) on zero/low-control genes beyond `Calhoun et al.` (*Genome Med* July 2026).
