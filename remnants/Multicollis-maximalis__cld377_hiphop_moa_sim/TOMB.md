# TOMB — `Multicollis-maximalis` / `cld377_hiphop_moa_sim` (`P-02` × Yeast `HIPHOP`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `d6df403e20e2ae6d40f4399815ccde374fb1dbe2`) |
| **Source Subpath** | `workspaces/cld377_hiphop_moa_sim/` (`Phase 0`, data-access & scoop gate) |
| **Kill Date** | `2026-12-13` (confirmed by O.J.R. at Phase-0 Pause Gate) |
| **Kill Category** | `PRE_EXEC_KILL` (`DROPPED / PHASE_0_KILL`, `DATA_ACCESS_FRICTION` + `NARROW_GAP` + `L08` repeat risk) |
| **Vault / Split Status** | **100% VIRGIN / ZERO DATA DOWNLOADED** (`0` real-data rows touched; Phase 1 never started) |
| **Registry Disposition** | **`P-02` (`WLS-ForwardSIM + E_SN`) drops to `0 / 4`** (`09_scalefree_me`, `10_scalefree_sga`, `cld108`, `cld377`) |
| **Source Footprint** | `16,075` bytes (`~16 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld377_hiphop_moa_sim/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Core Premise (`P-02` `WLS-ForwardSIM + E_SN` on `yeast_hiphop_chemogenomics_barseq`):** Fit a 1D monotone link $g(\alpha_c + \beta_g)$ to debias multidrug-resistance (`MDR`) hub promiscuity (`PDR5`, `SNQ2`, `YOR1`) and fitness floors across `Lee et al. (2014)` and `Hoepfner et al. (2014)` yeast chemical-genomic screens.
- **Phase-0 Gate:** Verify open CLI mirror availability and incumbent MDR-normalization methods prior to downloading.

---

## 3. Datasets, Accessions & Split/Vault Protocol

*(Zero splits built; mirror audit results preserved below for future dataset cards:)*
1. **UBC HIPHOP & MOSAIC portals:** `chemogenomics.pharmacy.ubc.ca`, `chemogenomics.pharmsci.ubc.ca`, `matrika.pharmacy.ubc.ca:3838`, `chemogenomics.med.utoronto.ca`, and `mosaic.cs.umn.edu` — all **dead / timed out / NXDOMAIN** as of `2026-12-13`.
2. **EMBL-EBI `E-MTAB-2391` (`HTTP 200`):** Contains **zero processed `FD-score` matrices** — only `3,850` raw Affymetrix TAG4 `.CEL` files (`~9.55 GB`, exceeding `<5 GB` cap).
3. **Hoepfner et al. Dryad (`10.5061/dryad.v5m8v`, `1.47 GB`: `HIP_scores.txt` `644 MB`, `HOP_scores.txt` `505 MB`, `HipHop_gene_correlation.csv.gz` `279 MB`):** Returns **`HTTP 401` / `HTTP 403`** to CLI/API downloads. Downstream `yeast_to_tryp` carries thresholded binary tables (`0.03 MB`) only.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

*(No code written; Phase-0 platform & algebraic mismatch diagnosis:)*
1. **Platform Mismatch:** Both Lee et al. (2014) and Hoepfner et al. (2014) used **Affymetrix TAG4 microarrays** (`genotyping by array`), NOT NGS Bar-seq (only later `Piotrowski 2017` / `Dutta 2026` used Bar-seq).
2. **Continuous Zero-Centered Scale (`L08` Repeat Risk):** Processed `FD-score` / `MADL` / gene-wise `z-score` matrices are continuous log2 ratios centered near 0 without zero-inflated Bar-seq count floors (`10_scalefree_sga` pattern), AND even on genuinely floored DMS (`cld108`, `pi_floor = 0.244–0.537`), 2018 `Unwt-ForwardSIM` already captured `97.7%–99.99%` of gains.
3. **Rank-$r$ vs 1D Link Geometry Mismatch:** Promiscuous MDR hubs (`PDR5`, `SNQ2`, `YOR1`) span a multi-factor rank-$r$ subspace (already handled by SVD/trimmed gene-wise z-scoring), not a 1D monotone scalar link $g(\alpha_c + \beta_g)$.

---

## 5. Verified Quantitative Results & Audit Ledger (`Phase 0` Incumbent Sweep)

- **Cross-Screen Replication Already Published:** **Barazandeh, Kriti, Nislow & Giaever (2022, *BMC Genomics*, `PMC8915488`)** already merged `3,356` HIPLAB + `2,725` NIBR screens (`5,894 × 6,081` matrix) and replicated `66.7%` of Lee's 45 response signatures in NIBR (`81%` GO-enriched).
- **MDR-Hub & MoA Incumbents Saturated:** `Hoepfner 2014` (`MADL -> aMADL -> middle-70% gene z-score`), `Lee 2014` (`FD-score + clearance >= 5.75`), `Piotrowski 2017` (`pdr1Δ pdr3Δ snq2Δ`), `Simpkins 2019` (`BEAN-counter` LOWESS + LDA/SVD global component removal), and network MoA models (`Wang 2017 GIT`, `Simpkins 2018 CG-TARGET`, `Forster 2022 BIONIC`) already exist.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **`NO_VIABLE_SPINOFF`** on `Lee 2014` + `Hoepfner 2014` (`TAG4` `.CEL`/gated Dryad + `SATURATED_SCOOPED`).
- **`P-02` Strategic Retire Signal:** Across `09_scalefree_me`, `10_scalefree_sga`, `cld108`, and `cld377`, `P-02` is `0 / 4`.
- **Two Unexplored 2026 `L0` Datasets Surfaced (Scout Note Only):**
  1. **Dutta et al. (2026, *Nat. Commun.* `10.1038/s41467-026-73532-z`):** Pooled Bar-seq across `520` natural *S. cerevisiae* isolates × `>600` compounds.
  2. **Coulombe-Huntington et al. (Jan 2026, *bioRxiv* `10.64898/2026.01.28.701823`):** Human genome-wide CRISPR/Cas9 CGI matrix across `310` drugs with multidrug resistance modules.

---

## 7. Resurrection Conditions & First Steps

**Never** reopen `Lee 2014` / `Hoepfner 2014` `TAG4` microarrays for 1D `ForwardSIM` MDR debiasing. If pursuing chemogenomics MDR/CGI modeling later, scout `Dutta et al. 2026` (true pooled Bar-seq) or `Coulombe-Huntington et al. 2026` (human CRISPR CGI) from scratch under multi-factor models (SVD/`rCCA`/bilinear), not 1D `P-02`.
