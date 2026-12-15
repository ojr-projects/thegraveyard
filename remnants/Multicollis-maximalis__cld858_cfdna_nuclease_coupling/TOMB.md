# `TOMB.md` — `Multicollis-maximalis__cld858_cfdna_nuclease_coupling`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Phase-0 Fast-Kill Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld858_cfdna_nuclease_coupling`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld858_cfdna_nuclease_coupling`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld858_cfdna_nuclease_coupling` (supersedes Crypt synthesis `GY-S06_CFDNA_END_COUPLING`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c`
- **Kill Date & Category:** `2026-12-15` | `PRE_EXEC_KILL` (`Phase 0 Post-Harvest Field Sense-Check`, O.J.R. approved **Option A**)
- **Original Footprint:** `35,454` bytes (`~34.6 KB`; `KILL_REPORT.md`, `LAB_NOTEBOOK.md`, `LITERATURE_INDEX.md`, `STATUS.md`, `results/prjna842499_ena_manifest.tsv` `8.4 KB`)
- **Vault Status:** `100% VIRGIN / 0 FASTQ or BAM downloaded / 0 alignments / 0 outcomes touched / 0 splits created`
- **Salvage Classification:** `NO_VIABLE_SPINOFF` on `PRJNA842499` (`prjna842499_dnase1l3_cfdna` marked `POISONED_TRAP` / `REFERENCE_ONLY`; `NOVEL_METHOD_COUNTER` unchanged)
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Original Premise (`GY-S06` → `cld858`):** Measure intra-molecular `5'↔3'` cfDNA fragment co-cleavage (`256` end-motif pairs) across murine nuclease knockouts (`Dnase1-/-`, `Dnase1l3-/-`, `Dffb-/-`) and healthy/cancer plasma to isolate sequential enzyme cleavage (`DFFB -> DNASE1L3`, `P-194`) and R1/R2 end-repair fill-in (`P-195`) after conditioning on local `4-mer` sequence preference, `14-bp` repeat uniqueness (`PRIM-10`), and nucleosome position (`167 vs 147 bp`).
- **Phase-0 Audit Gate:** Before downloading `76.38 GB` `.fastq.gz` or installing aligners (`minimap2`, `samtools`, `bwa`, `mm10.fa` absent), verify sample source (`plasma` vs `urine`), genotype balance (`Dffb-/-` presence), sex confounding, and 2026 cfDNA co-cleavage incumbents. Verdict: **`WRONG CORNER`** -> Immediate Phase-0 Fast-Kill.

---

## 3. Datasets, Accessions & Split/Vault Protocol

Live ENA / NCBI SRA `runinfo` / BioSample XML / GEO audit (`results/prjna842499_ena_manifest.tsv`, zero FASTQ bytes pulled):

- **`PRJNA842499` (`Chen et al., PLOS Genetics 2022`, `PMC9258866`) — Urinary cfDNA Only (NOT `Zhou 2023` Murine Plasma!):**
  - `29` paired-end (`2 × 75 bp`) Illumina NextSeq 500 runs (`0` pre-aligned BAMs):
    - **`WGS` (`n = 16`, `76.38 GB` `.fastq.gz` / `52.84 GB` `.sra`, `868,815,215` read pairs):** `9 WT` (`4M, 5F`), `4 Dnase1-/-` (`2M, 2F`), **`3 Dnase1l3-/-` (`0M, 3F` — 100% female-confounded!)**, **`0 Dffb-/-`**!
    - **`Bisulfite-Seq` (`n = 13`, `33.38 GB` `.fastq.gz`, `414,209,784` pairs):** `4 WT` (`1M, 3F`), `6 Dnase1-/-` (`3M, 3F`), `3 Dnase1l3-/-` (`1M, 2F`), **`0 Dffb-/-`**.
  - Methods bias: urine pooled from `3` mice/sample; only Qubit-quantifiable pools (`44/63`) were sequenced.
- **Murine *Plasma* Nuclease-KO Cohorts Are Controlled-Access EGA:**
  - `Serpas 2019` (`EGAS00001003174`), `Han 2020` (`EGAS00001003514` with `Dffb-/-` & `Dnase1-/-` plasma), `Zhou 2023` (`EGAS00001000962`..`006701` — `PRJNA842499` supplied only urine), `Jiang 2026` (`EGAS00001003409`). (`PRJNA842841` has KOs but is `eccDNA` `RCA`/`Tn5`, not linear plasma cfDNA.)
