# Corpse Interaction Profile — `eccdna_investigation`

- **Source Tomb:** [`tombs/eccdna_investigation/TOMB.md`](../../tombs/eccdna_investigation/TOMB.md)
- **State:** `FLAGGED_FOR_DELETION` (`257.85 MB` local / `HEAD 173eb88`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings:**
  - `Gate 1` `svCapture`: `pi_bio_TMEJ` separated TMEJ vs `exact-MH` (`0.9167 vs 0.4667` on `VAULT_FINAL`, `n=15 vs 4`), **but stayed `0.593–0.73` in `POLQ_KO`** while true `TINS` collapsed to `0.000–0.0016` (`ART558 = 0.0553–0.0604`).
  - `PCAWG` BRCA `tmej_activity 0.9843` tied `id6_count 0.9825` (`LRT p=0.901`); `POLQ` RNA `p=0.626`; MAF `Δ_TMEJ < 0` in `70.4–72.5%` donors; `Gate 2B` `MMBIR-like` `ecDNA vs BFB` failed `VAL_DEV` (`q=0.607`).
  - `Option B` fold-backs (`9.40% vs 1.73%` `DEV`, `6.45% vs 1.29%` `VAULT_FINAL`) collapsed under `4`-part `cis`-shard testing & a `28-bit k=14` C-bitset (`32 MB`, `38s` for `hg19`): **`68.0%` (`70/103`)** were local breakpoint-proximal shards (`med dist_disc = 285 bp vs 62,557 bp`, `p = 2.20e-37`), **`41.3%`** of `>=20 bp` outer BLAT hits landed in `cis` on the same chrom (`vs 0.41%` other amplicons), **`29/103`** `M50 == 1.0` hits were non-unique at `14–20 bp`, leaving **`12/103` (`1.09%`)** intact unique candidates (`HMF000014`, `HMF003607`).
  - Unmasked decoys inflated false positives **`12.8×`** (`1.29% → 16.45%`), yet `RepeatMasker` also routed Sfeir (*Nature* 2026) TA-repeat `ecDNA` breaks to `Artifact`.
- **Salvaged Primitives:** **`PRIM-10`** (`28-bit k=14` C-bitset), **`PRIM-11`** (`4`-part `cis`-shard filter), `TINS` KO-validated specificity benchmark.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`09_weft_snapback`](weft-hillclimb__09_weft_snapback.md) | **Exact Structural Synergy:** `09_weft_snapback` wanted to catch imperfect `TINS` fold-back `POLQ` primers (`2–4 bp`) using `2D` Radon (`0.00` helpers!). Its salvaged **`PRIM-09`** (`1D j≈0` banded Smith–Waterman) directly upgrades `eccdna_investigation`'s exact/1-mm `TINS` while keeping `POLQ_KO` (`0.000–0.0016`) specificity ([`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md)). | `[SYNTHESIS — UNTESTED]` |
| [`weft-chimera`](weft-chimera.md) | `weft-chimera` saw `37–83%` `RepeatMasker` / low-3mer polymer saturation (`AUROC 0.71–0.97`); `eccdna` saw `12.8×` decoy inflation + Sfeir TA-repeats pushed to `Artifact`. Combining them via **Repeat Stratification** (rather than deletion) solves both in [`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md). | `[SYNTHESIS — UNTESTED]` |
| [`weft-audit`](weft-audit.md) | `Floor 1A` QR (`PRIM-01`) prevents local trinucleotide/base composition from mimicking fold-back enrichment on the unique & repeat strata in [`S02`](../syntheses/S02_bitset_unique_repeat_stratified_longread_ecdna.md). | `[SYNTHESIS — UNTESTED]` |
| [`chromatin-repair`](chromatin-repair.md) | Shared `HMF`/`PCAWG` cohort, split geometry, and `PRIM-05` donor-locus `N_eff` protection. | `[VERIFIED]` |
