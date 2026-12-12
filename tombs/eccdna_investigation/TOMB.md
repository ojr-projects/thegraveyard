# TOMB — `eccdna_investigation` (`juncmech`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `eccdna_investigation` (`juncmech`) |
| **GitHub Remote** | `git@github.com:ojr-projects/eccdna_investigation.git` |
| **Compacted `HEAD` SHA** | `173eb88756fb4e0fb9addcefa35ae61afa25b716` (`2026-12-11T10:48:26+00:00`) |
| **Cleared Release Tags** | `v0.5.4` (`17265f5`, `c966359`, `AUDIT 3` cleared Families 1–2) + `v0.6.1` (`340c413`, `AUDIT 4` Option B Family 4) |
| **Kill / Park Date** | `2026-12-11` |
| **Kill Category** | `CONFIRMATORY_PARKED` (cleared `AUDIT 3` & `AUDIT 4`, then parked after post-M6.5 `DEV` 4-part shard test + external reflection killed the standalone manuscript premise) |
| **Vault / Split Status** | `VAL_DEV` (**spent** `AUDIT 2`); `Gate 1` (`30` samples) & `PCAWG` (`516` donors) `VAULT_FINAL` (**spent** `AUDIT 3`); **`HMF AmpliconRepository` `VAULT_FINAL` (`439` patients) = SPENT** (`AUDIT 4` Steer 34; **no sealed HMF holdout remains**; Steer 31 ID crosswalk required pre-DAR) |
| **Uncommitted Local Notes** | `manuscript/juncmech_review_reflections.md` (untracked `2026-12-11` review notes — **distilled in §6 below**) |
| **Local Source Footprint** | `270,375,337` bytes (~257.9 MB / 262M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/eccdna_investigation/TOMB.md` + `KILL_REPORT.md` (~38 KB; ~7,100× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Deconvolve somatic DNA repair pathways (`c-NHEJ`, `TMEJ/Polθ`, `SSA/NAHR`, `MMBIR`, `Artifact`) at single-junction resolution using real-genome-calibrated shift-invariant exact microhomology (`m_exact`), dinucleotide-calibrated 1-bp-interrupted microhomology (`gapped_mh.py`), and `±100 bp` local templated insertions (`TINS`, `tins.py`), and test whether focal amplicons (`ecDNA` vs. `BFB`/linear) exhibit distinct repair/MMBIR signatures (`Gate 2B`, `Option B`).

### Formal Statistical Model (`src/juncmech/mixture.py`)
1. **5-Component Per-Junction Mixture (`K = 5`):**
   - `0: cNHEJ`, `1: TMEJ` (actually alt-EJ/MH-compatible; see Erratum E1), `2: SSA`, `3: MMBIR`, `4: Artifact`.
   - `junction_log_emissions(ev)` sums log-likelihoods across:
     - **Context (`M50 == 1.0`, `in_rmsk_lc`, `flank_3mer_div < 0.35`, `is_repeat_unit_del`, `in_rmsk_homologous_pair`):** routes low-mappability/repeats into `Artifact` (`p_lc = 0.75` vs `0.02–0.04`) and Alu/LINE pairs into `SSA` (`0.45`).
     - **Non-insertion branch (`ins_len == 0`):** exact normalized PMF `_LOG_PM_NO_INS[:, min(m_exact, 80)]` (`TMEJ` peaked at `2..5 bp` `[0.26, 0.23, 0.15]`, `cNHEJ` `0.73 * 0.27^m`) + `is_long_hom` (`m_exact + ext_1mm_best >= 10` & `ext_1mm_best >= 3` → `SSA = 0.25`) + Hurdle-Exponential at $\tau = 1.4$ on `interrupted_llr_gain_dinuc` (`Exp(0.90)` for `TMEJ` vs `Exp(ln 10)` for `cNHEJ`).
     - **Insertion branch (`ins_len >= 1`):** normalized PMF `_LOG_PL_HAS_INS[:, min(L, 100)]` (`cNHEJ` `1–2 bp` N-addition; `TMEJ` `3..15 bp`; `MMBIR` `>= 8 bp`) + tandem slippage (`p_tandem = 0.60` `Artifact` vs `0.05–0.22`) + calibrated `±100 bp` `TINS` surprise $S_{\text{tins}} = -\log_{10} p_{\text{tins,dinuc}}$ (`Exp(0.45)` for `TMEJ` vs `Exp(ln 10)` null) + `snapback` bonus (`0.65` `TMEJ` vs `0.45`).
   - **Per-sample EM (`fit_sample_mixture`):** `pi_new = (eff_counts + alpha) / (n + K*alpha)` (`alpha = 0.5`), normalized over biological components `0..3` (`pi_bio`), with plug-in Beta intervals (`tmej_bio_ci95`).
2. **Errata (`docs/MODEL_CARD.md` `E1–E4`, Steer 27):**
   - `E1`: Component 1 (`TMEJ`) measures alt-EJ/MH-compatible joining (stays at `0.59–0.73` in `POLQ_KO`).
   - `E2`: `_LOG_PM_NO_INS` and `_LOG_PL_HAS_INS` are hand-specified, not EM-learned.
   - `E3`: `pi_new` uses posterior-mean smoothing rather than MAP mode; intervals are plug-in Beta approximations; `Δ_TMEJ = π_subclonal - π_clonal` is uncalibrated on short-read MAFs.
   - `E4`: `neg_log10_p_interrupted = max(exact, Fisher χ²₄)` is an empirical surprise score (`2.75%` strict decoy rate vs `3.16%` nominal), not a super-uniform p-value (`mixture.py` uses `interrupted_llr_gain_dinuc`).

### Pre-Registered Gate Families (`DEV` → `VAL_DEV` → `VAULT_FINAL`)
- **Family 1 (`svCapture`, `Gate 1`):** `G1-P1` `pi_bio_TMEJ` vs `>=2 bp exact-MH` AUROC (`Holm m=2`) separating `POLQ`-active vs `POLQ`-blocked; `G1-P2` `tins_ge15_frac` active > blocked + `POLQ_KO <= 0.01`.
- **Family 2 (`PCAWG` MAF, `Gate 2A`):** `G2A-P1` `tmej_activity_score = pi_bio_TMEJ * log1p(eff_TMEJ)` non-inferior to `id6_count` (margin `-0.01`) for `BRCA_biallelic`; `G2A-P2` `pi_bio_TMEJ` > `exact_mh2_frac_all`.
- **Family 3 (`HMF AmpliconRepository`, `Gate 2B`):** `G2B-P1` topology-controlled `MMBIR-like` contrast `ecDNA` vs `BFB` (*FAILED on `VAL_DEV`, retired*).
- **Family 4 (`Option B`, `HMF`, `v0.6.1`):** Non-tandem, non-local (`tins_local < 1.5`) insertions `>= 12 bp` matching `M50==1.0 & non-RM` host `*_graph.txt` (`S_dinuc >= 2.0`) at `> 100 bp` (`OB-P1`) and `> 10 kb` or inter-chrom (`OB-P2`) vs equal-length shifted decoys (`5–40 Mb` away).

---

## 3. Datasets, Accessions & Split/Vault Protocol

| Dataset | Source / Accession | Size / Scope | Splits (`DEV` / `VAL_DEV` / `VAULT_FINAL`) |
|---|---|---|---|
| **Human Reference & Masks** | `hg19.fa.gz`, `hg38.fa.gz`, Bismap `k50.umap` (`M50==1.0`: `2.30 Gb` hg19 / `2.43 Gb` hg38), UCSC RepeatMasker | Cached in `/home/oliver/data/weft_shared/` + `data/umap/` (`56 MB`) | Universal chromosome-wide masks |
| **`svCapture` Cell Lines (`Gate 1`)** | Wilson et al. (*Nat Commun* 2024), Zenodo `10.5281/zenodo.13921265` (`all_data.svCapture.assemble.mdi.package.zip`) | `153` `hg38` samples, `54,777` assembly-exact SVs (`POLQ_KO`, `ART558`, `NVB`, `LIG4`, `NU7441`, `RAD52`) | Within-batch `LOW_APH` `n>=20`: `36 vs 14` / `10 vs 7` / `15 vs 4` (`2 POLQ_KO, 2 ART558`) |
| **PCAWG Consensus Indels & RNA (`Gate 0`/`2A`)** | ICGC ARGO `final_consensus_passonly.snv_mnv_indel.icgc.public.maf.gz` (`883 MB`) + `ID83` + `TableS3` + `tophat_star_fpkm_uq` (`246` `DEV` RNA donors) | `350,379` `DEV` dels → `70,701` (`>=5 bp`) → `31,240` (`M50==1`, non-RM, non-repunit) | Donors (`splits/pcawg_donor_splits.tsv`): `1,551` (`1,060` in G2A) / `516` (`350`: `12 BRCA` vs `338`) / `516` (`351`: `8 BRCA` vs `343`) |
| **Hartwig `AmpliconRepository` (`Gate 2B` / `Option B`)** | `ampliconrepository.org/api/v1/` Hartwig `6af0c30870857c346362ae23` (`91 MB` `hmf_graphs_only.tar.gz`) | `2,192` HMF patients (`hg19`; PCAWG `AmpliconRepository` had 100% imprecise `None` homologies) | Patients (`splits/hmf_amplicon_splits.tsv`): `1,314` (`1,096` OB jxn / `416` pts) / `439` (`1,624` amps, `6,999` jxn in G2B; skipped in OB) / `439` (`310` OB jxn / `149` pts) |

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Package Map (`src/juncmech/` & `scripts/`)
- `coords.py`: `exact_deletion_mh` (shift-invariant LCP/LCS `m_shift = min(p+q, max(max_scan, del_len))`, `is_repeat_unit = m_shift >= del_len`), `amplicon_to_canonical_cuts`, `amplicon_ins_to_canonical`, `flank_kmer_diversity`.
- `gapped_mh.py`: `extract_breakend_arms` (universal `(retained_L, deleted_L, deleted_R, retained_R)` for `DEL, DUP, h2hINV, t2tINV, TRA`), 1-bp-interrupted MH & 1-bp bulge extension, dinucleotide null calibration.
- `tins.py`, `tins_1mm.py`: `scan_exact_tins` (`±100 bp` window excluding immediate tandem offsets `break_pos0 - L` and `break_pos0`, excluding palindromes from `snapback`), `BreakendTINSFeatures` (matches across `retained_L` & `retained_R` + flanking primer MH + `neg_log10_p_tins_dinuc`).
- `mixture.py`: 5-component EM (`junction_log_emissions`, `fit_sample_mixture`).
- `tracks.py`, `splits.py`, `stats.py`: Umap/RepeatMasker interval lookup, first-line vault split guards, clustered bootstraps & DeLong/paired AUROC.
- `scripts/optionb_shard_test_dev.py`: 4-part shard test + **32 MB exact 28-bit `k = 14` C-bitset** genome scanner (`~38s` for all `24` `hg19` chroms on 8 cores).

### Critical Non-Obvious Coordinate & Calibration Traps
1. **`AmpliconRepository` Orientation Strand Rule (`coords.py:154-193`):**
   - `SV_summary` reports `pos1, flank1, pos2, flank2, hom_len`: side `'L'` if `flank < pos` (`cut = pos + 1 - mh` for breakend 1, `pos + 1` for breakend 2) else `'R'` (`cut = pos + mh` / `pos`).
   - `homology_sequence` orientation depends on intra- vs inter-chromosomal AND `orientation`: revcomp ONLY for intrachromosomal `+-` and interchromosomal `-+`; keep as-is for intrachromosomal `-+` and interchromosomal `+-`; `++`/`--` foldbacks are ~50/50 strand-ambiguous! Verified 100% on `2,028` non-palindromic HMF `DEV` `MH>=4` junctions.
2. **Shifted-Window vs. Uniform Null Calibration:** Unmasked matching on Hartwig `VAULT_FINAL` inflated decoy false positives **`12.8×`** (`1.29% → 16.45%`). Always enforce `M50 == 1.0` + non-RepeatMasker + dinucleotide transitions.
3. **`M50 == 1.0` Does NOT Guarantee 14–20 bp Uniqueness:** `29/103` `Option B` `DEV` hits (`19/103` with *longer* exact matches outside host amplicon, including `4` unrelated patients sharing a `16 bp` sequence with `16` genome copies) passed 50-mer `M50 == 1.0`! Must check exact match-length genome copy count (e.g., 28-bit `k=14` C-bitset).
4. **PCAWG Short-Read MAF Biases:** Consensus MAFs under-call `±100 bp` `TINS` (`0.38` events/tumor vs assembly callers) and exhibit length/VAF bias at low CCF (`18.0 bp` subclonal vs `11.0 bp` clonal), forcing `Δ_TMEJ < 0` in `70.4%–72.5%` of donors.

---

## 5. Verified Quantitative Results & Audit Ledger

### Confirmatory Gates (`AUDIT 1–4`, `docs/MODEL_CARD.md`)
- **Family 1 (`svCapture`):** `pi_bio_TMEJ` vs `>=2 bp MH` AUROC: `0.9325 vs 0.5665` (`DEV`), `0.9429 vs 0.5857` (`VAL_DEV`, `p=0.040`), `0.9167 vs 0.4667` (`VAULT_FINAL`, `n=15 vs 4`, `Holm p=0.028`). `TINS` (`neg_log10_p >= 1.5`) alone reached `0.8472 / 0.8000 / 0.8500`; `POLQ_KO` `TINS = 0.000 / 0.000 / 0.0016` vs `ART558 = 0.0604 (DEV) / 0.0553 (VAULT_FINAL)`, while `pi_bio_TMEJ` stayed `0.593–0.73` in `POLQ_KO`.
- **Family 2 (`PCAWG` MAF `BRCA_biallelic`):** `tmej_activity` AUROC `0.9843` tied `id6_count` (`0.9825`, `Δ = +0.0018 [-0.0036, +0.0073]`) and raw `n_jxn_all` (`0.9789`). Adding `pi_bio_TMEJ` to `log1p(n_jxn)+log1p(id6)` gave `χ²=0.015, p=0.901` (`histology+id6 p=0.478`). Histology-adjusted `POLQ` RNA correlation failed (`p = 0.626`; `POLQ_prolif_resid p = 0.439`).
- **Family 3 (`HMF` `Gate 2B` `ecDNA vs BFB`):** `VAL_DEV` (`1,624` amps, `6,999` jxns): `G2B-P1` `MMBIR-like` `-0.0126 [-0.071, +0.048]` (`q = 0.607`, paired `p = 0.695`) — **FAILED & RETIRED** (`ecDNA` lower `alt-EJ` `0.632 vs 0.768` due to `~63%` `BFB` foldbacks).
- **Family 4 (`Option B` `HMF`, `v0.6.1`):** `DEV` `OB-P1`: `9.40%` (`103/1,096`) vs `1.73%` (`19/1,096`, `5.42×`); `VAULT_FINAL` `OB-P1`: `6.45%` (`20/310`) vs `1.29%` (`4/310`, `5.00×`, `Holm p<=0.001`); `OB-P2`: `4.52%` (`14/310`) vs `1.29%` (`3.50×`, `Holm p=0.0025`).

### Decisive Post-M6.5 `DEV` 4-Part Shard Test (`results/optionb_mmbir/OPTIONB_SHARD_TEST_DEV.md`)
| Diagnostic | Observed Result | Null / Comparator | Verdict |
|---|---|---|---|
| **1. Breakpoint Proximity (`103` hits)** | `45/103` (`43.7%`) tiny `<=1 kb` seg / `<=50 bp` edge/disc; `25/103` (`24.3%`) `50–1,000 bp`; median `dist_disc = 285 bp`, median `SequenceEdge = 6,901 bp`; `11/103` had a 2nd shard in remainder | Uniform `0.3%`/`2.5%`, `dist_disc = 62,557 bp` (`p=2.20e-37`); `CN`-wt `0.5%`/`4.0%`, `56,796 bp` (`p=5.93e-36`) | **68.0% are broken genomic shards** (e.g. `HMF001301` `25 bp` edge flanked by `discordant` SVs) |
| **2. Within-Tumor CN-Matched Other Amplicon** | `Other CN >= 1.0x Host` (`341` jxns, `189` pts, med CN `5.72 vs 7.17`): Host `9.09%` vs Other `2.35%` (`3.88×`, `p=0.00050`) | Other `2.35%` vs Decoy `1.17%` (`p=0.153` NS); rate/(CN·Mb): `0.0094` vs `0.0008` | **Cis shattering, not bulk nuclear DNA CN** |
| **3. Within-Amplicon CN Gradient** | Median `hit_seg_cn / amp_mean_cn = 1.069×`, percentile `0.638` | Uniform `0.632` (`p=0.944`); CN-wt `0.778` (`p=0.0010`) | Tracks uniform segment density, not CN peaks |
| **4. Genome-Wide `hg19` 24-Chr Scan** | `835` inserts `>=18 bp` → `244` unique strict (`167` `>=20 bp`): `29.10%` host (`237.3×`), **`29.91%` same chrom outside amp (`5.22×`: `33 <=1 Mb`, `40 >1 Mb`)**, `0.41%` other amp (`2.2×`) | `29/103` multi-copy; `19/103` longer hit outside amp; **only `12/103` (`1.09%` of `1,096`)** unique + `>5 kb` unbroken interior | **Too small (`~2–4` expected in holdout) for standalone paper** |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

### Why Parked (Distilling `KILL_REPORT.md` + Untracked `manuscript/juncmech_review_reflections.md`)
- **Aligned with field confounders too late:** Short non-local amplicon matches are predominantly **"genomic shards" / templated-insertion chains** (`SvABA` Wala 2018, `LINX` Shale 2022, Setton 2023), not intact copy-and-paste `MMBIR`.
- **Missing prior art discovered at M6:** `MMBSearch` (Osia 2021, `±100 bp` search), Hwang 2022 / Carvajal-Garcia 2020 (templated insertions in BRCA/HRD), Rose 2025 (*Cancer Discovery*), and **Sfeir lab (*Nature* 2026, `10.1038/s41586-026-11048-8`)** showing Polθ repairs breaks at **TA repeats** to maintain ecDNA — whereas `juncmech` routed RepeatMasker loci straight into `Artifact`.
- **Review-note verdict:** *"The paper does not overclaim. It is hedged to a fault... After fixes, what remains is a competent small methods note and one untested lottery ticket."* (`ART558` vs `POLQ_KO` `TINS` retention `0.059–0.060` vs `0.000` on `n=4` samples is a minor lead only; needs Wilson 2024 dosing verification).

### Reusable Assets
1. **`src/juncmech/{coords,gapped_mh,tins}.py` + `tests/`:** Battle-tested, shift-invariant canonical breakend & dinucleotide null library (`hg19`/`hg38` verified).
2. **`scripts/optionb_shard_test_dev.py`:** 32 MB 28-bit `k=14` C-bitset genome scanner (`38s` across `3.1 Gb`).
3. **`docs/HARTWIG_DAR_PROPOSAL.md` + Steer 31:** Ready template if pursuing Hartwig `GRIDSS2`/`PURPLE` longitudinal pre-/post-PARPi WGS (note: must implement Steer 31 `DAR ID ↔ sample_name` crosswalk to exclude spent `439` `HMF VAULT_FINAL` patients).

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
1. **Long-read (`ONT`/`PacBio`) phased `ecDNA` WGS** capable of spanning donor haplotype + insertion (`>500 bp–kb`) to distinguish true unbroken copy-and-paste templating (such as the `12/103` candidates `HMF000014 amplicon2` `50/50 bp`, `73.1 kb` from SV, and `HMF003607 amplicon1` `47/55 bp`, `22.1 kb` from SV) from short-read shards, **OR** testing repeat-stratified TA-repeat Polθ dependency (Sfeir 2026) instead of discarding RepeatMasker loci.
2. **Assembly-exact longitudinal WGS (`GRIDSS2`/`PURPLE`)** pre-/post-PARPi for true `Δ_TMEJ` BRCA-reversion dynamics (never legacy consensus MAFs).

### First Steps to Reconstruct
1. Reuse `src/juncmech/{coords,gapped_mh,tins}.py` (replacing hand-coded `mixture.py` emissions with learned EM/logistic models over raw features).
2. Stratify RepeatMasker (`TA` simple repeats as a first-class stratum) instead of collapsing to `Artifact`.
3. Enforce exact `k`-mer genome uniqueness (via the 28-bit `k=14` bitset) alongside `M50 == 1.0`, and enforce Steer 31 crosswalk before touching any Hartwig DAR cohort.
