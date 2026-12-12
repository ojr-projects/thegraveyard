# Kill Report (`KILL_REPORT.md`) — `01_nhanes_extremal` (`W1-C1-05`)

> **Verdict:** **`DROPPED` (`v0.1` Falsification Gate — Clean Dual-Arm Failure on `DEV`)**
> **Date:** `2026-12-06`
> **Held-Out Vault Status:** **`SEALED UNTOUCHED`** (`VAL_DEV` and `VAULT_FINAL` were never parsed or inspected; enforced at line 1 of `scripts/data_loader.py` and verified by `eval_harness.py --self-test`).
> **Internal Code & Data Integrity Review:** **`CLEAN`** (independent clean-context audit confirmed zero bugs, sign errors, unit mismatches, or CV/vault leakage).

---

## 1. Optimization Target & Pre-Registered `v0.1` Gate

- **Target:** Test whether Hüsler–Reiss extremal graphical models (`eglearn`) on 27 polarity-aligned outpatient clinical laboratory biomarkers in NHANES (1999–2018) reveal genuine cross-organ tail-failure cascades beyond a fitted 1-factor $t$-copula null, and whether an extremal cascade risk score improves 5-year all-cause or CVD mortality discrimination over `Age + Sex + D_M + PhenoAge(no-CRP) + K_u + frailty_index + frailty_count` (`M_base`).
- **Pre-Flight Locks:**
  - `splits/SPLIT_PROTOCOL.md` (`sha256: 0ecbd77f2c7f3172c16ea4cce844349fb258cdb837024d20225a5dc400d1cedc`): `4 / 3 / 3` cycle-blocked split (`DEV`: `1999-2000, 2005-2006, 2009-2010, 2013-2014`).
  - `splits/SHA256SUMS` (`sha256: f199b77b2cf423e02b59439fbaf084485af2c1bb5872158f472b8b8b842a67a3`): 137 raw `.xpt` + `.dat` files (`280.58 MB`) checksummed.
  - `scripts/eval_harness.py` (`v0.1.0`, `sha256: 34055695ce467cb78614a4e9e1db8256a552bd70de2d7500bbfb9f99c2d354fd`): passed all 4 deterministic oracle-fail & positive-control checks (`--self-test`) prior to running on `DEV`.

---

## 2. Empirical `DEV` Results (`N = 18,365` Complete-Case Adults, `1,083` 5-Yr Deaths, `387` CVD Deaths)

### Arm 1 — Tail-Emergence vs. Fitted 1-Factor $t$-Copula Null (`FAIL`)
- **Global bulk tail heaviness:** Fitted 1-factor $t$-copula degrees of freedom $\hat\nu = 22.79$ (`95% CI [21.71, 24.05]`; `H1 = 23.31`, `H2 = 22.31`), showing near-Gaussian global tail behavior in general-population adults.
- **Eligible cross-organ pairs:** `298 / 351` (excluding `46` same-organ pairs, `3` hemolysis `K/LDH/AST`, `3` concentration `BUN/albumin/Hgb`, and `1` `albumin–calcium_lo` binding pair).
- **Gate metric ($B = 1,000$ Rao–Wu–Yue PSU bootstraps, within-cycle $\times$ age-band rank transform, $u = 0.98$):**
  - Replicated strict Holm super-null bound ($\Delta\chi > +0.08$, $\text{Holm } p_{0.08} < 0.05$ in both `DEV_HALF_1` and `DEV_HALF_2`): **`0 / 298` pairs** (`DEV=0`, `H1=0`, `H2=0`; gate required $\ge 3$).
  - Under the relaxed metric ($\Delta\chi \ge +0.08$ & $\text{Holm } p_0 < 0.05$), `7` pairs cleared on pooled `DEV`—led by `albumin–globulin` ($\Delta\chi = +0.153$, `H1 +0.162`, `H2 +0.148`), `glucose–sodium_lo` ($+0.132$), `hba1c–sodium_lo` ($+0.101$), `uacr–glucose` ($+0.097$), `uacr–hba1c` ($+0.092$), `ast–globulin` ($+0.092$), and `ggt–globulin` ($+0.091$)—and only **`1` pair** (`albumin–globulin`) replicated across both train halves.

