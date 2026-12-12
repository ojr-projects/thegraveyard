# TOMB — `chromatin-repair`

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `chromatin-repair` |
| **GitHub Remote** | `git@github.com:ojr-projects/chromatin-repair.git` |
| **Compacted `HEAD` SHA** | `a40f8b9c04d242f5c051c1b4f5b4ca5dc688446d` (`2026-12-06T10:29:08+00:00`) |
| **Upstream Lineage** | Bridges frozen `weft-phase` (`eb6ae29`, `AUDIT 3` accepted) + `eccdna_investigation` (`juncmech v0.5.4`/`v0.6.1`, `AUDIT 3` cleared) + `WEFT` (`03_weft_repair`, `e5e9b5e`, `AUDIT 3` cleared) |
| **Kill Date** | `2026-12-06` |
| **Kill Category** | `FAST_KILL_GATE0` (`DEV` only, local WSL2 `< 10 min`, `$0.00` AWS spend) |
| **Vault / Split Status** | **`VAL_DEV` = 100% SEALED (`val_dev_chroms_seen == 0`)** \| **`VAULT_FINAL` = 100% SEALED (`vault_final_chroms_seen == 0`)** (including `HMF VAULT_FINAL` for the chromatin-geometry axis) |
| **Frozen Integrity Lock** | `splits/SPLIT_PROTOCOL.md` SHA256 ledger (`weft-phase/splits/human_chrom_splits.tsv`, `eccdna_investigation/splits/*`, `WEFT/benchmarks/splits/pcawg_donor_split_v1.tsv`, `src/split_guard.py` `ac948873...`) |
| **Local Source Footprint** | `5,684,276` bytes (~5.42 MB / 6.0M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/chromatin-repair/TOMB.md` + `KILL_REPORT.md` (~17 KB; ~330× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Does 3D nucleosome wrapping — **rotational minor-groove orientation (`OUT` `~0°` vs. `IN` `~±180°`, 10.3-bp period)** and **translational occupancy (`core_inner` `|d| <= 50 bp`, `SHL±3.5` `34 <= |d| <= 39 bp`, `linker` `80 <= |d| <= 120 bp`)** — steer DNA repair pathway choice (`TMEJ/Polθ` vs. `c-NHEJ`, `ecDNA` vs. `BFB`/linear closure) or translesion synthesis (`REV1` `SBS13 C>G` vs. `SBS13 C>A` vs. replicative `SBS2 C>T`)?

### Formal Estimators
1. **Map-Free `A1` Masked Rank-12 Rotational Spectrometer (`WEFT-Phase-MC`):**
   - Fits a universal 100%-human-map-free Kirchhoff rank-12 dinucleotide template `w12` on `mm9` `DEV` mouse ESC chemical dyads (`GSE82127`) vs. matched controls, using DPSS-tapered masked GLS (`mask_radius M ∈ {6, 10, 12, 15}` bp) excluding the central lesion/microhomology/TINS window (`[-M..+M]`).
   - Evaluates per-donor paired event minus local `(3-mer + mask)`-matched control (`offsets [-500..-200] ∪ [+200..+500]`) complex coefficients `Z_12` at $f_0 = 1/10.3\text{ bp}^{-1}$.
2. **Physical Dyad Overlay `A2` (`GSE296340` `-1 bp` HeLa interphase chemical dyads):**
   - **Rotational (`[-73..+73]`):** Computes observed/expected ratio $r_{\text{obs}}(d) = O(d) / E_k(d)$ conditioned on exact **`4-mer` (`256 × 147`)** or **`7-mer` (`16,384 × 147`)** centered dyad counts (`precompute_dyad_7mer_dev`), then projects `detrend_quad(r_obs - 1.0)` onto multitaper DPSS basis `ALL_FREQS` (`s1_coeffs`) to obtain narrowband ratio `R_nb`, phase `phi_rate_deg`, and amplitude `approx_rel_rate_amp_f0`.
   - **Translational (`[-150..+150]`):** Computes exact nearest-dyad signed offset `d_near` (`nearest_dyad_signed_offset`) vs. `stride=10` `4-mer` background `M4_trans (256 × 301)` across `ZONE_CORE_INNER (|d|<=50)`, `ZONE_CORE_FULL (|d|<=73)`, `ZONE_SHL35 (34<=|d|<=39)`, and `ZONE_LINKER (80<=|d|<=120)`. Summarized by `log2_core_vs_linker = log2(mean(r[CORE_INNER]) / mean(r[LINKER]))`.
   - **Within-Cohort Variance-Stabilized Donor-Cluster Swap Contrast (`compare_a2_donor_swap` & `_compare_trans_donor_swap`):**
     - On shared donors `D` (`paired_only=True`), randomly swaps arm labels per donor (`1,000` perms) using pooled shape `e_pool = 0.5*(ex_shape + ey_shape)`.
     - **Critical variance-stabilization factor** for unbalanced `nx_tot != ny_tot`:
       - Spectral power: `v_sc = (1/nx_tot + 1/ny_tot) / (1/pnx + 1/pny)`
       - Translational log2 ratio / SHL difference: `sd_sc = sqrt((1/nx_tot + 1/ny_tot) / (1/pnx + 1/pny))`
     - Kish effective donors: `kish_eff = (sum w_h)^2 / sum(w_h^2)` where `w_h = nx*ny/(nx+ny)`.

### Pre-Registered `Gate 0` Advancement Bar (`docs/SCIENTIFIC_BLUEPRINT.md` §4)
Promote to `v0.2+` ONLY if at least one within-cohort contrast (`TMEJ vs c-NHEJ`, `ecDNA vs BFB/linear`, or `SBS13 C>G vs SBS2 C>T`) achieves **$p_{\text{swap}} \le 0.01$ AND $R_{\text{nb}} \ge 3$**, visually verified on Stipulation-S1 plots.

---

## 3. Datasets, Accessions & Split/Vault Protocol

### Cross-Repo Dual-Axis Vault Intersection (`src/split_guard.py`)
Events are admissible ONLY when **BOTH** breakends/positions lie on `DEV` chromosomes **AND** donor/aliquot belongs to `DEV`:
- **Chromosome Axis (`weft-phase`):**
  - `DEV` (**OPEN**): `chr1, chr3, chr5, chr7, chr9, chr11, chr13, chr15, chr17, chr19, chr22` (`11` autosomes).
  - `VAL_DEV` (**SEALED**): `chr4, chr6, chr12, chr14, chr18, chr21` (`6`).
  - `VAULT_FINAL` (**SEALED**): `chr2, chr8, chr10, chr16, chr20` (`5`).
- **Donor/Sample Axis:**
  - **Arm A PCAWG (`eccdna_investigation`):** `1,551` `DEV` donors (`1,619` aliquots); `516` `VAL_DEV`; `516` `VAULT_FINAL`.
  - **Arm A HMF (`AmpliconRepository`):** `1,314` `DEV` patients; `439` `VAL_DEV`; `439` `VAULT_FINAL` (`100%` sealed in `chromatin-repair`).
  - **Arm B PCAWG (`WEFT` `03_weft_repair`):** `988` `DEV` (`discovery`); `963` `VAL_DEV` (`validation`); `nonPCAWG` `VAULT_FINAL` untouched.

### Local Reference & Cohort Inputs (Zero Downloads)
- `hg38` FASTA (`/home/oliver/data/weft_shared/hg38.fa.gz`), whole-147bp `umap k50 == 1.0` (`hg38_k50.umap.bed.gz`), RepeatMasker (`hg38_rmsk.txt.gz`), TRF (`hg38_simpleRepeat.txt.gz`), `hg19ToHg38.over.chain.gz` (`refmatch = 1.0000`).
- `GSE296340` HeLa interphase `-1 bp` chemical dyads (`human_gse296340_interphase_dev_dyads_shiftm1.tsv.gz`): `1,227,165` whole-147bp-valid `DEV` dyads.
- `GSE82127` `mm9` `DEV` mouse chemical dyads & controls (`mouse_gse82127_chem_dev_matched_{dyads,ctrls}.tsv.gz`).
- Arm A (`PCAWG` `juncmech v0.5.4` indels/SVs, `HMF` `AmpliconRepository` exact junctions); Arm B (`PCAWG` APOBEC-enriched tumors `P >= 0.70`, `47,107` raw `DEV` SNVs + HeLa `OK-Seq` `RFD` `1.46x` lag/lead check).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Module Map
- `src/split_guard.py` (9 KB): `ChromatinRepairSplitGuard` verifying 6 SHA256 upstream split manifests before allowing chromosome/donor access.
- `src/chromatin_core.py` (55 KB): `DevChromatinContext`, `precompute_dyad_7mer_dev`, `precompute_trans_4mer_dev`, `nearest_dyad_signed_offset`, `fit_mouse_templates_multi_m`, `thin_events_per_donor`, `compare_a2_donor_swap`, `_compare_trans_donor_swap`, `run_oracle_fail_checks`.
- `scripts/gate0_armA_repair_chromatin.py` (`327.7s`), `scripts/gate0_armB_rev1_chromatin.py` (`209.2s`), `scripts/plot_gate0_stipulation_s1.py`, `scripts/build_splits.py`, `scripts/test_split_guard.py`.
- Upstream read-only dependencies: `/home/oliver/code/weft-phase/pilot` (`audit3_vault_core`, `dsp_core`, `sandbox_phase_mc`, `sandbox_v03_retroviral_causal`).

### Critical Non-Obvious Traps
1. **Cross-Donor Recurrent Breakpoint Mirage (`hmf__Non_ecDNA_amplicon`):** Without exact `(chrom, pos38)` cross-donor deduplication, `7` multi-donor recurrent loci (`82` events) produced isolated `O/E` spikes (`19.31` at `d=+32`, `17.56` at `d=+61`) creating a fake `p_f0 = 0.001` vs. `ecDNA`. Deduplicating collapsed `max O/E = 4.925` and `p_f0 = 0.0959`.
2. **Unbalanced Donor-Swap Scaling Bug (`_compare_trans_donor_swap`):** Permuting unbalanced arms (`nx != ny`, e.g. `8:1` `SBS13 C>G vs C>A`) requires multiplying permuted differences by `sd_sc = sqrt((1/nx + 1/ny) / (1/pnx + 1/pny))`; omitting it inflated `SBS13 C>A vs C>T` (`p = 0.005 -> 0.0130`) and `YTCA` (`p = 0.009 -> 0.0160`).
3. **Whole-147bp Masking & MH-Midpoint Centering:** Must mask ALL `147` bp around dyads/events (`win_ok`), deduplicate recurrent loci, thin `200 bp` per `(donor, chrom)`, and center indels/junctions on MH midpoint `(p_right - q_left)//2` with `M >= 12 bp` (`A1`) so central MH/TINS composition never leaks into 10.3-bp flanking periodicity.
4. **`SNOWMAN` BEDPE Jitter:** `PCAWG SV` calls carry `±1–3 bp` coordinate jitter, smearing rotational phase; use exact assembly-verified indels/junctions rather than `SV_MH2_10 vs SV_MH0` for fine rotational tests.
5. **Cross-Repo Split-Intersection Power Collapse:** Intersecting `11` `DEV` autosomes × `DEV` donors × whole-147bp masks leaves only `153` `HMF ecDNA` rotational events (`363` thinned total) and `429 vs 356` paired `PCAWG TMEJ vs c-NHEJ` rotational events; `SBS13` has high event counts (`12,339` `C>G`, `18,303` `C>T`) but severe donor concentration (`top3 share = 45.8%–65.5%`, collapsing Kish `N_eff` to `5.34–9.70`, `7.12` paired).

---

## 5. Verified Quantitative Results & Audit Ledger

### Guard & Oracle-Fail Telemetry (`results/gate0_arm{A,B}_summary.json`)
- `val_dev_chroms_seen = 0`, `vault_final_chroms_seen = 0` (runtime assertions verified across `9.2M+` Arm A and `10.7M+` Arm B skipped non-DEV records).
- **Oracle 1 (Unmasked `M=0` vs. `M=12` central motif leak):** `M=0` `amp = 0.1156`, `snr_z = 53.19` → `M=12` `amp = 0.00258`, `snr_z = 0.28` (`PASS`).
- **Oracle 2 (Flat `E` vs. `7-mer` on AT-biased `chr22`):** `flat R_nb = 3.459` (`amp = 0.1093`) → `4-mer 0.860`, `7-mer 0.755` (`amp = 0.0262`) (`PASS`).
- **Oracle 3 (Naive event shuffle vs. donor-cluster swap):** naive `FPR = 0.970` → donor swap `FPR = 0.015` (`PASS`).

### Arm A (`TMEJ` vs `c-NHEJ` & `ecDNA`, `7-mer` A2 / `M=12` A1)
| Within-Cohort Contrast | Paired Donors `D` | `N_x / N_y` (Rot) | `A2 |ΔZ|` (`R_nb`) | `A2 p_f0` (`p_FWER`) | `A2 Δlog2(C/L)` (`p_swap`) | `A1 M=12 R_nb` (`p_f0`) |
|---|---:|---:|---:|---:|---:|---:|
| `PCAWG TMEJ vs c-NHEJ` (MH-mid) | `111` | `429 / 356` | `0.2259` (`1.050`) | `0.1868` (`0.0120`) | `+0.2235` (`0.2098`) | `0.421` (`0.1059`) |
| `PCAWG TMEJ vs c-NHEJ` (`DEL 5..20`) | `88` | `241 / 247` | `0.1825` (`1.257`) | `0.4705` (`0.1429`) | `+0.3324` (`0.1449`) | — |
| `HMF ecDNA vs BFB` | `143` | `153 / 113` | `0.4554` (`0.908`) | `0.0440` (`0.0799`) | `+0.6760` (`0.0550`) | `0.387` (`0.5664`) |
| `HMF ecDNA vs Non-ecDNA` | `215` | `153 / 242` | `0.3521` (`0.512`) | `0.0959` (`0.1728`) | `+0.4912` (`0.1009`) | `0.094` (`0.8272`) |
| `HMF TMEJ vs c-NHEJ` | `154` | `41 / 217` | `0.0858` (`0.125`) | `0.9441` (`0.8791`) | `+0.0149` (`0.9750`) | `0.443` (`0.4146`) |
| `PCAWG SV MH 2–10 vs MH 0` | `533` | `1,516 / 3,981` | `0.0858` (`1.340`) | `0.1848` (`0.1938`) | `-0.0439` (`0.5724`) | `0.803` (`0.3726`) |

### Arm B (`REV1` `SBS13 C>G` vs `SBS13 C>A` vs `SBS2 C>T`)
- Thinned `DEV`: `12,339` `SBS13 C>G` (`67` donors, `N_eff = 9.70`), `1,527` `SBS13 C>A` (`14` donors, `N_eff = 5.34`), `18,303` `SBS2 C>T` (`70` donors, `N_eff = 8.36`).
- Single-arm `A2` (`7-mer`): completely flat (`SBS13 C>G` `amp=0.0095, R_nb=0.148, p_shift=0.846`; `C>A` `R_nb=0.421`; `SBS2 C>T` `R_nb=0.340`).
- Paired `SBS13 C>G vs SBS2 C>T` (`D=48`, `N_eff=7.12`, `4,282 vs 5,820`): `A2` `|ΔZ|=0.0179`, `R_nb=0.504`, `p_f0=0.8591` (`TCN`-reweighted `p_f0=0.9960`); `A1` (`M=10`) `R_nb=1.754`, `p_f0=0.6613`. Translational `Δlog2(C/L) = +0.1052` (`p_swap=0.0639`; exploratory `YTCA +0.2933, p=0.0160`; `RFD_lagging +0.2575, p=0.0250`).
- Paired `SBS13 C>G vs SBS13 C>A` (`D=14`, `N_eff=5.28`): `A2` `|ΔZ|=0.1103`, `R_nb=0.538`, `p_f0=0.4685`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Biological Null:** After controlling for `7-mer` local sequence context, central MH/epistasis windows (`M=10/12`), cross-donor recurrent breakpoints, and donor clustering, neither `TMEJ vs c-NHEJ`, `ecDNA vs BFB/linear`, nor `REV1 SBS13 C>G vs SBS2 C>T` exhibits replicable 10.3-bp rotational or decisive translational chromatin divergence on `DEV`.
- **Reusable Primitives:** `ChromatinRepairSplitGuard` (clean dual-axis split intersection), `precompute_trans_4mer_dev` (stride-10 masked nearest-dyad translational background), and variance-stabilized `_compare_trans_donor_swap` (`sd_sc` fix).
- **Anti-Patterns:** Never accept single-arm vs-genome phasing as evidence of pathway specificity when within-cohort paired contrast is null; never omit cross-donor exact-locus deduplication on structural variant/amplicon datasets.

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** (1) much larger paired `TMEJ/c-NHEJ` or `ecDNA` breakend cohorts (`≥ 5–10×` higher `N_eff`, e.g., whole-genome CRISPR/Cas9 DSB repair time-courses or massive `HMF + PCAWG + Hartwig` expansion) overcome the `~360–430` `DEV` event power ceiling, **or** (2) translational `core vs linker` (`YTCA` / `RFD_lagging` `p ≈ 0.016–0.025`) is tested in an explicit isogenic `REV1-/-` vs `WT` cell-line APOBEC mutagenesis dataset (eliminating `N_eff = 7` donor concentration).

### First Steps to Reconstruct
1. Re-instantiate `ChromatinRepairSplitGuard` preserving `VAL_DEV` & `VAULT_FINAL` seals (both remain 100% untouched!).
2. Plug new paired DSB/APOBEC datasets into `src/chromatin_core.py` (`collect_a2_arm_data` + `compare_a2_donor_swap`).
3. Verify Oracle 1–3 pass before evaluating any new within-cohort contrast.
