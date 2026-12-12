# Parked Repository Notice — `WEFT-Forensics`

- **Status:** **`PARKED / FOLDED INTO weft-audit` (2026-12-02)**
- **Decision (O.J.R.):** Consolidated portfolio around two active flagship engines (**`weft-audit`** + **`weft-phase`**). Zero `CP0`/`CP1` code executed, zero Stage-2 Rust forks written, zero AWS spend, `VAULT_FINAL` never opened.

## Why Parked
Strategic portfolio consolidation on 2026-12-02 following the fast-kills of `weft-chimera` and `weft-microbe`:
1. **Multi-platform GIAB raw BAM sequencing-error forensics (50–200 GB AWS streaming)** carries high risk of landing in the exact same *'statistically real G-content/homopolymer caller quirk, too niche for a standalone Stage-2 repo'* outcome as `weft-microbe` Arm 1B.
2. **Retrospective human `FinaleDB` cfDNA** faces severe pre-analytical batch confounding (mirroring `weft-chimera`'s `GSE292750` `p = 0.90` null).
3. Consolidating into **`weft-audit` + `weft-phase`** avoids spreading bandwidth across heavy AWS BAM-streaming infrastructure.

## What Was Salvaged & Where It Lives Now
- **`NanoSeq` Shared-Baseline Verdict + `Petljak ΔUNG` 9-pair test of `SBS2 vs SBS13` `+2..+7`** (`< 1 GB`, half-day local check) → Retained as an **optional lightweight mutation-credibility add-on** for the main published paper's mutagenesis section (no standalone repo required!).
- Full GIAB / `Dnase1l3-/-` (`PRJNA842499`) blueprint remains preserved in `docs/BLUEPRINT.md` if ever revived.

## Reactivation Rule
Do **not** begin `CP0` work in this repository unless O.J.R. explicitly un-parks it and runs a `Pre-CP0` scope review with Claude Fable under `docs/META_PLAN.md` §3.7 (Rules 1–9).
