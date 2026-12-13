# Fast-Kill Report (`KILL_REPORT.md`) — `cld108_dms_floor_epistasis`

- **Verdict:** **`DROPPED` / `PROBED_KILL` at `v0.1` (`DEV`-only)**
- **AvsB Ledger Codes:** `stage = S3_PROBED`, `status = PROBED_KILL`, `reason_code = NO_HEADROOM` *(Task B `ClinVar` `NO_HEADROOM` + Task A `ALREADY_SOLVED` headroom vs 2018 unweighted Forward-SIM)*
- **UTC Window (`v0.05`/`v0.1` Final Run):** `2026-12-13T11:38:17Z` -> `2026-12-13T11:40:29Z` (`2m 12s`)
- **Go Test Suite (`go test -count=1 -v ./...`):** `8 / 8` PASS (`15.537s`, including planted floor-censoring oracle-fail `Raw=1.000, RINT=1.000, BC=1.000` vs `WLS=0.000, Tobit=0.008, ESN=0.000`)
- **Engine SHA256 (`sim_engine.go:dms_models.go`):** `657ce140d20da525a7a08cc4e04c2fd1424be23fa7878160d6e3b18cac2b03e8:6b01742b73c4599bcce74668446ee6fd51ed3d9a068a9ff25bf7a0a285f462bc`
- **Harness SHA256 (`eval_harness.go`):** `681a024616ac80083d846649b54ea13e9c6a67b524092ee3b616ca884d398f80`

---

## 1. Vault & Split Integrity Verification

- **Strict Vault Isolation:** `VAL_DEV` (`90` clusters / `285` score sets / `203` human) and `VAULT_FINAL` (`80` clusters / `727` score sets / `448` human) remain **100% sealed and untouched** (`0` non-`DEV` files on disk after post-audit purge).
- **`DEV` Audit Scope (`results/DATA_QC.md`):** `1,075` `DEV` score sets across `165` `<= 30%` BLASTP + metadata clusters (`cluster_splits.tsv` SHA256 `14e9bbe412601d6b0c19a96d48f52c78118d63b383203fec397a5e0a1271caf4`); `129` targeted primary `DEV` sets audited (`Task A = 9` multi-mutant sets across `5` clusters; `Task B = 31` `ClinVar`-matched human sets across `10` clusters spanning all 5 `dev_fold`s, `22` sets / `8` clusters with `pi_floor > 0.05`).
- **Pre-Kill Integrity Fix (Audit `5d17d391`):** Caught and patched `scripts/build_splits.py` to also union on `externalIdentifiers` (UniProt/Ensembl/RefSeq), `targetAccession.gene`, and clean `targetGenes.name` (purging `11` newly non-`DEV` scratch files including genomic-DNA `TP53` `urn:mavedb:00001213-a-1`), alongside fixing `ACATCombine` clamping, unlabeled Box-Cox imputation medians, and IRLS logistic I-spline comparators (`Logistic-ForwardSIM` / `P02-Logistic-SIM`).

---

## 2. Exact Verified `v0.1` Results (`DEV` Only)

### Task A — Multi-Mutant Floor-Censoring Nulls (`200` reps) & Held-Out 5-Fold Pair-Disjoint CV (`C = 5` clusters)

