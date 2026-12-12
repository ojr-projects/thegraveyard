# TOMB — `Multicollis-maximalis` / `09_scalefree_me` (`SCALEFREE_MARGINAL_EPI` `v0.05`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `f56bf13b1b052cab6530fbd91b54c682af496a39`) |
| **Source Subpath** | `workspaces/09_scalefree_me/` (`v0.05`, pure Go `go_probe/`) |
| **Kill Date** | `2026-12-12` (`Kill 1` triggered post-audit at `v0.05`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DEV` only; clean fast-kill on `Bloom 2015`) |
| **Vault / Split Status** | **`VAL_DEV` (`1,109` segregants / `295` tetrads) & `VAULT_FINAL` (`1,171` segregants / `315` tetrads) = 100% SEALED UNTOUCHED** (`TestVaultIsolation` passed; `split_assignments.tsv` SHA256 `8ae5e8f3...`) |
| **Source Footprint** | `364,640` bytes (~`356 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__09_scalefree_me/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Test whether unknown monotone measurement curvature creates false-positive **marginal epistasis** (variance-QTL / GxE-style screening across polygenic risk score `GxPRS`, `FAME`, `Brown–Forsythe`, and `DGLM`) in QTL cohorts, and compare **inverse-transformation** monotone models (`Rank-INT`, `Box-Cox`, joint I-spline `ScaleFree-InvTrans`) against **forward single-index** `ScaleFree-ForwardSIM`.

### Methods & 3-Way Kill Criteria (`KILL_REPORT.md`)
1. **Comparators:** `Raw-OLS`, `Raw-BF`, `RankINT-{GxPRS, FAME, BF, DGLM}`, `BoxCox-{GxPRS, BF}`, `ScaleFree-InvTrans-{GxPRS, FAME, BF}` (`SplineBasis` Cox–de Boor cubic B-splines + 8-point Gauss–Legendre integrated I-splines), and `ScaleFree-ForwardSIM`.
2. **Pre-Registered Kill Gates:**
   - **Kill 1 (`RankINT` No Real Mirage):** `< 15%` FWER on additive nulls OR `< 20%` mirage fraction among real `DEV` calls.
   - **Kill 2 (`Box-Cox` Saturation):** `Box-Cox` matches `ScaleFree-ME` within `<= 2%` FWER on all nulls AND `<= 0.005` on hub precision / `Δρ` / `ΔR²`.
   - **Kill 3 (`L07` Zero Surviving Biology):** `< 5` surviving hubs across 20 traits OR fails to beat both `RankINT` and `BoxCox` on held-out precision / `Δρ`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Cohort:** `Bloom et al. 2015` *S. cerevisiae* BY×RM cross (`cross.RData`, `tetrad.chart`, `phenotypes.RData`, `pheno_raw.RData`, `genotypes.RData`): `1,171` meiosis tetrads (`4,390` segregants, `28,220` raw markers, `20` quantitative colony-size ratio traits).
- **Split Rule:** Immutable salt `"Multicollis-maximalis:09_scalefree_me:v1:"` hashed by tetrad `family_id % 4`: `DEV = 561` tetrads (`2,110` segregants), `VAL_DEV = 295` (`1,109`), `VAULT_FINAL = 315` (`1,171`), `0` shared tetrads.
- **LD Pruning & Power (`DATA_QC.md`):** `|r| <= 0.80` → `M_pruned = 435` tag markers across 16 chromosomes; Bonferroni $\alpha = 0.05 / 435 = 1.149e-04$ ($z = 3.86$) → `MDE_80%` partial $R^2 = 0.0104$ (`1.04%`).
- **Trait Shape Profile:** `0 / 20` traits flagged for `> 2%` exact-value ties (`max |skew| = 1.562`, `OOF_Add_R2 = 0.0472..0.5450`).

---

## 4. Decompression Blueprint & Critical Non-Obvious Traps

- **Pure-Go Architecture (`go_probe/`):** `main.go`, `data.go`, `dataqc.go`, `linalg.go`, `prs.go`, `transforms.go` (clamped cubic B/I-splines with exact `colNorms = Order / span`), `benchmark.go`, `benchmark_out.go`, `probe_test.go` (`2376.23 s`, `GOMAXPROCS=3`).
- **CRITICAL DISCOVERY — Inverse vs. Forward Post-Link Noise Boundary (`P-02` Foundation):**
  - On `Null_InvLink` (noise inside link), `RankINT-GxPRS` (`0.043`) and `ScaleFree-InvTrans-GxPRS` (`0.043`) calibrate well while `Raw-OLS` inflates (`0.268`).
  - On **`Null_FwdLink` ($y = \exp(0.8 \eta) + \varepsilon$, noise added *after* convex link):** **EVERY inverse transformation collapses** (`Raw-OLS 0.410`, `RankINT-GxPRS 0.330`, `BoxCox-GxPRS 0.360`, `ScaleFree-InvTrans-GxPRS 0.352`), because homoscedastic variance lives in $y - g(\eta)$, not $h(y) - \eta$ — **ONLY `ScaleFree-ForwardSIM` holds calibration (`0.025`, `MajFP = 0.000`)!**
- **Family-Blocking Trap (`FAME`):** Unclustered `FAME` inflated FWER (`0.087–0.125`) across all null regimes under tetrad relatedness, whereas tetrad-clustered `GxPRS` Wald stayed at `0.035–0.043` (`Null_Linear`/`Null_InvLink`).

---

## 5. Verified Quantitative Results & Audit Ledger (`V005_SUMMARY.md`)

- **Real `DEV` Mirages (`20` Traits × `435` Markers):**
  - `Raw-OLS` (`155` hits, `37.4%` mirage) & `Raw-BF` (`273`, `57.1%`) fail badly.
  - Because Bloom 2015 traits lack floors (`0/20` flags) and have modest skew (`<= 1.56`), **`Rank-INT` removes nearly every mirage** (`RankINT-GxPRS` `64` hits, only **`1.6%` (`1/64`)** mirage vs `ScaleFree-InvTrans` `71`; `RankINT-FAME` `3.3%`, `RankINT-BF` `3.8%`) → **Triggered `Kill 1 (< 20%)`**.
- **Held-Out 5-Fold Tetrad-Blocked CV (`k = 3` Hubs):** **All 4 methods degraded OOF prediction below additive!**
  - `ScaleFree-InvTrans-GxPRS`: `Δρ = -0.00484 [-0.00629, -0.00336]`, `ΔR² = -0.00069 [-0.00263, +0.00133]`
  - `RankINT-GxPRS`: `Δρ = -0.00559`, `ΔR² = -0.00190`; `BoxCox-GxPRS`: `Δρ = -0.00573`; `ScaleFree-ForwardSIM`: `Δρ = -0.00882`, `ΔR² = -0.01165`
- **Half-Split Replication:** `Top-3` hubs (`60`): `BoxCox-GxPRS` `21.7%` ME repl / `16.7%` trans-pair PPV vs `ScaleFree-InvTrans` `21.7%` / `13.3%` and `RankINT` `20.0%` / `13.3%`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Cause:** Continuous yeast colony-size QTL traits without floor/ceiling censoring or severe post-link convexity do not sit in Regime-4; `Rank-INT` (+ tetrad clustering) already solves scale mirages, while marginal epistasis itself yields negative OOF `Δρ`.
- **High-Value Salvage:** Exact **Pre-Link vs Post-Link Noise Boundary** proving `ScaleFree-ForwardSIM` (`0.025`) beats all inverse transforms (`0.330–0.360`) on `Null_FwdLink` → directly carried into `10_scalefree_sga` and formalized in `docs/triage/PRIMITIVES_REGISTRY.md` (`P-02`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen on continuous uncensored QTL traits (`|skew| <= 1.6`, `0%` floors). Only deploy forward `SIM` (`P-02` **`WLS-ForwardSIM`**, `PRIM-17`) on domains with confirmed sharp post-link additive noise (`τ >> 0`) or heavy LOD/zero floors (`π_floor >= 15–30%`), always keeping cluster-blocked inference (`FAME` banned without cluster SEs).
