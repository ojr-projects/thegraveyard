# Law L03 — Physical Null, Decoy & Mappability Saturation Trap

> **Statement:** Standard genomic/proteomic QC filters (`umap k50 == 1.0`, decoy flags, `RepeatMasker`-blind short-read calls, and artificial plasmid reporters) routinely pass **micro-homologous shattering shards, polymer/polymerase errors, and vector-junction artifacts at `10×–25×` the rate of true biology**, while artificial reporter systems often exhibit near-zero transfer to endogenous chromosomes.

---

## 1. Empirical Evidence Across the Graveyard (`[VERIFIED]`)

| Corpse | Broken Filter / Physical Null | Exact Measured Artifact Rate | Verified Physical Root Cause & Antidote |
|---|---|---|---|
| **[`eccdna_investigation`](../interactions/eccdna_investigation.md)** | `M50 == 1.0` (`50-bp` mappability) & unmasked reference windows | **`29 / 103` (`28.2%`)** of `M50 == 1.0` `ecDNA` fold-backs were **non-unique at `14–20 bp`**; unmasked decoys inflated false positives **`12.8×`** (`1.29% → 16.45%`) | `50-bp` uniqueness hides exact `14–20 bp` repeat-seed collisions that misalign split reads; solved in **`38 s` (`32 MB`)** with a **`28-bit k=14` C-bitset (`PRIM-10`)** |
| **[`eccdna_investigation`](../interactions/eccdna_investigation.md)** | Treating fold-back (`Option B`) split reads as inverted-duplication `BFB` initiation (`9.40% vs 1.73%` `DEV`, `6.45% vs 1.29%` `VAULT_FINAL`) | **`68.0%` (`70 / 103`)** were local breakpoint-proximal shards (`med dist_disc = 285 bp vs 62,557 bp`, `p = 2.20e-37`); **`41.3%`** of `>=20 bp` outer BLAT hits landed on the same chromosome (`cis`-shattering) vs `0.41%` other amplicons; only **`12 / 103` (`1.09%`)** survived | Local fold-back shattering creates short `cis` inverted fragments (`PRIM-11`); meanwhile `RepeatMasker` also routed true Sfeir TA-repeat breaks into `Artifact`, proving tandem-repeat-aware stratification (not blind deletion) is required |
| **[`eccdna_investigation`](../interactions/eccdna_investigation.md)** | `POLQ`-dependence attribution for `pi_bio_TMEJ` | Passed `Gate 1` (`0.9167 vs 0.4667`, `n=15 vs 4`), yet remained **`0.593–0.73` in `POLQ_KO`** while true `TINS` dropped to **`0.000–0.0016`** (`ART558 = 0.0553–0.0604`) | `exact-MH` survives without `POLQ` (`POLQ`-independent MMEJ/annealing); requires genetic/chemical KO specificity (`POLQ_KO` + `ART558`) |
| **[`weft-audit`](../interactions/weft-audit.md)** | `HARPE DPR` plasmid-library assay (`N=121,930`, `Gate B +0.03425/+0.03874`) as proxy for endogenous human transcription | **`~40%`** of `HARPE` signal sat at **plasmid backbone junctions (`+17 / +35`)**; `96%+` of interior signal duplicated `Puffin`/`ProCapNet` (`r = 0.9588`); **endogenous `chr8` K562 PRO-cap transfer `r = -0.0620 / -0.0449` (`dR2 < 0`)** | Episomal plasmid promoters do not generalize to chromatinized native loci; mandatory `STEER_31` endogenous crosswalk before scaling |
| **[`weft-chimera`](../interactions/weft-chimera.md)** | Unmasked `S1-END-seq` & `Nanopore` vs-bg non-B DNA calls (`GSE204808`, `GSE292750`) | **`37–83%`** vs `2.3%` `RepeatMasker` enrichment (`distinct-3mer AUROC = 0.71–0.97`, `WC_CRUCIFORM = 0.4%`); `0 / 31` Nanopore unmasked contrasts reached `p <= 0.05`; `0` `PCAWG` FWER `< 0.01` | Repeat/low-complexity polymer regions drive short-read sequencing stalling and `S1` hypersensitivity (`gnomAD` Illumina artifact confirmed in `weft-hillclimb triage`: `umap k50==1.0` fails!) |
| **[`weft-microbe`](../interactions/weft-microbe.md)** | `Psph` 6mA (`1A`) outer-flank `+12` peak (`p = 1.24e-7`) + wrong reference genome | `+12` peak **persisted in `ΔhsdMSR` Type I MTase knockout (`p = 8.98e-6`)** and missed SMRT IPD (`r = -0.07`); plus `NC_000913.2` vs `.3` ref shift | Physical chemistry / enzyme preference / IPD sequence artifact mimics epigenetic modification unless grounded in KO controls (`ΔhsdMSR`, `POLQ_KO`, `NC_000913.3`) |
| **[`MonoPep`](../interactions/MonoPep.md)** | Proteomics `PXD046825` reverse-decoy label | `rev_sp` decoy rows carried **`isDecoy="false"`** in metadata | Always inspect accession prefixes (`rev_sp`), never trust upstream boolean flags blindly |

---

## 2. Structural Lesson (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

- **Physical Hierarchy of Validation:** Reference alignment (`M50`) → `k=14` exact bitset (`38s`, `PRIM-10`) → low-complexity / repeat stratification (`RepeatMasker` + `3-mer` entropy, **not** blind deletion!) → endogenous biological/chemical knockout (`POLQ_KO`, `ΔhsdMSR`, `chr8` native PRO-cap).
- **`[SYNTHESIS — UNTESTED]`:** **[`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)** operationalizes this full cascade on HiFi/ONT `ecDNA` reads.
