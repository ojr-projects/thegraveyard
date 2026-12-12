# TOMB — `weft-forensics` (`WEFT-Forensics`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-forensics` (`git@github.com:ojr-projects/weft-forensics.git`) |
| **Local Path** | `/home/oliver/code/weft-forensics` |
| **Compacted `HEAD` SHA** | `e22a980de0aa5f662c96aae08721af40702250d1` (`2026-12-02T19:44:50+00:00`) |
| **Park / Consolidation Date** | `2026-12-02` (folded into flagship `weft-audit` + `weft-phase`) |
| **Kill Category** | `PARKED_CONSOLIDATED` (Zero `CP0`/`CP1` code executed, `$0` AWS, zero Stage-2 Rust forks) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNOPENED** (`splits/SPLIT_PROTOCOL.md` unfilled `TBD`; `0` data staged) |
| **Source Footprint** | `250,037` bytes (~`244 KB` scaffold only) |
| **Tomb Archive Footprint** | `tombs/weft-forensics/TOMB.md` + `PARKED.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise (`docs/BLUEPRINT.md`)
Three-pillar sequence-forensics program initialized `2026-12-01`:
- **Pillar A (Lead, `8.9/10`):** Cross-platform GIAB sequencing-error & caller forensics resolving WEFT v1's open `SBS5` shared-baseline mystery (6 short-range interacting pairs, $G^2_{\max} = 69.7$) by contrasting duplex **`NanoSeq`** (`< 5e-9` error) vs. `5`-platform GIAB false positives vs. `DeepVariant`/`Mutect2`/`DRAGEN` GQ residuals (`weft continuous --score-input`).
- **Pillar B (`7.0/10`):** Mechanistic cfDNA end-repair & nuclease cleavage geometry (`-25..+75 bp`, $5'\leftrightarrow 3'$ dual-anchor coupling `256` cross-end pairs, within-sample `90–145 bp` vs `160–175 bp` length-stratified `dd`).
- **Pillar C (`7.8/10`):** Targeted `Petljak ΔUNG` 9-pair causal confirmation of linear `SBS2 vs SBS13` `+2..+7` (`--shape-subset`) + `Zou 2021` / `Kucab 2019` repair branching.

### Pre-Registered Hard Kill Criteria (`docs/BLUEPRINT.md` §5)
1. **cfDNA Beyond-4mer Kill:** `< 5%` excess Amari KL outside `[+1..+4]` in `Dnase1l3-/-` and within-sample cancer cfDNA → kill biological fragmentomics claims.
2. **Batch-Leakage Kill:** Healthy A vs. B `FWER > 0.10` under within-sample length `dd` → ban cross-kit `FinaleDB` pooling.
3. **Seq-Forensics Non-Novelty Kill:** Zero non-local `DeepVariant`/`Mutect2` GQ-residual hits → publish `NanoSeq` verdict as concise note rather than standalone repo.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Sequencing-Error & Baseline:** NIST GIAB `HG002` (Illumina NovaSeq, Element AVITI, Ultima UG100, PacBio HiFi, ONT R10.4.1 Dorado v5.0.0), Cancer GIAB `HG008`, FDA SEQC2 `HCC1395` (`SRP162370`), `NanoSeq` (Abascal et al. *Nature* 2021, Zenodo `4608828`).
- **cfDNA Controls:** Murine `Dnase1l3-/-`, `Dnase1-/-`, `Dffb-/-` (`PRJNA842499`), Snyder 2016 dsDNA vs ssDNA control (`GSE71378` / `SRP061633`), `FinaleDB`.
- **DNA Repair KOs:** Petljak 2022 (`PRJNA832427`), Zou 2021 (`doi:10.17632/d58cv549v6.1`), Kucab 2019 (`doi:10.17632/m7r4msjb4c.2`).
- **Planned Splits (`splits/SPLIT_PROTOCOL.md`):** `HG002` odd chroms (`DEV`) → secondary chroms (`VAL_DEV`) → `HG008` + `SEQC2` + unseen `FinaleDB` (`VAULT_FINAL`). Enforce NIST high-conf BED + `umap k50 == 1.0` + repeat matching; pre-registered 9-pair `--shape-subset` on `Petljak ΔUNG`.

---

## 4. Decompression Blueprint (Proposed Stage-2 Extensions)

Scaffold only (`pilot/.gitkeep`, `results/.gitkeep`, no scripts executed):
1. **`weft dual-anchor`:** Pack `5'` cut `[-8,+8]` (`32` bits) + inward `3'` cut `[-8,+8]` (`32` bits) into one `u64`; run `--cross-anchor-only` (`16×16 = 256` pairs stratified by `fragment_length × GC`).
2. **Mate/Strand Extractor (`F1R2 vs F2R1`, `R1 vs R2` `dd`):** Separates true R1/R2-symmetric mutations from AVITI R2 spikes, OxoG, and Klenow/T4 `5'↔3'` end-repair fill-in artifacts.
3. **Homopolymer/STR-Boundary Anchor & Wide `u128` (`L <= 150 bp`):** Anchors `5'`/`3'` tract edges stratified by `tract_base × tract_length`.

---

## 5. Verified Quantitative Results & Audit Ledger

- **Execution Record:** `0` `CP0`/`CP1` scripts written or executed; `0` held-out splits materialized.
- **Portfolio Decision (`2026-12-02`):** Parked immediately after `weft-microbe` (`Arm 1B` G-content caller quirk) and `weft-chimera` (`GSE292750` cfDNA `p=0.90` null) demonstrated that 50–200 GB AWS BAM streaming carried high risk of ending as a niche caller quirk, while retrospective `FinaleDB` faced unfixable tube/kit confounding.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Anti-Patterns Avoided Pre-Execution:** Heavy AWS BAM-streaming infra for marginal homopolymer artifacts (`weft-microbe` `Arm 1B`); clinical classification claims on batch-confounded retrospective cfDNA (`FinaleDB`).
- **Where Assets Migrated (`PARKED.md`):**
  1. `NanoSeq` shared-baseline check (`SBS5` mystery) + targeted 9-pair `Petljak ΔUNG` (`< 1 GB`, half-day local) became an optional lightweight check; the repair-branching biology evolved directly into **`03_weft_repair` → `weft-repair` (`27/27` PASS)**!
  2. Dual-anchor `5'↔3'` & `F1R2/F2R1` strand-asymmetry `dd` blueprint remains clean design salvage for any future BAM/cfDNA artifact screen.

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen as a standalone repo for `FinaleDB` screening or general BAM forensics. Reopen only if testing the exact **`5'↔3'` dual-anchor `dd`** on genetic nuclease KOs (`PRJNA842499` `Dnase1l3-/-` + `GSE71378` dsDNA-vs-ssDNA) OR answering WEFT v1's `SBS5` `NanoSeq` (`Zenodo 4608828`) mystery as a tiny local addendum.