| Screen | `N` | `pi_floor` | `Raw-OLS` FWER | `Rank-INT` FWER | `Box-Cox` FWER | `Unwt-SIM` FWER | `WLS-ACAT` FWER | `WLS-ESN` FWER | `Tobit-ACAT` FWER | `RepSwap_WLS` | `RMSE Raw -> Unwt -> WLS -> Tobit -> JointLat` | `Contact@50 Raw -> Tobit` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `YAP65_WW` (`00000002-a-2`) | 8000 | 0.244 | 1.000 | 1.000 | 1.000 | 0.020 | 0.010 | 0.000 | 0.015 | 0.000 | `0.6621 -> 0.5498 -> 0.5477 -> 0.5476 -> 0.5203` | `0.36 -> 0.26` |
| `BRCA1_Y2H` (`00000003-b-2`) | 4758 | 0.084 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.000 | 0.010 | 0.000 | `0.9432 -> 0.9419 -> 0.9418 -> 0.9418 -> 1.0719` | `0.00 -> 0.00` |
| `RBD_Bind` (`00000044-a-2`) | 8000 | 0.327 | 1.000 | 1.000 | 1.000 | 0.025 | 0.020 | 0.000 | 0.020 | NA | `0.8550 -> 0.6296 -> 0.6219 -> 0.6215 -> 0.6874` | `0.00 -> 0.00` |
| `avGFP` (`00000080-a-2`) | 8000 | 0.537 | 1.000 | 1.000 | 1.000 | 0.015 | 0.020 | 0.000 | 0.020 | NA | `0.2859 -> 0.2350 -> 0.2302 -> 0.2295 -> 0.2217` | `0.00 -> 0.00` |
| `GB1_IgG` (`00000105-a-1`) | 8000 | 0.428 | 1.000 | 1.000 | 1.000 | 0.010 | 0.030 | 0.000 | 0.020 | NA | `0.3667 -> 0.2885 -> 0.2833 -> 0.2926 -> 0.2324` | `0.18 -> 0.14` |

### Task B — Out-of-Fold `ClinVar` Pathogenicity Across `<= 30%`-Disjoint Target Clusters

**Common Support (All `10` `DEV` Clusters, `N = 3,706`):**

| Method | AUROC | `ΔAUROC 95% CI` vs Raw | AUPRC | `ΔAUPRC 95% CI` vs Raw | Deviance | `ΔDev 95% CI` vs Raw | Mean Gene AUROC |
|---|---:|---|---:|---|---:|---|---:|
| `Raw-Depositor` | **0.7350** | `[0.0000, 0.0000]` | 0.7841 | `[0.0000, 0.0000]` | **1.2143** | `[0.0000, 0.0000]` | 0.8126 |
| `SynStop-Linear` | 0.6904 | `[-0.0776, +0.0092]` | 0.7433 | `[-0.0793, +0.0255]` | 1.4658 | `[+0.0062, +0.5518]` | 0.8126 |
| `Rank-INT` | 0.7397 | `[-0.0085, +0.0180]` | 0.7841 | `[-0.0112, +0.0097]` | 1.2551 | `[+0.0049, +0.0749]` | 0.8126 |
| `Box-Cox` | **0.7402** | `[-0.0049, +0.0160]` | **0.7910** | `[-0.0035, +0.0164]` | 1.2159 | `[-0.0134, +0.0148]` | 0.8126 |
| `Logistic-ForwardSIM` | 0.6973 | `[-0.0766, +0.0095]` | 0.7425 | `[-0.0840, +0.0311]` | 1.3345 | `[-0.0183, +0.2408]` | 0.8155 |
| `P02-Tobit-EB` | 0.6192 | `[-0.2007, -0.0074]` | 0.6777 | `[-0.1649, -0.0036]` | 1.4862 | `[+0.1143, +0.4571]` | 0.8098 |
| `P02-BoxCox-EB` | 0.7156 | `[-0.0702, +0.0270]` | 0.7332 | `[-0.1010, +0.0052]` | 1.2820 | `[+0.0094, +0.1215]` | **0.8158** |
| `P02-Logistic-SIM` | 0.6636 | `[-0.1386, +0.0001]` | 0.6969 | `[-0.1400, -0.0035]` | 1.3754 | `[+0.0084, +0.3148]` | 0.8064 |

- **Floored `pi > 0.05` Common Support (`8` Clusters, `N = 3,510`):** `Box-Cox` (`AUROC = 0.6732`, `AUPRC = 0.6987 [Δ +0.0024..+0.0709]`, `Dev = 1.3411 [Δ -0.1223..-0.0102]`) significantly outperforms `Raw-Depositor` (`0.6514 / 0.6560 / 1.3934`), whereas **all three `P-02` methods perform worse** (`P02-Tobit-EB`: `0.5183 / 0.5075 / 1.9190`; `P02-BoxCox-EB`: `0.6300 / 0.6108 / 1.4784`; `P02-Logistic-SIM`: `0.5871 / 0.6502 / 1.5529`).
- **Full Coverage incl. `MNAR 0-out NA` (`10` Clusters, `N = 3,826`):** `BoxCox-ImputeMed` (`0.7297 / 0.7845 / 1.2311`) and `Raw-ImputeMed` (`0.7249 / 0.7777 / 1.2289`) outperform `P02-CountRescue-BC` (`0.7142 / 0.7186 / 1.3020`, though per-gene mean AUROC nudges from `0.7991` to `0.8110`, matching `BoxCox-ImputeMin` `0.8103`).
- **`BRCA1_E3` (`00000003-a-2`) Single-Mutant Deconvolution (`N = 85`: `39` P/LP, `46` B/LB):** `Raw AUROC = 0.8250, AUPRC = 0.8525` vs `JointLatentTobitSIM AUROC = 0.8317 (+0.0067 < +0.02), AUPRC = 0.8372 (-0.0153)`.

