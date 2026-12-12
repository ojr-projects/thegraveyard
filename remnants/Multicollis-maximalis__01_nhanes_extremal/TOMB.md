# TOMB — `Multicollis-maximalis` / `01_nhanes_extremal` (`W1-C1-05`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `6d5bca559a8bd2081b68b0e77f37ef8b610f5d50`) |
| **Source Subpath** | `workspaces/01_nhanes_extremal/` |
| **Kill Date** | `2026-12-06` (`v0.1` clean dual-arm falsification kill) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DEV` only; `CLEAN` internal integrity audit) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNTOUCHED** (`splits/SPLIT_PROTOCOL.md` SHA256 `0ecbd77f...`, `4 / 3 / 3` cycle-blocked split; `eval_harness.py` line-1 guard) |
| **Source Footprint** | `451,051` bytes (~440 KB; raw NHANES `.xpt/.dat` `280.58 MB` excluded) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__01_nhanes_extremal/TOMB.md` + `KILL_REPORT.md` (~13 KB) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Test whether Hüsler–Reiss extremal graphical models (`eglearn`, Engelke & Hitz 2020; Engelke, Lalancette & Volgushev 2022) across `27` polarity-aligned outpatient NHANES clinical biomarkers reveal cross-organ tail-failure cascades beyond a fitted 1-factor $t$-copula null, and improve 5-year all-cause or CVD mortality discrimination over additive clinical baselines (`M_base`).

### Formal Math (`scripts/hr_solver.py`)
1. **Weighted Empirical Extremal Variogram $\hat\Gamma$:** Convert survey-weighted margins to standard exponential $L_{ij} = -\log(1 - \hat U_{ij})$ inside each root exceedance set $I_k = \{i : U_{ik} > u_{\text{fit}}\}$ ($u_{\text{fit}} = 0.98$), compute weighted covariance $C^{(k)}$ and variogram $\Gamma^{(k)}_{jl} = C^{(k)}_{jj} + C^{(k)}_{ll} - 2 C^{(k)}_{jl}$, and average across roots to obtain $\hat\Gamma \in \mathbb{R}^{p \times p}$.
2. **Conditional Root Precision (`eglearn`):** Build conditional covariance $\Sigma^{(k)}_{jl} = \frac{1}{2}(\hat\Gamma_{jk} + \hat\Gamma_{lk} - \hat\Gamma_{jl})$, solve EBIC-tuned $L_1$ `graphical_lasso` per root, and take majority-root consensus edges.
3. **1-Factor $t$-Copula Super-Null & Rao–Wu–Yue PSU Bootstrap:** Estimate global $\hat\nu$ via MLE; test cross-organ upper-tail dependence excess $\Delta\chi > +0.08$ ($\text{Holm } p_{0.08} < 0.05$) replicated across `DEV_HALF_1` and `DEV_HALF_2` (`>= 3 / 298` pairs required).
4. **Survival Discrimination (`M_base`):** `Age + Sex + D_M + PhenoAge(no-CRP) + K_u + frailty_index + frailty_count`, compared against `M_base + HR_cascade`, `M_base + bulk_glasso`, and `LightGBM-Cox` under 4-fold cycle-blocked CV.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **NHANES 1999–2018 (`137` `.xpt` + `.dat` files, `280.58 MB`, `splits/SHA256SUMS` `f199b77b...`):** `N = 18,365` complete-case `DEV` adults (`1,083` 5-yr all-cause deaths, `387` CVD deaths).
- **4 / 3 / 3 Cycle-Blocked Split:** `DEV` = `1999–2000, 2005–2006, 2009–2010, 2013–2014`; `VAL_DEV` & `VAULT_FINAL` sealed.
- **Eligible Pairs:** `298 / 351` cross-organ pairs (excluding `46` same-organ, `3` hemolysis `K/LDH/AST`, `3` concentration `BUN/albumin/Hgb`, and `1` `albumin–calcium_lo` binding pair).

---

## 4. Decompression Blueprint & Non-Obvious Traps

- **Module Map:** `scripts/data_loader.py` (first-line cycle vault guard), `scripts/hr_solver.py`, `scripts/eval_harness.py` (`--self-test` verified `4/4` deterministic oracle/positive controls; recovered `5/5` planted extremal graphs & `ΔC = +0.0448` on synthetic data!), `scripts/run_v01_gate.py`.
- **TRAP 1 — Outpatient Cross-Sectional Gaussianity:** Ambulatory survey participants rarely undergo simultaneous acute multi-organ failure; fitted 1-factor $t$-copula $\hat\nu = 22.79$ (`[21.71, 24.05]`) is near-Gaussian.
- **TRAP 2 — Chronic Outpatient Pair Confounders:** Relaxed hits reflect well-known chronic outpatient ratios (`albumin–globulin +0.153`, `glucose–sodium_lo +0.132`, `uacr–glucose +0.097`) already captured by `M_base`.

---

## 5. Verified Quantitative Results & Audit Ledger

- **Arm 1 (`u = 0.98`):** $\hat\nu = 22.79$ (`H1=23.31`, `H2=22.31`). Replicated strict super-null ($\Delta\chi > +0.08$, $\text{Holm } p_{0.08} < 0.05$ in both halves): **`0 / 298`** (`7` relaxed pooled, `1` `albumin–globulin` half-replicated).
- **Arm 2 (5-Yr Mortality CV):** `M_base C = 0.8742 [0.8600, 0.8885]` vs `M_base + HR_cascade = 0.8741` ($\Delta C = -0.0001 [-0.0007, +0.0006]$), `M_base + bulk_glasso = 0.8743` (`+0.0001`), `LightGBM-Cox = 0.8686` (`-0.0056`). Tail $u=0.99$ (`N=3,065`, `357` deaths): `M_base = 0.8547`, `+HR_cascade = 0.8545` (`-0.0002`), `LightGBM-Cox = 0.8563` (`+0.0016`, $p=0.42$). 5-yr CVD (`387` deaths): `M_base = 0.9173` vs `+HR_cascade = 0.9164` ($\Delta C = -0.0009 [-0.0016, -0.0003]$).

---

## 6. Post-Mortem & Reusable Salvage

- **Root Cause:** Outpatient general-population surveys lack acute multi-organ tail-cascade biology, and additive clinical indices (`PhenoAge` + `frailty`) already saturate mortality discrimination (`LightGBM-Cox` cannot beat `M_base`).
- **Salvage:** `scripts/hr_solver.py` (survey-weighted empirical variogram $\hat\Gamma$ + `eglearn` + 1-factor $t$-copula + Rao–Wu–Yue PSU bootstrap, `5/5` synthetic recovery).

---

## 7. Resurrection Conditions & First Steps

Reopen **only on acute ICU / inpatient longitudinal labs** (e.g., `eICU` or `MIMIC-IV` short-horizon multi-organ decompensation — note MIMIC-IV forbids cloud LLMs, so run strictly locally/on-prem) combined with `weft-qec`-style fixed-width burst/acuity stratification (`S01`).
