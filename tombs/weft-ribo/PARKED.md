# Parked Repository Notice — `WEFT-Ribo`

- **Status:** **`PARKED / FOLDED INTO weft-audit` (2026-12-02)**
- **Decision (O.J.R.):** Consolidated portfolio around two active flagship engines (**`weft-audit`** + **`weft-phase`**). Zero `CP0`/`CP1` code executed, zero Stage-2 Rust forks written, zero AWS spend, `VAULT_FINAL` never opened.

## Why Parked
Strategic portfolio consolidation on 2026-12-02 following the fast-kills of `weft-chimera`, `weft-microbe`, and `weft-epidemiology`:
1. **Downstream mRNA entry-helicase hairpins (`+12..+35 nt`)** carry `±2–5 nt` distance jitter—directly hit by `weft-microbe` Gate 3A's fixed-offset jitter kill.
2. **Within-transcript ribosome queueing autocorrelation** poses the exact spatial-ACF effective-$N$ collapse risk observed in `weft-microbe` Sub-gate 3B (`N_dev = 201`).
3. Focusing O.J.R.'s engineering and audit bandwidth on the two highest-ceiling active flagships (**`weft-audit`** + **`weft-phase`**) gives far stronger publication leverage than building a separate mixed-radix Ribo-seq Rust crate right now.

## What Was Salvaged & Where It Lives Now
- **`choros` vs. `iXnos` vs. `Riboformer` (2024) Ribo-seq residual auditing** → Folded into **`weft-audit` Habitat #6 (RNA Structure & Translation)**.
- Standalone mixed-radix antibiotic stalling `dd` (`GSE86536`/`GSE61619`/`GSE64488`/`GSE89704`) remains cleanly preserved in `docs/BLUEPRINT.md` if revisited later.

## Reactivation Rule
Do **not** begin `CP0` work in this repository unless O.J.R. explicitly un-parks it and runs a `Pre-CP0` scope review with Claude Fable under `docs/META_PLAN.md` §3.7 (Rules 1–9).