---

## 3. Root-Cause Diagnosis

1. **Task B Exact Kill Condition (3) Triggered:** The hypothesis that synonymous/nonsense re-anchoring, empirical-Bayes SE shrinkage, or Tobit/I-spline floor indicators improve cross-gene `ClinVar` pathogenic/benign calibration fails on real `DEV` data (`<= 30%`-disjoint clusters). Cross-assay pooled calibration is degraded by assay-specific threshold geometry (`syn-stop` span differences across genes), whereas simple within-assay quantile/power alignment (`Box-Cox` / `Raw-Depositor`) dominates all `P-02` variants on pooled AUROC, AUPRC, and binomial deviance.
2. **Task A `ALREADY_SOLVED` by 2018 Unweighted `ForwardSIM`:** Although `MaveDB` double-mutant screens genuinely suffer severe floor censoring (`pi_floor = 0.244–0.537`) where linear OLS, `Rank-INT`, and `Box-Cox` inflate `FWER` to `1.000`, standard 2018 **`Unwt-ForwardSIM`** (Otwinowski et al. *PNAS* 2018) *already* holds `FWER = 0.010–0.025 <= 0.05` across all 5 screens and captures `97.7%–99.99%` of the fixed-$\eta$ held-out CV RMSE improvement (`WLS-SIM` / `Tobit-SIM` change RMSE by only `-2.33%` to `-0.01%` vs `Unwt-ForwardSIM`, while structural `Contact@50` slightly drops from `0.36 -> 0.26` on `YAP65_WW` and `0.18 -> 0.14` on `GB1_IgG`). Refitting single-mutant $\theta_m$ jointly inside doubles (`JointLatent`) mirrors existing joint solvers (MAVE-NN / MoCHI) rather than isolating a `P-02` advantage and degrades held-out RMSE on `BRCA1_Y2H` (`+13.8%`) and `RBD_Bind` (`+9.2%`).

---

## 4. 2-Minute Salvage Sweep

1. **`MNAR output_count == 0 -> NA` Depositor Dropouts (Data-Hygiene Salvage):** Primary `MaveDB` count files (`F9` `00001200`, `LMNA` `00001333`, `BRCA1 Y2H` `00000003-b-*`) reveal systematic missing-not-at-random loss-of-function `NA` omissions in `/scores` (`6.9%–19.3%`) despite `output_count == 0` and positive `input_count` in `/counts`. Recovering those dropouts lifts per-gene `ClinVar` `MeanGeneAUC` slightly (`0.7991 -> 0.8103–0.8110`), though simple count-min imputation inside `Box-Cox` or depositor pipelines suffices—no `P-02` Forward-SIM machinery is required.
2. **`MaveDB` Split-Clustering Hygiene:** Genomic-DNA or non-coding screens (`00001213-a-1`) often omit `mappedHgncName` / `mapped-genes` while carrying `targetGenes.name`, `targetAccession.gene`, or `externalIdentifiers` (`UniProt`/`Ensembl`/`RefSeq`); future `MaveDB` benchmarks must union on all five fields.
3. **`P-02` Registry Disposition:** `P-02` (`WLS-ForwardSIM` + $E_{\text{SN}}$) is now `0 / 3` across yeast (`Bloom 2015`, `Costanzo 2016/2021`) and `MaveDB` (`cld108`). No new primitive was created; `docs/triage/PRIMITIVES_REGISTRY.md` is not incremented.

