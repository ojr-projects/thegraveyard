# Kill Report (`cld858_cfdna_nuclease_coupling`)

- **Track:** `cld858_cfdna_nuclease_coupling` — Reference-Conditioned Intra-Molecular `5'↔3'` cfDNA Co-Cleavage & Trace Nuclease-KO Deconvolution
- **Lead Brief:** [`docs/triage/avsb_prime_wave1/cld858_cfdna_nuclease_coupling.md`](../../docs/triage/avsb_prime_wave1/cld858_cfdna_nuclease_coupling.md) *(supersedes `GY-S06_CFDNA_END_COUPLING`)*
- **Final Status:** **`DROPPED` (Phase 0 Post-Harvest Field Sense-Check Fast-Kill)**
- **Kill Date:** `2026-12-15` (O.J.R. approved)
- **Vault & Outcome Exposure:** **`0` FASTQ/BAM files downloaded; `0` alignments run; `0` outcomes touched; `DEV` / `VAL_DEV` / `VAULT_FINAL` never instantiated**
- **Primitives Built / Counter:** `0` (`NOVEL_METHOD_COUNTER` unchanged; `P-194`/`P-195` never executed on data)

---

## 1. Kill Anatomy (Why Fast-Killed at Phase 0)

1. **`PRJNA842499` is *urinary* cfDNA (`Chen et al., PLOS Genetics 2022`), NOT murine plasma (`Zhou et al., PNAS 2023`), and contains `0` `Dffb-/-` mice:**
   - Verified across all `29` paired-end (`2 × 75 bp`) Illumina NextSeq 500 runs in [`results/prjna842499_ena_manifest.tsv`](results/prjna842499_ena_manifest.tsv):
     - `WGS` (`n = 16`, `76.38 GB` `.fastq.gz` / `52.84 GB` `.sra`, `868,815,215` read pairs): `9 WT` (`4M, 5F`), `4 Dnase1-/-` (`2M, 2F`), **`3 Dnase1l3-/-` (`0M, 3F` — 100% female-confounded)**, **`0 Dffb-/-`**.
     - `Bisulfite-Seq` (`n = 13`, `33.38 GB` `.fastq.gz` / `24.81 GB` `.sra`, `414,209,784` read pairs): `4 WT` (`1M, 3F`), `6 Dnase1-/-` (`3M, 3F`), `3 Dnase1l3-/-` (`1M, 2F`), `0 Dffb-/-`.
   - Furthermore, `chen2022_ucfdna` pooled urine from 3 mice per sample and sequenced only Qubit-quantifiable pools (`44/63`), introducing survivor/concentration selection bias in `WT` and `Dnase1l3-/-`.
2. **All murine *plasma* nuclease-KO cohorts sit behind controlled-access EGA:**
   - Verified in the Data Availability sections of `serpas2019_pnas` (`EGAS00001003174`), `han2020_ajhg` (`EGAS00001003514`, including `Dffb-/-` and `Dnase1-/-` plasma), `zhou2023_pnas` (`EGAS00001000962`, `EGAS00001003174`, `EGAS00001003409`, `EGAS00001003514`, `EGAS00001004080`, `EGAS00001004342`, `EGAS00001005563`, `EGAS00001006700`, `EGAS00001006701` — where `PRJNA842499` provided only the urinary subset), and `jiang2026_4end` (`EGAS00001003409`).
3. **Inverted urinary nuclease biology & fatal Matched-$N$ power cliff:**
   - In urine (`chen2022_ucfdna`), `DNASE1` dominates (`43.4%` vs `11.6%` in plasma), so `Dnase1-/-` already drives massive 1D shifts (24× DNA elevation, 3× `>150 bp`, T-end motif drop `27.0% -> 24.8%`, `JI-U` drop `28.2 -> 17.8`), inverting the plasma "1D-blind `Dnase1-/-`" premise.
   - Conversely, `Dnase1l3-/-` shows no statistically significant urinary shift (`p = 0.216–0.572`) and has only `n = 3` all-female WGS samples (`1` mouse per held-out vault fold), making mouse-level Matched-$N$ confirmation mathematically impossible, while `P-194` `DFFB -> DNASE1L3` sequential cleavage has `0` `Dffb-/-` mice.
4. **`OPEN_BULKY` raw FASTQ format & 2026 literature overlap:**
   - `PRJNA842499` provides no pre-aligned BAMs (`76.38 GB` raw WGS `.fastq.gz`), and `GSE71378` GEO `.bb` files are pre-called WPS nucleosome protection peaks only (`IH02` raw paired FASTQ = `44.64 GB`).
   - Meanwhile, 2026 *Cell Genomics* (`jiang2026_4end`) already directly quantified `2-end`/`4-end` co-cleavage pairs (`DNASE1L3-DNASE1L3`, `DFFB-DFFB`, `DFFB-DNASE1L3`, `DNASE1-DNASE1L3`), and 2026 *Nat. Methods* (`jeepers2026`) already modeled R1/R2 jagged-end repair asymmetry (`JCR`) in sibling mode (`~9x` depth).

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Vault Hygiene Disclosure:** **`0%` `DEV` exposure.** Zero FASTQ/BAM files were downloaded, zero reads were aligned, and zero outcome tables were inspected; all datasets remain `100%` unconsumed.
- **On `PRJNA842499` (`prjna842499_dnase1l3_cfdna`, marked `POISONED_TRAP` / `REFERENCE_ONLY`):** **`NO_VIABLE_SPINOFF`** as a standalone confirmatory hypothesis track (`0` `Dffb-/-` runs, `n=3` sex-confounded `Dnase1l3-/-` WGS, `n=4` `Dnase1-/-` WGS, Qubit-filtered 3-mouse urine pools, and `76.38 GB` unaligned FASTQs). Its paired `WGS + BS-seq` urinary runs (`n=29`) remain useful only as a small-`n` biophysical operator reference if paired with external EGA plasma access.
- **Open human cfDNA resources noted during Phase 0 scouting (unlaunched):** `FinaleDB` (5-column `hg19`/`hg38` `(chr, start, end, MAPQ, R1_strand)` BEDs; e.g., Zenodo `6914806` `breast.tar` `25` pairs), `PRJNA1246997` (`6` open 2025 human plasma `ssDNA` WGS runs), `PRJNA695527` (`8` human SLE soluble/microparticle runs), and `PRJNA963064` (HL60 apoptosis pellet/supernatant) remain open and untouched, but lack genetic nuclease-KO ground truth and directly confront *Cell Genomics* 2026 / *Nat. Methods* 2026 incumbency and `FinaleDB` batch constraints.
