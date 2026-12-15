# Corpse Interaction Profile — `Multicollis-maximalis__idv2_01_hdx_ex2` (`IDV2-01_HDX_EX2`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__idv2_01_hdx_ex2/TOMB.md`](../../remnants/Multicollis-maximalis__idv2_01_hdx_ex2/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`32 KB` track dir / `HEAD 33b29a6`, `PRE_EXEC_KILL` Phase 0)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Confirmed:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L08`](../MEDITATIONS.md).
- **Exact Findings (`0` outcomes touched, `0` vault splits created, `Zenodo 15426072` never downloaded, `2026-12-15`):**
  - **2026 Incumbent Crowding & `Start2Fold` Saturation (`L04`):** `LMEFold (2026)` hits `Start2Fold` ROC AUC **`0.831`** from pLM embeddings alone vs our `v2` pilot `0.7507` (`BV 0.7414`); `Kan et al.` (Merck, *bioRxiv* Dec 2, 2026) already built a physics-informed GNN (`r = 0.437 ± 0.250` on `16` HDX-NMR anchors vs `BV 0.320`) and explicitly marked peptide EX2 deconvolution as next work with proprietary back-exchange controls; `Streit / Lindorff-Larsen` (`HXEnsemble`, *bioRxiv* Nov 23, 2026) raised the physical forward floor to `M14 + PF_DH + 3ALA k_int + n-skip=2` alongside `PFNet` (*Nat. Commun.* 2026), `AIMS-Fold` (May 2026), and `MInt-HDX` (Jul 2026).
  - **Secondary Meta-Dataset Confounders (`L03`) & Small-$N$ Ceiling (`L05`):** `Wang et al. (*JCTC* 2025)` (`Zenodo 15426072`) mixes real `RFU` with flat guessed `F = 0.7` back-exchange imputation (vs `10%–55%` true peptide range in `Masson 2019` and `6.5%–9.0%` NIST 15-lab interlab SD in `Hudgens 2019`), pools `pH 6–8` (`100×` $k_{\text{int}}$ shift) into 3 coarse time clusters, and sets `n-skip=1` instead of `2`. Meanwhile public `ln PF` ground truth has only `16` HDX-NMR anchors, and `25` paired complexes compress to `~6` per `VAL_DEV`/`VAULT_FINAL` fold while risking `L08` `ΔSASA` triviality from solved holo PDBs (`NO_VIABLE_SPINOFF`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld377_hiphop_moa_sim`](Multicollis-maximalis__cld377_hiphop_moa_sim.md) & [`cld571_crossnobis_gi`](Multicollis-maximalis__cld571_crossnobis_gi.md) | Clean Phase-0 Post-Harvest Sense-Check discipline: reading `Wang et al. (2025)` Methods + 2026 preprints (`Kan`, `Streit`, `LMEFold`, `PFNet`) prevented spending compute on a crowded, `F=0.7`-confounded target (`L03`/`L04`). | `[VERIFIED]` |
| [`cld670_yeast_complex_strain`](Multicollis-maximalis__cld670_yeast_complex_strain.md) & [`syn118_psi_knockrbp_apa`](Multicollis-maximalis__syn118_psi_knockrbp_apa.md) | All three expose small-$N$ public ceiling cliffs at Phase 0 (`16` NMR anchors / `25` apo-holo complexes → `~6`/fold; `4,554/4,699` `$n_k=1$` KOs; `0` K562/HepG2 `PUS`-KD overlaps) under [`L05`](../laws/L05_power_and_effective_n_collapse.md). | `[VERIFIED]` |
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) (`v2` Card-Polish Illusion) | `IDV2-01` ranked `#1` (`Mean=3.50`, score `89`) in `v2` ideation, yet `0`-outcome field audit killed it immediately—confirming ideation rubric polish does not shield against recent scoops or hidden Methods confounders (`F=0.7`, `pH 6–8`). | `[VERIFIED]` |
