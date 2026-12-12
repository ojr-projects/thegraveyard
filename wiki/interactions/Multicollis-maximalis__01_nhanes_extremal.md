# Corpse Interaction Profile — `Multicollis-maximalis__01_nhanes_extremal` (`W1-C1-05`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__01_nhanes_extremal/TOMB.md`](../../remnants/Multicollis-maximalis__01_nhanes_extremal/TOMB.md)
- **Parent Status:** `EXCLUDED_PARTIAL_TRACK` (`Multicollis-maximalis` stays active; `VAL_DEV`/`VAULT_FINAL` 100% sealed)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings:**
  - `hr_solver.py` + `eval_harness.py` passed `4/4` deterministic self-tests, recovering **`5/5`** planted extremal graphs and **`ΔC = +0.0448`** synthetic survival gain.
  - On real `DEV` NHANES 1999–2018 (`N = 18,365`, `1,083` all-cause & `387` CVD deaths, `298` eligible cross-organ pairs), outpatient physiology was **near-Gaussian** (`1-factor t-copula` $\hat\nu = 22.79$, `[21.71, 24.05]`): **`0 / 298`** pairs beat strict super-null ($\Delta\chi > +0.08$, half-replicated Holm $p_{0.08} < 0.05$); only `1` chronic pair (`albumin–globulin +0.153`) replicated loosely.
  - Additive clinical baseline `M_base` (`PhenoAge(no-CRP) + frailty`, `C = 0.8742`) beat or tied `+HR_cascade` (`0.8741`, `ΔC = -0.0001`), `+bulk_glasso` (`0.8743`), and `LightGBM-Cox` (`0.8686`); tail $u=0.99$ (`357` deaths) & 5-yr CVD (`0.9173 vs 0.9164`) were equally flat.
- **Salvaged Primitive:** **`PRIM-06`** (`hr_solver.py` survey-weighted empirical variogram $\hat\Gamma$ + `eglearn` + 1-factor $t$-copula super-null + Rao–Wu–Yue PSU bootstrap).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-qec`](weft-qec.md) | **`S01` ICU Acuity Engine:** Outpatient NHANES lacked acute crises ($\hat\nu = 22.79$); acute ICU (`eICU` / local `MIMIC-IV`) has heavy tails, and `weft-qec`'s **`PRIM-03`** distant-witness fixed-width stratification removes global shock / vasopressor collider bias cleanly inside [`S01`](../syntheses/S01_burst_stratified_icu_tail_cascades.md). | `[SYNTHESIS — UNTESTED]` |
| [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | ICU lab normal-carry-forward imputation / limit-of-detection shifts require `PRIM-13` (`2.6% vs 89%` asymmetric floor null) inside `S01`; `PRIM-12` (`go1.24`) accelerates PSU/hospital bootstraps `~10×`. | `[SYNTHESIS — UNTESTED]` |
| [`chromatin-repair`](chromatin-repair.md) | Patient/hospital readmission clustering in ICU trajectories obeys `PRIM-05` donor-level `N_eff` monitoring. | `[SYNTHESIS — UNTESTED]` |
| [`weft-hillclimb triage`](weft-hillclimb__triage_graveyard.md) | `XH4` warns against cloud LLMs on `MIMIC-IV` and admission-collider (`s ≈ 1`) Berkson bias in `S01`. | `[VERIFIED]` |
