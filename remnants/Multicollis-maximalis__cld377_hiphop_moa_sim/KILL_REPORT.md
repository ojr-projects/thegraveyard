# Phase 0 Kill Report (`KILL_REPORT.md`) — `cld377_hiphop_moa_sim`

- **Verdict:** **`DROPPED` / `PHASE_0_KILL`** (`2026-12-13`, confirmed by O.J.R. at Phase-0 Pause Gate)
- **AvsB Ledger Target:** `cld377` (`P-02__yeast_hiphop_chemogenomics_barseq`), `stage = S2_DEEP`, `status = REJECTED`, `reason_code = DATA_ACCESS_FRICTION` *(compounded by `NARROW_GAP` / existing MDR-hub normalization & `L08` repeat risk)*
- **Vault & Data Status:** Zero data matrices downloaded; `0` real-data rows touched; Phase 1 (`SPLIT_PROTOCOL.md`, `DATA_QC.md`, `v0.05`) never started.
- **Registry Disposition:** `P-02` (`WLS-ForwardSIM` + $E_{\text{SN}}$) is now `0 / 4` (`09_scalefree_me`, `10_scalefree_sga`, `cld108_dms_floor_epistasis`, `cld377_hiphop_moa_sim`). No new primitive was created; `docs/triage/PRIMITIVES_REGISTRY.md` (`NOVEL_METHOD_COUNTER`) is not incremented.

---

## 1. Phase-0 Kill Anatomy

1. **Dead / Gated Primary Data Mirrors (`2026-12-13`):**
   - The UBC HIPHOP portal (`http://chemogenomics.pharmacy.ubc.ca/HIPHOP/`, `https://...`, `chemogenomics.pharmsci.ubc.ca`, `matrika.pharmacy.ubc.ca:3838`, `chemogenomics.med.utoronto.ca`) and `MOSAIC` (`mosaic.cs.umn.edu`) are all dead / timed out / NXDOMAIN.
   - EMBL-EBI BioStudies `E-MTAB-2391` (`https://ftp.ebi.ac.uk/biostudies/fire/E-MTAB-/391/E-MTAB-2391/Files/`, IPv4 HTTP `200`) hosts **zero processed `FD-score` matrices**—only `3,850` raw Affymetrix TAG4 `.CEL` files (`~2.48 MB` each, **`~9.55 GB` total**, exceeding the `< 5 GB` scratch cap) plus `E-MTAB-2391.sdrf.txt` (`2.29 MB`).
   - Hoepfner et al. Dryad (`10.5061/dryad.v5m8v`, `1.47 GB` total: `HIP_scores.txt` `644.19 MB`, `HOP_scores.txt` `505.41 MB`, `HipHop_gene_correlation.csv.gz` `279.02 MB`, `Table_S1`–`S6.xls`) returns `HTTP 401` (`/api/v2/files/*/download`) and `HTTP 403` (`/downloads/file_stream/*`) to unauthenticated CLI/API downloads, requiring manual browser/OAuth download.
   - Downstream 2026 repos (`trypanosomatics/yeast_to_tryp`) carry only thresholded binary hit tables (`Lee.gene_drug_interaction_author` = `0.03 MB`), not full continuous fitness matrices.

2. **Platform Mismatch & Strong Existing 2014–2026 Incumbents (`LITERATURE_INDEX.md`):**
   - Both Lee et al. (2014) and Hoepfner et al. (2014) quantified strain barcodes via **Affymetrix TAG4 microarrays** (`genotyping by array`), not NGS Bar-seq (later `Piotrowski 2017` / `BEAN-counter` / `Barazandeh 2025` / `Dutta 2026`).
   - Cross-screen `Lee ↔ Hoepfner` replication was already published by the original authors in **Barazandeh, Kriti, Nislow & Giaever (2022, *BMC Genomics*, `PMC8915488`)**, merging `3,356` HIPLAB + `2,725` NIBR screens (`5,894 × 6,081` matrix) and replicating `66.7%` of Lee's 45 response signatures in NIBR (`81%` GO-enriched).
   - MDR hub (`PDR5`/`SNQ2`/`YOR1`) debiasing is already standard in field incumbents: **Hoepfner 2014** applies `MADL -> aMADL -> gene-wise middle-70% quantile SD z-scoring`, **Lee 2014** applies `FD-score` + `clearance >= 5.75`, **Piotrowski 2017** engineered `pdr1Δ pdr3Δ snq2Δ` sensitization, and **Simpkins 2019 (`BEAN-counter`, *Nat Protoc*)** uses LOWESS abundance normalization + LDA/SVD global component removal. Network MoA incumbents (**Wang 2017 `GIT`**, **Simpkins 2018 `CG-TARGET`**, **Forster 2022 `BIONIC`**) already substantially beat raw `FD-score`.

3. **High `L08` Repeat Risk (`P-02` `0 / 3` → `0 / 4`):**
   - Processed TAG4 microarray `FD-score` / `MADL` / gene-wise `z-score` matrices are continuous log2 ratios centered near zero rather than zero-inflated Bar-seq count floors—mirroring `10_scalefree_sga` (`pi_floor <= 0.0001`).
   - Promiscuous MDR hubs form a multi-factor rank-$r$ structure (captured by gene-wise trimmed z-scoring or SVD), not a 1D monotone link $g(\alpha_c + \beta_g)$.
   - Even on genuinely floored DMS data (`cld108`, `pi_floor = 0.244–0.537`), `Otwinowski 2018 Unwt-ForwardSIM` already captured `97.7%–99.99%` of gains.

---

## Post-Kill Dataset Salvage & Spinoff Reflection

> **Mandatory Question:** *"Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

**`NO_VIABLE_SPINOFF`** on `yeast_hiphop_chemogenomics_barseq` (`Lee 2014` + `Hoepfner 2014`) — the primary processed `Lee 2014` matrix is unhosted (`~9.55 GB` raw `.CEL` rebuild), `Hoepfner 2014` Dryad is CLI-gated (`401`/`403`), and MDR-hub rescaling, cross-screen `Lee ↔ Hoepfner` signature replication, and SGA network integration are `SATURATED_SCOOPED` (`Hoepfner 2014`, `Wang 2017 GIT`, `Simpkins 2018/2019`, `Barazandeh 2022`).

*(Future L0 scout note only, not launched here: two recent 2026 datasets surfaced during the Phase-0 search — **Dutta et al. (2026, *Nat Commun* `10.1038/s41467-026-73532-z`)**, profiling `520` barcoded natural *S. cerevisiae* isolates across `>600` compounds via true pooled Bar-seq, and **Coulombe-Huntington et al. (Jan 2026, *bioRxiv* `10.64898/2026.01.28.701823`)**, a human genome-wide CRISPR/Cas9 CGI matrix across `310` drugs with multidrug resistance modules — warrant independent `L0` data-access scouting if a fresh chemogenomics track is ever opened.)*
