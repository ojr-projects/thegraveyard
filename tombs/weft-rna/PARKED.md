# Parked Repository Notice — `WEFT-RNA`

- **Status:** **`PARKED / FOLDED INTO weft-audit` (2026-12-02)**
- **Decision (O.J.R.):** Consolidated portfolio around two active flagship engines (**`weft-audit`** + **`weft-phase`**). Zero `CP0`/`CP1` code executed, zero Stage-2 Rust forks written, zero AWS spend, `VAULT_FINAL` never opened.

## Why Parked
Following the 2026-12-02 fast-kills of `weft-microbe` (`CP1`) and `weft-chimera` (`CP1`), three of `weft-rna`'s four standalone premises were empirically undercut before writing a line of `CP0` code:
1. **Fixed-offset $4^2$ RNA stem discovery failed on textbook *E. coli* Rho-independent terminators (`N = 1,348`, `p_adj = 0.086`)** in `weft-microbe` Gate 3A because minor stem-length and distance jitter smears fixed-offset pairs—and TRUB1/NSUN6/Drosha have *even smaller* `DEV` `N ~ 150–600`.
2. **`RNAfold` MFE residual auditing yielded negative held-out `ΔR² = -0.015`** on bacterial terminators (`weft-microbe` Sub-gate 3C).
3. **Nanopore Dorado basecaller artifact auditing (`weft-microbe` Arm 1B)** was dominated by a raw-scale nonlinear G-count drift and judged too niche to justify a standalone Stage-2 repo.

## What Was Salvaged & Where It Lives Now
- **Ishigami/Kinney 2024 risdiplam vs. branaplam 5'SS MPSA (`N = 32,768`, zero jitter, synthetic)** → Folded into **`weft-audit` Habitat #1 (RNA Splicing & Splicing Drugs)**.
- **`RNAfold` vs. `RibonanzaNet` / `RiNALMo` residual auditing on Ribonanza DMS/2A3** → Folded into **`weft-audit` Habitat #6 (RNA Structure & Translation)**.

## Reactivation Rule
Do **not** begin `CP0` work in this repository unless O.J.R. explicitly un-parks it and runs a `Pre-CP0` scope review with Claude Fable under `docs/META_PLAN.md` §3.7 (Rules 1–9).
