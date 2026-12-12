# TOMB — `weft-microbe` (`WEFT-Microbe`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-microbe` (`WEFT-Microbe`) |
| **GitHub Remote** | `git@github.com:ojr-projects/weft-microbe.git` |
| **Compacted `HEAD` SHA** | `90d447e84d5cd8e9d917c46db09a943153f9b719` (`2026-12-02T15:52:19+00:00`) |
| **Upstream Lineage** | Built on frozen `../WEFT` @ `587df09` (`WEFT v1.0.0`, read-only; `0` Rust forks) |
| **Kill Date** | `2026-12-02` (audited at `34cff21` Pass 3) |
| **Kill Category** | `FAST_KILL_CP1` (`Gate 3 = HARD KILL`; `Arm 1A = FAIL`; `Arm 1B = PASS by rule, CLOSED as too niche`) |
| **Vault / Split Status** | **`VAULT_FINAL` = SEALED — NEVER OPENED** (Pillar 1 `BC`/`kp` `1,561.36 MB` never downloaded; Pillar 2A *C. vibrioides* `GSM2971251` & *V. natriegens* `GSM2971249` never extracted from `GSE95211_RAW.tar`; Pillar 2B *B. subtilis* blocks `mod 5 ∈ {3, 4}` blocked by first-line guards) |
| **Frozen Integrity Lock** | `splits/SHA256SUMS.txt` (`9/9` manifests verified) |
| **Local Source Footprint** | `6,005,790` bytes (~5.73 MB / 6.3M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/weft-microbe/TOMB.md` + `KILL_REPORT.md` (~16 KB; ~375× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Test whether frozen `WEFT v1.0.0` justifies a specialized Stage-2 bacterial engine across two anchored pillars:
1. **Pillar 1 (6mA DNA Methylation & Basecaller Auditing):**
   - **Arm 1A (Biological Flanking Modulation):** Test whether fixed-offset bases flanking *P. syringae* pv. *phaseolicola* (`Psph`) `CAGCN6CTC` Type-I restriction-modification duplexes modulate Dorado 6mA methylation (`y_diff`), replicate on PacBio SMRT `IPDRatio`, and attenuate in isogenic `ΔhsdMSR` MTase knockout.
   - **Arm 1B (`audit-caller` Pivot):** Test whether unmethylated WGA Dorado 9-mer baseline residuals exhibit transferable higher-order sequence structure (`Psph` → `DC3000`).
2. **Pillar 2 (Bacterial RNA 3'-End Structure & `RNAfold` Auditing):**
   - **Sub-gate 3A (`Rend-seq` positive control):** Recover Rho-independent terminator hairpin geometry on *E. coli* `L = 40` windows via `T_comp` (WC complement), `T_gu_ac` (G:U wobble), and `T_diag` (anti-diagonal excess) vs. `local_GC_tertile × replichore`-matched intergenic background.
   - **Sub-gate 3B (`GSE154522` `ΔTE_NusA`):** Test NusA-depletion termination efficiency shifts after spatial ACF thinning.
   - **Sub-gate 3C (`RNAfold` residual audit):** Audit `RNAfold` MFE + U-tract + GC OLS residuals on *E. coli* (`DEV`) and transfer to strictly held-out *B. subtilis* (`VAL_DEV`, `ΔR² >= 0.03`).

### Pre-Registered `CP1` Pass Bars (`order1_and_1df_only` enforced for 1A/3C per Steer 17)
- **3B (`CP0`):** ACF `d_thin` rule met & thinned `N_dev >= 500` & `MDE_80% <= 0.20`.
- **3A (`CP1`):** All 3 contrasts (`T_comp`, `T_gu_ac`, `T_diag`) `p_adj_pos <= 0.05` AND split-intergenic negative control `p_adj_pos > 0.05`.
- **3C (`CP1`):** `>= 1` `DEV` order-1 offset (`p_adj <= 0.05`) AND held-out *B. subtilis* `ΔR² >= 0.03`.
- **1A (`CP1`):** `>= 3` Dorado `y_diff` offsets (`p_adj <= 0.05`) replicating on PacBio SMRT (`p_emp <= 0.01`, `r > 0.5`) AND attenuating in `ΔhsdMSR` KO (`> 80%` or `p_adj > 0.05`).
- **1B (`CP1`):** `>= 2` replicated hits AND held-out `DC3000` `ΔR² >= 0.01` over `k12` (`NC_000913.2`) 9-mer baseline (`chosen max_order = 2`, `alpha = 0.025`).

---

## 3. Datasets, Accessions & Split/Vault Protocol

| Pillar | Source / Accession | Organism / Strain & Reference | Split Role |
|---|---|---|---|
| **Pillar 1 (`6mA`)** | `Zenodo 15165726` (`10.5281/zenodo.15165726`, `21.92 GB` total) | `Psph` 1448A (`NC_005773.3` / `GCF_000012205.1`, WT + WGA + `ΔhsdMSR` Dorado + SMRT); `k12` (`NC_000913.3` / `GCF_000005845.2`, 9-mer baseline train); *(Note: `ecoli 980-2` dropped due to private contig)* | **`DEV`** (`11` files, `1,800.24 MB`) |
| **Pillar 1 (`6mA`)** | `Zenodo 15165726` | `DC3000` (`NC_004578.1` / `GCF_000007805.1`, WT + WGA Dorado + WT SMRT) | **`VAL_DEV`** (`4` files, `610.73 MB`) |
| **Pillar 1 (`6mA`)** | `Zenodo 15165726` | `BC` & `kp` (`BCWT/WGA/SMRT`, `kp_wgs/wga/SMRT`) | **`VAULT_FINAL` (SEALED)** (`8` files, `1,561.36 MB`) |
| **Pillar 2A (`Rend-seq`)** | `GEO GSE95211` (`GSE95211_RAW.tar`, `247 MB`) | *E. coli* K-12 MG1655 (`GSM2500131`, `NC_000913.3`, `N=1,348`) → *B. subtilis* 168 (`GSM2500127`, `NC_000964.3`, `mod 5 ∈ {0,1,2}` only, `N=874`) | `DEV` (*E. coli*) / `VAL_DEV` (*B. subtilis* non-vault) / `VAULT_FINAL` (*C. vibrioides* `GSM2971251`, *V. natriegens* `GSM2971249`, **never extracted**) |
| **Pillar 2B (`Term-seq`)** | `GEO GSE154522` + `GSE67058` | *B. subtilis* 168 (`NC_000964.3`, `100-kb` blocks + `5-kb` buffers: `mod 5 ∈ {0,1}` `DEV`, `{2}` `VAL_DEV`, `{3,4}` `VAULT_FINAL`) | Aborted at `CP0` (`N_dev = 201`) |

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Module Map (`pilot/`)
- `bact_prep.py` (15 KB): First-line vault guards (`assert_not_vault_name`, `bsub_block_split`, `bsub_interval_touches_vault`), `bact_k50_mask` (50-mer self-uniqueness across all replicons & strands + RefSeq GFF rRNA/tRNA/tmRNA/mobile_element/repeat_region + transposase exclusion), deterministic replichore assignment (`dnaA`/`parA` oriC), duplex palindrome collapse, spatial thinning.
- `cp0_{fetch_data,verify_datasets,verify_prep,splits_and_power,null_panel,baselines}.py`
- `cp1_gate1.py` (35 KB), `cp1_gate3.py` (27 KB), `gate3a_driver.py` (8 KB).

### Critical Non-Obvious Traps
1. **Arm 1B Raw-Scale vs. Log-Additive G-Content Mirage (Steers 19–20, Pass 3 Audit):** On plus-strand A sites of unmethylated WGA DNA (`Psph` `N=54,392` → `DC3000` `N=57,854`), false-positive Dorado 6mA probabilities increase steeply and nonlinearly with nearby G content outside the `[-4..+4]` 9-mer window (mean `0.014` at 3 G → `0.46` at 15 G in `±15 nt`). On the raw probability scale, `WEFT` flagged `22/22` order-1 and `222/249` order-2 terms (`ΔR² = +0.44297`, `0.07372 → 0.51668`), **but** an interaction-free 90-parameter additive model on the **log scale** already achieves `R² = 0.457` (and a 3-parameter cubic in `±15-nt` G-count hits `0.373`!), proving most apparent "pairwise epistasis" was raw-scale nonlinear G-count drift.
2. **Wrong `k12` Reference Version Bug (Steer 16):** `k12_dorado.bed` (`NC_000913`) aligned to `NC_000913.2`, not `NC_000913.3`; loading `.3` silently broke coordinate alignment until caught in Pass 2.
3. **Duplex Coordinate `+10/+11` Bug & Palindromic Site Dependence (Steer 2):** Symmetrical palindromic RM sites and overlapping windows must be collapsed to one independent duplex orientation and spatially thinned.
4. **Fixed-Offset Jitter Kill in Structured RNA (Steer 23):** *E. coli* Rho-independent terminators carry minor stem-length and distance jitter from the 3'-OH end, smearing fixed-offset `(i, j)` pair averages (`T_comp p_adj = 0.0859`), whereas a 1-line `3-mer/dinuc + GC` baseline hits `AUC = 0.7173`.
5. **Spatial ACF Collapse in Transcriptomics (`Sub-gate 3B`):** Operon-level correlation kept `|ACF| = 0.154–0.232` across `40–5,000 bp`; 5-kb thinning collapsed `N_dev` to `201` (`< 500` floor).

---

## 5. Verified Quantitative Results & Audit Ledger

| Pillar / Arm | Pre-Registered Bar | Observed Result | Verdict |
|---|---|---|---|
| **3B (`GSE154522` `ΔTE_NusA`)** | ACF `d_thin` & `N_dev >= 500` | `|ACF|=0.154–0.232` (`40–5,000 bp`); 5-kb thinning → `N_dev=201` (`N_val=88`) | **`ABORTED AT CP0`** |
| **3A (`GSE95211` `Rend-seq`, `N=1,348`)** | All 3 (`T_comp, T_gu_ac, T_diag`) `p_adj <= 0.05` | `T_comp` `Δ=+0.00605` (`p_adj=0.0859`), `T_gu_ac` `p_adj=0.1539`, `T_diag` `p_adj=0.6613`; neg ctrl `OK` (`>=0.680`); `3-mer+GC AUC=0.7173` (`p=2.63e-85`) | **`FAIL`** |
| **3C (`RNAfold` residual, *E. coli* → *B. subtilis*)** | `>=1` `DEV` hit & held-out `ΔR² >= 0.03` | MFE+U-tract `R²`: `0.4515` (*E. coli*) → `0.6226` (*B. subtilis*); `3` *E. coli* hits (`-2,+1,-8`, `r=0.794/0.733`), held-out **`ΔR² = -0.01508`** (`recentered -0.00415`) | **`FAIL`** |
| **1A (`Psph` `CAGCN6CTC`, `N=1,211`)** | `>=3` Dorado `y_diff` replicating on SMRT (`r>0.5`) & KO-attenuating | `7` Dorado hits → only **`2`** qualify (`+8, +7` inside internal `N6` spacer; **0 outer-flank**); `+12` (`p=1.24e-7`) persisted in `ΔhsdMSR` KO (`p=8.98e-6`, `r=-0.07` vs SMRT); `+5,+6,-2,+20` failed SMRT (`p_emp=0.28–1.00`) | **`FAIL`** |
| **1B (`audit-caller`, `Psph` `54,392` → `DC3000` `57,854`)** | `>=2` hits & `ΔR² >= 0.01` over `k12` 9-mer | `22/22` O1 & `222/249` O2 replicated; raw `ΔR²=+0.44297` (`0.0737→0.5167`); **Pass 3 audit:** log-additive model reaches **`R²=0.457`**; 3-param cubic G-count reaches **`0.373`**; 50-rep null `5/50=0.10` (inconclusive) | **`PASS` (rule), CLOSED (too niche)** |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Causes:** Fixed-offset `(i, j)` pair scanning fails under small stem-length/distance jitter (RNA terminators), bacterial operons induce long-range ACF collapse, and basecaller WGA residuals reflect nonlinear bulk G-content scale drift rather than pairwise epistasis (directly motivating `weft-audit`'s `Floor 1A` 12-df cubic composition projection!).
- **Reusable Assets:** `pilot/bact_prep.py` (bacterial `bact_k50_mask`, RefSeq repeat/transposase filter, replichore mapper, circular `100-kb` block + `5-kb` buffer split guard) and the `Arm 1A` multi-orthogonal-control verification pattern (`Dorado` + `PacBio SMRT` + isogenic `ΔhsdMSR` KO).

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** (1) investigating basecaller homopolymer/G-content drift directly on a **logit/log-odds link scale** across multiple pore chemistries & native vs. WGA DNA, **or** (2) replacing fixed-offset RNA scans with **structure-aligned/stem-coordinate-invariant** RNA folding diagnostics (which later migrated to `weft-audit` Habitat #6 and were parked with `weft-audit`).

### First Steps to Reconstruct
1. Reuse `pilot/bact_prep.py` preserving `VAULT_FINAL` guards (`BC`/`kp` and *C. vibrioides*/*V. natriegens*/*B. subtilis* `mod 5 ∈ {3,4}` remain 100% sealed).
2. Always include a **log/logit-additive + cubic G-count** baseline (Steer 19/20) before testing any higher-order basecaller residual.
