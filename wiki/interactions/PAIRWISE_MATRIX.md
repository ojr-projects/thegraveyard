# Pairwise Graveyard Interaction & Compatibility Matrix (`wiki/interactions/PAIRWISE_MATRIX.md`)

> `[VERIFIED]` Shared-failure & complementary-kernel map across all **`20`** corpses (`12` tombs + `8` remnants). `[SYNTHESIS — UNTESTED]` links point directly to `S01`–`S05`.

---

## 1. Cross-Corpse Law & Mechanism Matrix

| Corpse | Primary Laws Violated / Proved | Salvaged Primitives | Strongest Direct Pairings (`[SYNTHESIS — UNTESTED]` & `[VERIFIED]`) |
|---|---|---|---|
| **[`MonoPep`](MonoPep.md)** | `L01`, `L03`, `L05` | `PRIM-02` (Joint SIM + 1-df + CR3), `rev_sp` decoy check | `× 07_twinpeaks` (`G7b` + `89%` floor null in [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)); `× 10_weft_dupguard` (DMS jackpots); `× weft-audit` (`Floor 1A`) |
| **[`chromatin-repair`](chromatin-repair.md)** | `L02`, `L04`, `L05` | `PRIM-05` (`sd_sc` scaling, `N_eff`, per-donor locus dedup) | `× eccdna_investigation` (shared `HMF`/`PCAWG` & `SNOWMAN` `±1–3 bp` jitter); `× 01_nhanes_extremal` ([`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md)) |
| **[`eccdna_investigation`](eccdna_investigation.md)** | `L03`, `L05` | `PRIM-10` (`k=14` C-bitset `38s`), `PRIM-11` (`4`-part `cis`-shard), `TINS` | `× 09_weft_snapback` (`1D` SW for imperfect `TINS`); `× weft-chimera` (RepeatMasker stratification in [`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)); `× chromatin-repair` |
| **[`weft-audit`](weft-audit.md)** (`DELETED_LOCAL`) | `L01`, `L03`, `L04` | `PRIM-01` (`Floor 1A` QR + `STEER_29`), `PRIM-14` (`STEER_31` plasmid/endog.) | `× MonoPep` + `07_twinpeaks` ([`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)); `× eccdna_investigation` ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)); `× 07_weft_radon` (`RNAfold`/Puffin ceiling) |
| **[`weft-chimera`](weft-chimera.md)** | `L03` | `distinct-3mer` (`AUROC 0.71–0.97`) + `RepeatMasker` stratifier | `× eccdna_investigation` ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)); `× weft-hillclimb triage` (`gnomAD` Illumina stalling vs long-read HiFi/ONT) |
| **[`weft-epidemiology`](weft-epidemiology.md)** | `L02`, `L05` | `eff_clades`, `top2_clade_var_frac`, `oracle2_iid_perm`, WHO-LD mask | `× chromatin-repair` (`N_eff` collapse law `L05`); `× weft-hillclimb triage` (`XH5` kill lineage) |
| **[`weft-forensics`](weft-forensics.md)** | `L03`, `L05` | `5'↔3'` dual-anchor `dd` (`256` pairs), `F1R2/F2R1` mate `dd`, `NanoSeq SBS5` | `× weft-microbe` (`Arm 1B` homopolymer G-drift warning); `× weft-chimera` (`FinaleDB` batch vs `GSE292750`); `× eccdna_investigation` |
| **[`weft-microbe`](weft-microbe.md)** | `L01`, `L03`, `L04` | Cubic G-count log-link (`1B`), `ΔhsdMSR` KO anchor (`1A`) | `× weft-qec` + `10_weft_dupguard` ([`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)); `× 07_weft_radon` (`Rend-seq` & `ΔnusA` target lineage) |
| **[`weft-qec`](weft-qec.md)** | `L02`, `L05`, `L06` | `PRIM-03` (distant witness + Schur LRT), `PRIM-04` (`2×3³` IPF), `PRIM-07` (`H_8`) | `× 01_nhanes_extremal` ([`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md)); `× weft-microbe` + `02_weft_fiber` ([`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)); `× 07_weft_radon` ([`S05`](../syntheses/S05_purity_stratified_radon_rna_contacts.md)) |
| **[`weft-ribo`](weft-ribo.md)** | `L04`, `L05`, `L06` | `Track U3` ($\operatorname{KL}_{\text{AA}} + \operatorname{KL}_{\text{syn}\mid\text{AA}}$), read-length guillotine | `× weft-microbe` (`3A/3B` killed `+12..+35 nt` downstream); `× weft-hillclimb triage` (`-6..0` codon core → `RiboTriad`); `× weft-audit` |
| **[`weft-rna`](weft-rna.md)** | `L01`, `L04`, `L05` | Signed `9-df` (`WC+GU`, `GU-vs-AC`, `Non-WC/GU`), `80%` `mmseqs2`, MPSA `dd` | `× weft-microbe` (`3A/3C/1B` pre-undermined); `× 07_weft_radon` (`T07-S8` & `RNAfold` K3); `× weft-scalefree` (`Wong` `F3`) |
| **[`weft-scalefree`](weft-scalefree.md)** | `L01`, `L03`, `L04`, `L05` | `PRIM-15` (`K=6,660` cones, DR-AIPW, `vault_guard.py`, `v08` eqFP/missingness suite) | `× 07_twinpeaks` (`Wall 2` Rank-1→Rank-2); `× MonoPep` + `weft-audit` ([`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)); `× 10_weft_dupguard` (`PSERM`) |
| **[`02_weft_fiber`](weft-hillclimb__02_weft_fiber.md)** | `L02`, `L05`, `L06` | `PRIM-16` (`2.43 ms` `u64 POPCNT`, `fixed_width` binning, Sliding-Nucleosome Theorem) | `× weft-qec` (inherited `bitplane_popcnt.c`); `× 10_weft_dupguard` + `weft-microbe` ([`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)) |
| **[`07_weft_radon`](weft-hillclimb__07_weft_radon.md)** | `L02`, `L04`, `L05` | `PRIM-08` (Amari `H_2`, `mask_polyu_3prime_suffix`), `T07-S1/S3` & `T07-S6` proofs | `× weft-qec` ([`S05`](../syntheses/S05_purity_stratified_radon_rna_contacts.md)); `× 09_weft_snapback` (`markov_buf=3` self-blinding); `× weft-microbe` (`Rend-seq` & `ΔnusA`) |
| **[`09_weft_snapback`](weft-hillclimb__09_weft_snapback.md)** | `L04`, `L06` | `PRIM-09` (`1D` `j≈0` banded SW + pinned `APOBEC3A` loop check) | `× 07_weft_radon` (direct mathematical failure proof of `markov_buf=3`); `× eccdna_investigation` ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)) |
| **[`10_weft_dupguard`](weft-hillclimb__10_weft_dupguard.md)** | `L05`, `L06` | `NN-RMSE` `0.10–0.14` valley, $L_{\text{eff}} D_{\text{KL}} / \ln N$ fiber bound | `× weft-qec` + `weft-microbe` ([`S04`](../syntheses/S04_ternary_log_link_nanopore_mod_auditor.md)); `× MonoPep` + `07_twinpeaks` (`PSERM Rep 1` jackpots, [`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)) |
| **[`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md)** | `L03`, `L05`, `L06` | `44` pre-exec kill boundaries (`gnomAD`, `Fiber-seq`, `Z_20`, `MIMIC-IV` Berkson) | `× eccdna_investigation` + `weft-chimera` ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)); `× 01_nhanes_extremal` (`XH4` rules in [`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md)) |
| **[`01_nhanes_extremal`](Multicollis-maximalis__01_nhanes_extremal.md)** | `L02`, `L05`, `L06` | `PRIM-06` (`hr_solver.py` weighted `eglearn` + 1-factor $t$-copula + Rao–Wu–Yue) | `× weft-qec` + `07_twinpeaks` ([`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md)); `× weft-hillclimb triage` (`XH4` Berkson warning) |
| **[`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md)** | `L01`, `L04`, `L06` | `PRIM-12` (`go1.24` `8.5–16.3×`), `PRIM-13` (`89%`-floor null), `P-01` capacity bound | `× MonoPep` + `weft-audit` ([`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)); `× 01_nhanes_extremal` ([`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md)) |
| **[`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md)** | `L02`, `L06` | `Translate-Back Shared-Ancestor Test` (`QEC-07/08` + `v2`/`v3` forensic ledger) | `× weft-qec` (`H_8` classical parity twin); `× 07_weft_radon` (`QEC-08` bulk cell-state heterogeneity = `T07-S1/S3`) |

---

## 2. How to Read Interaction Pairs

Every individual corpse page in this directory documents:
1. **Verified Graveyard Record (`[VERIFIED]`):** Exact kill root cause, laws demonstrated, and verified salvageable primitives.
2. **Pairwise Cross-Pollination (`[VERIFIED]` overlaps + `[SYNTHESIS — UNTESTED]` antidotes):** Concrete pairings where another tomb/remnant neutralizes this corpse's fatal trap or reuses its strongest kernel.