- **Other Audited Open Controls:**
  - `GSE71378` (`Snyder 2016`): GEO `.bb` files are WPS peak maxima only (raw `IH02` `ssDNA` FASTQ = `44.64 GB`).
  - Open human controls without KO genetics: `FinaleDB` (5-col `BED`, e.g., `Zenodo 6914806` `25` breast pairs), `PRJNA1246997` (`6` 2025 human `ssDNA` runs), `PRJNA695527` (`8` SLE runs), `PRJNA963064` (HL60 apoptosis), `PRJNA1057115` (`0` SRA runs).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

No solver or pipeline was built (`0` scripts, `0` splits). Consult `results/prjna842499_ena_manifest.tsv`, `LITERATURE_INDEX.md` (`10` converted 2016–2026 full-text cfDNA papers), and `LAB_NOTEBOOK.md` (`Entry 1`).

**Non-Obvious Biological & Metadata Traps (`S06` Falsified on `PRJNA842499`):**
1. **Inverted Urinary vs Plasma Nuclease Biology:** In urine (`Chen 2022`), `DNASE1` accounts for **`43.4%`** (vs `11.6%` in plasma), so `Dnase1-/-` drives massive `1D` shifts (`24×` DNA elevation, `3× > 150 bp`, `T`-end drop `27.0% -> 24.8%`, `JI-U` drop `28.2 -> 17.8`), destroying plasma `S06`'s "1D-blind `Dnase1-/-`" premise. Meanwhile urinary `Dnase1l3-/-` shows no significant 1D shift (`p = 0.216–0.572`) and leaves only **`n = 3` all-female WGS samples (`1` mouse per vault fold)**.
2. **2026 Direct Field Scoops:** **Jiang et al. (*Cell Genomics* 2026, `PMC12985390`, `jiang2026_4end`)** already modeled direct `2-end`/`4-end` co-cleavage (`DNASE1L3-DNASE1L3`, `DFFB-DFFB`, `DFFB-DNASE1L3`, `DNASE1-DNASE1L3`), and ***Nat. Methods* 2026 (`jeepers2026`)** already modeled `R1`/`R2` jagged-end repair asymmetry (`JCR`).

---

## 5. Verified Quantitative Results & Audit Ledger

Verified live metadata & literature audit (`0` downloads):
- `PRJNA842499` (`29` runs): `0` `Dffb-/-`; `3` `Dnase1l3-/-` WGS (`100%` female); `4` `Dnase1-/-` WGS (`44/63` Qubit-selected urine pools); `76.38 GB` unaligned WGS `.fastq.gz` (`868.8M` pairs).
- Cross-check confirmed all published `Serpas`/`Han`/`Zhou`/`Jiang` plasma KO datasets sit under controlled-access `EGAS00001*`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** Directly tested Crypt synthesis **`S06`** (`weft-forensics` × `eccdna_investigation`) at Phase 0 and cleanly caught that the sole open KO accession (`PRJNA842499`) was **urinary**, `Dffb`-empty, sex-confounded (`n=3` female `Dnase1l3-/-`), and overshadowed by 2026 *Cell Genomics* (`2-end/4-end`) + *Nat. Methods* (`JEEPERS`).
- **Anti-Pattern (`L03`/`L05`):** Never assume an SRA BioProject cited inside a multi-EGA paper contains the *plasma* subset of that paper without inspecting `BioSample` XML (`tissue = urine` vs `plasma`) and genotype counts (`n = 0 Dffb-/-`).
- **Disposition:** `PRJNA842499` tagged `POISONED_TRAP` / `REFERENCE_ONLY`, `NO_VIABLE_SPINOFF`.

---

## 7. Resurrection Conditions & First Steps

Resurrect intra-molecular `5'↔3'` nuclease-KO co-cleavage **only** if:
1. Controlled-access **plasma** nuclease-KO BAMs (`EGAS00001003514` `Han 2020` `Dffb-/-`/`Dnase1-/-`, `EGAS00001003174` `Dnase1l3-/-`, balanced sex & `n >= 10`/genotype) are obtained legally.
2. Any new operator defines an algebraic invariant distinct from *Cell Genomics* 2026 `4-end` co-cleavage pairs and *Nat. Methods* 2026 `JCR` before writing code.
