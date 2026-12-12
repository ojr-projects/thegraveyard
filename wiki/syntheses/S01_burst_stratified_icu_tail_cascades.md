# Synthesis S01 — Acuity-Stratified Extremal Tail Cascades in Acute ICU Data (`[SYNTHESIS — UNTESTED]`)

> **Status:** `[SYNTHESIS — UNTESTED]` — Cross-tomb recombination combining verified components from `Multicollis-maximalis__01_nhanes_extremal`, `weft-qec`, `Multicollis-maximalis__07_twinpeaks`, and `chromatin-repair`.

---

## 1. The Idea & Why Individual Tracks Failed

- **What died independently (`[VERIFIED]`):**
  1. [`01_nhanes_extremal`](../interactions/Multicollis-maximalis__01_nhanes_extremal.md) built a calibrated Hüsler–Reiss extremal graph solver (`hr_solver.py`: `5/5` planted synthetic recovery, `ΔC = +0.0448`, `4/4` deterministic self-tests, Rao–Wu–Yue bootstrap), **but died on outpatient NHANES because general-population adults are near-Gaussian** ($\hat\nu = 22.79$, `0 / 298` replicated cross-organ edges, `M_base` mortality `C = 0.8742` vs `+HR = 0.8741`).
  2. [`weft-qec`](../interactions/weft-qec.md) solved **collider-free fixed-width distant-witness stratification** (`CANONICAL_ACT_EDGES`) + **Schur-complement profile LRT** (`0 / 2,000` `d7/d5`, `0 / 6,180` local DEM, `0 / 2,000` `Sycamore` vs `197 / 2,000` naive `Arms`), **but ran out of exogenous bursts** on Willow (`0` `>2×` median shots).
  3. [`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md) exposed **`test1c_asymmetric_floor_null`** (`51` false positives when censoring jumps `2.6% → 89%`, [`Law L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md)), while `weft-hillclimb triage` (`XH4`) flagged outpatient/ICD Berkson colliders + `MIMIC-IV` cloud-LLM rules.
- **Recombination Hypothesis (`[SYNTHESIS — UNTESTED]`):**
  Acute ICU multi-organ decompensation (`eICU` open credentialed, or **strictly local/on-prem** `MIMIC-IV` without cloud LLMs) actually exhibits heavy-tailed cascades ($\nu \ll 22$), *provided* global illness severity / vasopressor bursts are conditioned out without collider bias!

---

## 2. Exact Architecture of the Recombined Pipeline (`[SYNTHESIS — UNTESTED]`)

```
Longitudinal ICU organ trajectories (eICU / local MIMIC-IV)
  ├─▶ Stratify on DISTANT-WITNESS fixed-width physiological acuity strata (`weft-qec` PRIM-03)
  │     (e.g., admission GCS/age/non-target vitals 6h PRIOR to target organ pair — zero collider overlap)
  ├─▶ Enforce Asymmetric Floor/Ceiling Assay Audit (`07_twinpeaks` PRIM-13)
  │     (verify lab detection limits / imputed normal-fill rates match within +/-10% across strata)
  ├─▶ Run Weighted Hüsler–Reiss `eglearn` + 1-Factor t-Copula Super-Null (`01_nhanes_extremal` PRIM-06)
  │     (inside each acuity stratum; test global 1-factor Nu < 8 before testing edge-specific Δχ > +0.08)
  └─▶ Patient/Hospital-Blocked `N_eff` & Schur Profile LRT (`chromatin-repair` PRIM-05 + `weft-qec`)
        (prevent recurrent septic readmissions or hospital batch skew from inflating tails)
```

---

## 3. Adversarial Nulls & Kill Criteria (Must Pass Before Touching Holdout)

1. **Blocked Hospital / Patient Split:** Block strictly by `hospital_id` / `patient_id` (`4/3/3` equivalent, `EVAL_HARNESS` line-1 vault lock).
2. **Global Shock Parity Check:** If within-stratum fitted 1-factor $t$-copula has $\hat\nu > 15$ (near-Gaussian) OR a single 1-factor shock explains $> 90\%$ of cross-organ co-exceedance (replicated across halves `0 / P` pairs like NHANES), **FAST KILL**.
3. **Asymmetric Missingness / Imputation Null:** Replace `89%` of one lab panel with normal-value carry-forward imputation and confirm **`0` BH false positives** (catching the `07_twinpeaks` `51`-FP trap).
4. **Go Engine (`PRIM-12`):** Prototype extremal variogram + hospital-block bootstrap in Go (`go1.24`) for `~10×` iteration speed.