### Arm 2 — 5-Year Mortality Discrimination Under 4-Fold Cycle-Blocked CV (`FAIL`)

| Model | Overall $C$ (`95% CI`) | Overall $\Delta C$ vs `M_base` | Tail $u=0.99$ $C$ (`N=3,065, 357 deaths`) | Tail $\Delta C$ vs `M_base` |
|---|---|---|---|---|
| `Age_Sex` | `0.8280` (`[0.8102, 0.8438]`) | `-0.0461` | `0.8101` (`[0.7865, 0.8327]`) | `-0.0446` |
| `PhenoAge_noCRP` | `0.8579` (`[0.8397, 0.8737]`) | `-0.0163` | `0.8346` (`[0.8086, 0.8625]`) | `-0.0200` |
| `M_base` *(incumbent)* | `0.8742` (`[0.8600, 0.8885]`) | `0.0000` | `0.8547` (`[0.8315, 0.8814]`) | `0.0000` |
| `M_base + bulk_glasso` | `0.8743` (`[0.8604, 0.8884]`) | `+0.0001` (`[-0.0017, +0.0018]`) | `0.8559` (`[0.8325, 0.8815]`) | `+0.0012` (`[-0.0010, +0.0033]`) |
| **`M_base + HR_cascade`** | **`0.8741`** (`[0.8599, 0.8884]`) | **`-0.0001`** (`[-0.0007, +0.0006]`) | **`0.8545`** (`[0.8315, 0.8814]`) | **`-0.0002`** (`[-0.0011, +0.0009]`) |
| `LightGBM_Cox` *(black-box)* | `0.8686` (`[0.8518, 0.8847]`) | `-0.0056` (`[-0.0119, +0.0010]`) | `0.8563` (`[0.8272, 0.8861]`) | `+0.0016` (`[-0.0112, +0.0144]`) |

- Secondary 5-year CVD mortality (`387` deaths): `M_base C = 0.9173` vs `M_base + HR_cascade C = 0.9164` ($\Delta C = -0.0009$, `95% CI [-0.0016, -0.0003]`).

---

## 3. Root-Cause Post-Mortem

1. **Biological/Clinical Reality in Ambulatory NHANES:** Outpatient survey participants rarely experience acute simultaneous multi-organ failure cascades. The joint 27-biomarker tail distribution is near-Gaussian ($\hat\nu = 22.79$), and the few cross-organ tail couplings that appear reflect well-known chronic outpatient physiology (liver/chronic-inflammation `albumin–globulin`, osmotic hyponatremia `glucose–sodium_lo`, and diabetic nephropathy `uacr–hba1c`).
2. **Predictive Saturation Confirmed by `LightGBM-Cox`:** `M_base` (`Age + Sex + D_M + PhenoAge(no-CRP) + K_u + frailty`) already achieves $C = 0.8742$ overall ($0.9173$ for CVD mortality). Crucially, even an unconstrained nonlinear `LightGBM-Cox` benchmark given all 27 raw labs, within-cell ranks, and top 30 pairwise tail interactions fails to beat `M_base` overall (`-0.0056`) or significantly in the $u=0.99$ high-risk tail (`+0.0016`, $p = 0.42$). There is no meaningful uncaptured pairwise tail-interaction mortality signal left in ambulatory NHANES labs above additive clinical baselines.
3. **Methodological Takeaway:** Our Hüsler–Reiss (`eglearn`) + 1-factor $t$-copula + Rao–Wu–Yue PSU-bootstrap framework worked cleanly on planted extremal graphs (`5/5` recovery, $\Delta C = +0.0448$ on synthetic data), validating Fable's `v0.1` falsification design. If Hüsler–Reiss clinical failure cascades are ever revisited, they belong in **acute ICU / inpatient longitudinal labs** (e.g., MIMIC-IV / eICU short-horizon organ decompensation), not cross-sectional outpatient NHANES surveys.