---

## Post-Kill Dataset Salvage & Spinoff Reflection

> **Reflection Question:** *"Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

1. **Candidate Salvage & Spinoff Pitched (`mave_multiax_oddspath`):**
   Based on two real anomalies in `cld108` `DEV` (`data_qc.json` and `v0.1`):
   - *(Angle 1 — Count-Level `output_count == 0` MNAR Hurdle):* Depositor `/scores` omit `6.9%–19.3%` of `output_count == 0` variants as `NA` despite `5×–10×` ClinVar Pathogenic enrichment in `F9`/`LMNA` (`BRCA1 Y2H`), lifting within-gene `MeanGeneAUC` (`0.7991 -> 0.8110`) when restored from `/counts` while hurting pooled AUROC under naive floor imputation.
   - *(Angle 2 — Multi-Assay & Bidirectional GoF/LoF `OddsPath` Calibration):* Closing the `0.8126` per-gene vs. `0.7350` cross-gene pooled AUROC gap across genes carrying `2–6` paired MaveDB assays (`9/10` `DEV` clusters), including bidirectional `GoF`+`LoF` targets (`GCK`, `KCNQ1`, `LMNA`) where `SynStop-Linear` collapsed (`0.4990` on floored clusters).

2. **Adversarial Literature & Scoop-Check Audit (`research` Subagent `4e7f9113`):**
   - **Angle 1 (`SCOOPED / CROWDED — DO NOT LAUNCH`):** `Lilace` (*Genome Biol* Jan 2026, `10.1186/s13059-026-03934-1`) published a Bayesian Dirichlet-Multinomial count/dropout model specifically for FACS-binned DMS (alongside `Rosace` 2024, `DiMSum` 2020, `mutscan`/`edgeR` 2023). Moreover, raw `/counts` are absent for `41.9%` of Task B `DEV` sets (`50.8%` of human `DEV` sets), only `3/10` Task B clusters exhibit `MNAR 0-out NA > 0`, and `10/13` affected sets (`76.9%`: `F9` `5/5`, `LMNA` `5/6`) are FACS-`binned` screens already targeted by `Lilace`.
   - **Angle 2A — Single-Assay Label-Free `Syn/Stop` Mixture (`SCOOPED / CROWDED — DO NOT LAUNCH`):** Heavily saturated by `ExCALIBR` (*bioRxiv* May 2025, `10.1101/2025.04.29.651326`), `MaveMD` (*Genome Med* Sept 2026, `10.1186/s13073-026-01782-z`), the `IGVF CVFG Pillar Project` (*bioRxiv* Feb 2026, `10.64898/2026.02.14.705848`), `acmgscaler` (*Bioinformatics* 2025, `10.1093/bioinformatics/btaf503`), `maveLLR` (Roth lab), and `ClinMAVE` (*NAR* Jan 2026, `10.1093/nar/gkaf1102`).
   - **Angle 2B — Correlated Multi-Assay + Bidirectional GoF/LoF + Control-Starved Calibration (`PARTIALLY SCOOPED — NARROW WEDGE`):** Closest incumbent `Calhoun et al.` (*Genome Med* July 2026, `10.1186/s13073-026-01715-w`) combines multiple MAVEs (`TP53`, `LDLR`, `PTEN`) via supervised per-gene RF/NB, leaving a narrow methodological wedge around correlated-assay covariance discounting (`ClinGen SVI` non-double-counting), non-monotonic `GoF`+`LoF` mixtures, and low/zero-control genes.

3. **Final Spinoff Disposition — `PASSED BY O.J.R. (Option 2)`:**
   Given dense 2025–2026 IGVF/AVE/ClinGen consortium saturation (`ExCALIBR`, `MaveMD`, `Pillar Project`, `Lilace`, `Calhoun et al.`) and limited `DEV` raw-count coverage, O.J.R. elected **not** to launch the spinoff track (`PASSED — CROWDED CONSORTIUM WEDGE`), while banking the newly discovered benchmarks as `L0_SCOUTED` Atlas cards (`igvf_cvfg_pillar_project_2026`, `clinmave_nar2026`) and enriching `mavedb_dms_repository.md`.
