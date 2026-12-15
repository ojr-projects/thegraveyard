# Corpse Interaction Profile — `Multicollis-maximalis__cld874_rlbase_rloop_deconv` (`RLBase` Deconv)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld874_rlbase_rloop_deconv/TOMB.md`](../../remnants/Multicollis-maximalis__cld874_rlbase_rloop_deconv/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`399.2 KB` track dir / `HEAD b271c58`, `FAST_KILL_SUBTRACK` at `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`chr11, chr16, chr21` `DEV` panel, `2.72M` 100-bp bins, `158.66 s` pure-Go; `VAL_DEV`/`VAULT_FINAL` & `U2OS`/`HCT116` 100% sealed):**
  - **`5-RE` Restriction Step Missing in `RLBase` BigWigs (`L03`):** `Cut / Shifted-Null` jump ratio was only `0.938x–1.023x` (`Cut / Interior = 0.767x–0.997x`, max `1.106x`/`1.203x`), so `P-197` fragment inversion degraded AUPRC on every single target (`HeLa qDRIP 0.1351 -> 0.0722`, `DRIPc 0.2255 -> 0.1449`, `K562 sDRIP 0.1940 -> 0.0265`).
  - **`B0_SeqExprChrom` & Naive Consensus Saturate (`L04`):** On `NON_QMRLFS_LOW_GSKEW`, `B0` (`ATAC + RNA + GC`) swept `HEK293 2HBD_DRIPc` (`0.8770/0.1901` vs `P60 0.8126`, `P50 0.7925`) and `K562 sBLISS ETO` (`0.7517/0.1250` vs `P50 0.0652`, `P26 PCI 0.4812`), `B3` swept `HeLa qDRIP/DRIPc` (`0.1397/0.3073`), `NT2 SMRF` had only `22` bins/`1` positive (`L05`), and `R-loopBase v2.0` (*NAR* 2026) already re-analyzed `358` datasets (`NO_VIABLE_SPINOFF`).
  - **`P-196` Yield-Collapse Scaler Worked Locally:** Estimated `gamma_hat = 0.7825` (vs Crossley spike-in `~0.835`) and beat `B2_NaiveRNH` `4/4` (`+0.011..+0.083` AUROC), yet subtracting noisy `+RNH` still lost to unsubtracted `-RNH` (`B1`) and `B3`.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-audit`](weft-audit.md) & [`syn120_mirna_chromatin_processing`](Multicollis-maximalis__syn120_mirna_chromatin_processing.md) | `B0_SeqExprChrom` (`ATAC+RNA+GC` `AUPRC = 0.1901 / 0.1250`) sweeping tensor/deconv models (`P50/P60/P197/P26`) mirrors `Pangolin`/`Puffin` saturation (`L04`), while `P-26 PCI` collinear proxy blow-up (`beta_A 3.4–3.9`) mirrors weak-instrument regression leakage. | `[VERIFIED]` |
| [`12_ecdna_coset`](Multicollis-maximalis__12_ecdna_coset.md) & [`06_msms_phys`](Multicollis-maximalis__06_msms_phys.md) | `P-196` (`+RNH` yield-collapse scaling) solves simplex background inflation (`1.544x–2.106x`), but bin-level subtraction adds variance that loses to raw/internal baselines (`B1`, `B3`)—matching [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md)'s lesson against noisy external normalization when unsubtracted tracks already retain higher SNR. | `[VERIFIED]` |
