# Corpse Interaction Profile — `Multicollis-maximalis__syn118_psi_knockrbp_apa` (`Ψ` × `KnockRBP`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__syn118_psi_knockrbp_apa/TOMB.md`](../../remnants/Multicollis-maximalis__syn118_psi_knockrbp_apa/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`25 KB` track dir / `HEAD c0efe4c`, `PRE_EXEC_KILL` Phase 0)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`0` outcomes touched, `0` vault splits instantiated, `2026-12-15`):**
  - **Direct `PUS`-KD Cell-Line Disjointness (`L05`):** All well-powered `PUS1`/`DKC1`/`RPUSD2` KDs (`377–1,021` APA rows) sit in `K562`/`HepG2` where `BIDSEQ_QUANT` has **`0` sites**, whereas `HEK293` has `0` (`PUS7`) / `33` (`TRUB1`) APA rows and `HeLa` has `0` `PUS` KDs (leaving `212` WT 3'-UTR `HeLa` sites → `~53` in `VAULT_FINAL`). Plus `Martinez 2022` & `Rodell 2026` scooped direct `HepG2` `PUS`-KD `AS`/`APA`.
  - **`DRS_DIRECTRMDB` `POISONED_TRAP` (`L03`):** Matched against quantitative `BIDSEQ_QUANT`, `DRS_DIRECTRMDB` (`134,834` calls) achieved only **`5 / 922` (`0.5%`, `10` at `0/+1 nt`)** concordance in `A549` and **`36 / 543` (`6.6%`, `68` at `0/+1 nt`)** in `HEK293/T`. Also caught `GSE201841` (*Arabidopsis*, wrong organism for `PRAISE`) and `KnockRBP`'s missing non-differential background (`|Δ| > 0.1` pre-filtering).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) (`v3` `Mayr/Xenium`) | Phase-0 non-outcome concordance auditing (`0.5%`/`6.6%` `DRS_DIRECTRMDB` vs `BIDSEQ_QUANT`, `GSE201841` species check) is the transcriptomic implementation of [`triage_graveyard`](Multicollis-maximalis__triage_graveyard.md)'s Exact-Dataset Cross-Tab Gate. | `[VERIFIED]` |
| [`eccdna_investigation`](eccdna_investigation.md) & [`weft-chimera`](weft-chimera.md) | `DRS_DIRECTRMDB` joins `M50 == 1.0` & unmasked `S1-END-seq` in [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md): uncalibrated Nanopore direct-RNA modification calls have `0/+1 nt` shift + `>93%` discordance unless anchored to chemical `BID-seq`/`GLORI` truth (`syn115_119_psi_recoding_adar` heads-up!). | `[SYNTHESIS — UNTESTED]` |
