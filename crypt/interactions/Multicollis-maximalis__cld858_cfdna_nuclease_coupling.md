# Corpse Interaction Profile — `Multicollis-maximalis__cld858_cfdna_nuclease_coupling` (`PRJNA842499` / `S06`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld858_cfdna_nuclease_coupling/TOMB.md`](../../remnants/Multicollis-maximalis__cld858_cfdna_nuclease_coupling/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`34.6 KB` track dir / `HEAD b271c58`, `PRE_EXEC_KILL` Phase 0)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`0` FASTQ/BAMs downloaded, `0` alignments, `0` outcomes touched, `2026-12-15`):**
  - **Refutes `S06`'s `PRJNA842499` Execution Plan (`L03`/`L05`):** Live ENA/BioSample XML audit (`results/prjna842499_ena_manifest.tsv`, `29` NextSeq runs) proved `PRJNA842499` (*PLOS Genetics* 2022) is **urinary cfDNA** (NOT `Zhou 2023` murine plasma, which sits behind controlled-access EGA alongside `Serpas 2019`, `Han 2020`, `Jiang 2026`), pooled 3 mice/sample + Qubit-filtered (`44/63`), with **`0` `Dffb-/-`**, **`n=3` 100%-female `Dnase1l3-/-` WGS** (`1`/vault; urinary null `p=0.216–0.572`), and `n=4` `Dnase1-/-` WGS (`DNASE1 = 43.4%` in urine vs `11.6%` plasma, destroying the "1D-blind `Dnase1-/-`" premise).
  - **2026 Scoops (`L04`):** `Jiang et al.` (*Cell Genomics* 2026) already quantified `2-end`/`4-end` co-cleavage (`DNASE1L3`, `DFFB`, `DNASE1`), and `JEEPERS` (*Nat. Methods* 2026) already modeled `R1/R2` jagged-end repair (`JCR`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-forensics`](weft-forensics.md) & [`MEDITATIONS.md`](../MEDITATIONS.md) (`S06`) | Direct empirical audit of Crypt synthesis **`S06`** (`GY-S06_CFDNA_END_COUPLING`): confirms `[REFUTED ON PRJNA842499]` — SRA metadata showed urine ≠ plasma, `0` `Dffb-/-`, `n=3` sex-confounded `Dnase1l3-/-`, and `EGAS00001*` gates around all murine plasma KOs. | `[VERIFIED]` |
| [`syn118_psi_knockrbp_apa`](Multicollis-maximalis__syn118_psi_knockrbp_apa.md) & [`cld377_hiphop_moa_sim`](Multicollis-maximalis__cld377_hiphop_moa_sim.md) | Twin Phase-0 live-API provenance veto (`L03`/`L05`): auditing ENA BioSample XML + GEO supplements (`GSE71378 .bb` = WPS peaks only, raw `IH02` = `44.64 GB`) saved downloading `76.38–121 GB` of unaligned FASTQs before running a single byte of compute. | `[VERIFIED]` |
