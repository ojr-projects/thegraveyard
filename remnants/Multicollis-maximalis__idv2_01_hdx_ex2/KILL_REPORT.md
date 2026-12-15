# Kill Report (`idv2_01_hdx_ex2`)

- **Track:** `idv2_01_hdx_ex2` (`IDV2-01_HDX_EX2`) — EX2-Deconvolved Conformational Opening & Allosteric Protection in Peptide HDX-MS
- **Lead Brief:** [`docs/triage/ideation_v2_leads/IDV2-01_HDX_EX2.md`](../../docs/triage/ideation_v2_leads/IDV2-01_HDX_EX2.md)
- **Final Status:** **`DROPPED` (Phase 0 Post-Harvest Field Sense-Check Fast-Kill)**
- **Kill Date:** `2026-12-15` (O.J.R. approved)
- **Vault & Outcome Exposure:** **`0` outcomes touched; `0` vault splits created (`Zenodo 15426072` never downloaded; `DEV` / `VAL_DEV` / `VAULT_FINAL` never instantiated)**
- **Primitives Built / Counter:** `0` (`NOVEL_METHOD_COUNTER` unchanged)

---

## 1. Kill Anatomy (Why Fast-Killed at Phase 0)

1. **Acute Scoop-Race Risk & Crowded Nov–Dec 2026 Incumbent Field:**
   - **Kan et al. (Merck & Co., *bioRxiv* Dec 2, 2026, `10.64898/2026.12.01.770242`)** already built a physics-informed multi-relational GNN (`BV` + chemistry + geometry) evaluated on `16` continuous HDX-NMR anchors (`r = 0.437 ± 0.250` vs `BV r = 0.320`, `Δr = +0.117`), showed `3,590` intact `mHDX-MS` domains fail at residue level (`r = 0.049`), and **explicitly identified overlapping peptide-level HDX-MS supervision via deconvolution/EX2 as their immediate next frontier**—backed by proprietary pharma internal HDX-MS datasets with real back-exchange controls.
   - **Streit, Lindorff-Larsen et al. (*bioRxiv* Nov 23, 2026, `HXEnsemble`)** simultaneously raised the physics forward-model bar to `M14` open-state filters + Debye–Hückel electrostatics (`PF_DH`) + `3ALA` `k_int` + `n-skip=2` integrated with MD and `BioEmu` (*Science* 2025) ensembles, while **Glasgow Lab (`PFNet`, *Nat. Commun.* 2026)**, **Protai (`AIMS-Fold`, *arXiv* May 2026)**, and **Lowe et al. (`MInt-HDX`, *bioRxiv* Jul 2026)** already occupy peptide→`ΔG_op` deconvolution and HDX-guided pose selection.
2. **`Start2Fold` Pillar Non-Competitive:**
   - **LMEFold (2026)** already achieves `Start2Fold` ROC AUC = **`0.831`** from sequence pLM embeddings alone, well above our `v2` pilot (`0.7507` vs `BV 0.7414`). `Pancsa et al. (*NAR* 2016, PMC4702845)` also confirm `Start2Fold` categories use heterogeneous per-paper thresholds (`~5–15%` early folding) that are not quantitatively comparable across proteins.
3. **Severe Methods & Normalization Confounders in `Zenodo 15426072`:**
   - `Wang et al. (*JCTC* 2025, PMC12288001)` Methods show `Zenodo 15426072` mixes true literature `RFU` with raw uptake normalized by a flat guessed back-exchange constant `F = 0.7` (versus `10%–55%` true peptide variation in `Masson et al. *Nat. Methods* 2019` and a `6.5%–9.0%` 15-lab NISTmAb cross-lab floor in `Hudgens et al. *Anal. Chem.* 2019`), pools `pH 6–8` (`100×` `k_int` shift) into 3 coarse time clusters, and skips only 1 N-terminal residue (`n-skip=1` vs `2`).
4. **Small-$N$ Public Data Ceiling & `ΔRFU` Circularity:**
   - Public continuous `ln PF` ground truth has only `16` HDX-NMR anchors (`±0.250` per-protein SD in `Kan 2026`), and `Zenodo 15426072` has only `25` paired apo/complex UniProts (`~6` per `VAL_DEV`/`VAULT_FINAL` fold) where predicting `ΔRFU` from a known holo complex PDB risks `L08` `ΔSASA` triviality. Even full success under a sharpened EX2 pivot faces high scoop risk with a capped methods-note upside.

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Vault Hygiene Disclosure:** **`0%` `DEV` exposure.** `Zenodo 15426072` outcome tables were never downloaded, and no `DEV` / `VAL_DEV` / `VAULT_FINAL` split was instantiated.
- **On `hdx_ex2_zenodo15426072_start2fold`:** **`NO_VIABLE_SPINOFF`** for *de novo* static-structure `RFU` / `ln PF` / `Start2Fold` prediction given mixed `F = 0.7` back-exchange imputation, `pH 6–8` pooling, `N=16` NMR / `N=25` complex small-$N$ ceilings, and rapid Merck/Glasgow/Lindorff-Larsen saturation.
- **On `ferrari2026_mhdx_ms_energy_landscapes` (`Zenodo 14983480`, `5,778` domains — Informational Note Only):** Although intact `mHDX-MS` cannot supervise residue-level `ln PF` (`Kan 2026 r = 0.049` permutation degeneracy), whole-domain opening-energy distribution properties (such as cooperativity breadth / subglobal unfolding gap across matched domain folds) remain distinct from static residue-level `ln PF` prediction; not recommended for launch without first reading the full text of `Ferrari et al. (Nature 2026)`.
