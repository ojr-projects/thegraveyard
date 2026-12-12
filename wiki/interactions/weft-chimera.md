# Corpse Interaction Profile — `weft-chimera`

- **Source Tomb:** [`tombs/weft-chimera/TOMB.md`](../../tombs/weft-chimera/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`197.23 MB` local / `HEAD f80dc4b`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Law Proved:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md).
- **Exact Findings:**
  - `Gate 1` (`S1-END-seq` `GSE204808`): saturated `2,016/2,016` base pairs with **zero anti-diagonal enrichment (`1.00 vs 1.00`)** and **`37–83%` vs `2.3%` `RepeatMasker`** enrichment (`distinct-3mer AUROC = 0.71–0.97`, `WC_CRUCIFORM = 0.4%`).
  - `Gate 2A` (`PCAWG` HRD vs HRP, `N = 426–2,614`): `0` FWER `< 0.01` across all `13` contrasts.
  - `Gate 2B` (`GSE292750` `PCa vs NC`): `dd` `p = 0.90` (`0/31` Nanopore `p <= 0.05` on unmasked vs-bg).
- **Salvaged Primitive:** `distinct-3mer` sequence-complexity entropy screen (`AUROC 0.71–0.97`) + `RepeatMasker` low-complexity stratifier.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`eccdna_investigation`](eccdna_investigation.md) | `weft-chimera` proved low-complexity tandem repeats hijack non-B breakage detectors (`37–83%`); `eccdna` proved blind `RepeatMasker` deletion hides real Sfeir TA-repeat breaks. Pairing them in **[`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)** creates **Repeat-Stratified (not Deleted)** long-read non-B callers. | `[SYNTHESIS — UNTESTED]` |
| [`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md) | `weft-chimera` (`S1-END-seq`) and `Hill 6 / Mystery C` (`gnomAD` short-read non-B indels) independently proved short-read/enzyme stalling at polymers invalidates unstratified non-B scans even when `umap k50 == 1.0`. | `[VERIFIED]` |
| [`weft-microbe`](weft-microbe.md) | `weft-chimera` saw `3-mer` repeats saturate `S1-END-seq` (`AUROC 0.71–0.97`); `weft-microbe` (`1B`) saw homopolymer `G`-tracts drive `R² = 0.457` Nanopore errors. Both feed `S02` and `S04`. | `[VERIFIED]` |
