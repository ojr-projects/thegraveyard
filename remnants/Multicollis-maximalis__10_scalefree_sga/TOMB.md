# TOMB — `Multicollis-maximalis` / `10_scalefree_sga` (`SCALEFREE_SGA` `v0.05`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `f56bf13b1b052cab6530fbd91b54c682af496a39`) |
| **Source Subpath** | `workspaces/10_scalefree_sga/` (`v0.05`, pure Go `go_probe/`) |
| **Kill Date** | `2026-12-12` (`K1` + `K2` failed at `v0.05`; Phase-1 math promoted to `METHODS_NOTE_ONLY` / `P-02`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DEV × DEV` only; clean empirical falsification while `Part A` synthetic theory passed calibration) |
| **Vault / Split Status** | **`VAL_DEV` (`1,339` ORFs) & `VAULT_FINAL` (`1,307` ORFs) = 100% SEALED UNTOUCHED** (`TestVaultIsolation` + `7` unit tests passed `0.354 s`; `split_assignments.tsv` SHA256 `8f94d2da...`) |
| **Source Footprint** | `315,303` bytes (~`308 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__10_scalefree_sga/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise & Primitive `P-02` (`Theorem G7c`)
Test whether pairwise double-mutant genetic interactions ($\varepsilon_{ij}$) in `Costanzo 2016/2021` yeast SGA screens are distorted by a saturating / floor-censored forward single-index link $y = \max(L, g(\eta + \varepsilon_b) + \varepsilon_t)$ (`Regime 4`), solved via:
1. **Two-Component Neyman-Orthogonal `WLS-ForwardSIM`:** Estimates monotone spline $g(\eta)$ (`SplineBasis` normalized by `colNorms = Order/span`) jointly with heteroscedastic weights separating biological strain variance $\sigma_b^2$ from technical measurement noise $\sigma_t^2$, plus Neyman orthogonalization against $J_\alpha$ / ridge / 3-way MAF wedges (`Theorem G7c`).
2. **De la Peña Self-Normalized $E_{\text{SN}}$ `e-HMP + e-BH`:** Aggregated gene-level hub test replacing classical sub-uniform `HMP` (`VW-HMP`, `ACAT-O`, `Hotelling T²`) at $L, M \ge 10^3$.

### Kill Gates (`KILL_REPORT.md`)
- **`K1` (`ExE` RMSE):** `>= 5.0%` RMSE cut over floor-clipped `max(0, f_i f_j)` (`B1`) on `DEV × DEV`.
- **`K2` (`Complex Truth`):** Beat ALL `{B0, B1, B2}` by `ΔAUPRC >= +0.025` OR `>= 15%` rel. Top-1k precision (or `>= 30%` non-complex sick-hub collapse).
- **`K3` (`Costanzo 2021`):** Secondary amplifier explaining `|Δε| > 0.08` across 14 stresses via $g_e$ shifts.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Gene-Disjoint ORF Split (`splits/SPLIT_PROTOCOL.md`):** Canonical yeast ORF (`5,292` total) hashed via `"Multicollis-maximalis:10_scalefree_sga:v1:"` → `DEV = 2,646` (`50.00%`), `VAL_DEV = 1,339` (`25.30%`), `VAULT_FINAL = 1,307` (`24.70%`), `0` shared ORFs. Pair isolation drops any pair touching non-`DEV` on either axis on line 1.
- **`Costanzo 2016` (`DEV × DEV`):** `ExE` = `140,395` rows / `42,411` uniq pairs (`246 × 280` ORFs); `ExN_NxE` = `869,035` rows / `495,326` uniq pairs (`839 × 2,187`); `NxN` = `2,653,585` rows / `1,916,684` uniq pairs (`1,553 × 1,908`).
- **`Costanzo 2021` (14 stresses):** `86,647` `DEV × DEV` rows (`83,188` common-support `SMF > 0.45`).
- **Orthogonal Truth (`DEV × DEV`):** `Costanzo S12` complexes (`2,422` pairs; `304` `ExE`, `355` `ExN_NxE`) & independent `2026 EBI Complex Portal` (`1,814` pairs; `278` `ExE`, `242` `ExN_NxE`).

---

## 4. Decompression Blueprint & Structural Discovery (`DATA_QC.md`)

- **Go Engine (`go_probe/`, `754.86 s` total, `GOMAXPROCS=3`):** `sim_engine.go`, `synth_oracle.go`, `sga_probe.go`, `sga_data.go`, `combiners.go`, `linalg.go`, `dataqc.go`, `probe_test.go`. Note: compiled binaries removed pre-commit (`71bce7c`).
- **Why SGA Was NOT Regime-4 (`DATA_QC.md`):**
  1. **Zero lethal-floor spike:** `π_floor (<= 0)` = **`0.0001`** (`ExE`) and **`0.0000`** (`ExN_NxE`, `NxN`, all `14` stresses); even sick `f_i f_j < 0.60` had only `0.25%` (`109/43,288`) at `<= 0.05`.
  2. **Purely technical noise (`σ_t²/(σ_t²+σ_b²) = 1.000`) + multiplicative saturation:** Costanzo's $f_i f_j$ captures `99.4%` of predictable variance (`ExE` `RMSE = 0.08852` vs `WLS-FwdSIM 0.08800`), while `Var-Slope τ = -0.223..-0.380`.
  3. **B-spline `colNorms` & Matched-Comparator Fix (`4e446bfe`):** Normalization `colNorms = Order / span` is essential in clamped cubic B/I-splines.

---

## 5. Verified Quantitative Results & Audit Ledger (`V005_SUMMARY.md`)

### Part A — Synthetic Adversarial Suite (`R = 400` Replicates/Cell): **Calibration PASS**
- **`WLS-ForwardSIM` calibrated `6/6` nulls** (`FWER = 0.010–0.037` on `N1`, `N2_MAF10_vQTL`, `N6_Null_InvLink`, `N7_Null_FwdExp`, `N8_Null_FwdSig`, `N9_PRIM13_Floor`; `E_SN = 0.000–0.003`), while **`RankINT` & `BoxCox` exploded (`0.870–1.000`) on `N7–N9`**.
- **Two-Component WLS Rescue on `N6`:** Raised Asymptotic Relative Efficiency `ARE` from **`0.3443`** (unweighted `FwdSIM`) to **`0.8446`** (**`2.45×` gain**, reaching **`97.3%`** of theoretical Fisher ceiling `0.8685` at $\sigma_{\text{in}} = 0.525$). Planted power: `P1 = 0.990`, `P2 = 1.000`.

### Part B & C — Real `Costanzo 2016/2021` Empirical Results: **`K1 + K2 FAIL`**
- **`K1` (`ExE` RMSE):** `M1a` = `0.08800` vs `B1` = `0.08852` (**`+0.58%` `[0.36%, 0.79%]`**, sick `+0.68%`, `ExN_NxE +0.41%` — far below `5.0%` bar).
- **`K2` (`Complex Truth`):** `ExE` `M1a_Z` `AUPRC S12 = 0.1845` vs `B0/B1 = 0.1866` (`Δ = -0.0020`), `EBI = 0.1949` vs `0.1952` (`Δ = -0.0003`), `RelTop1k = -1.47%`; `B3_BoxCox` actively hurt (`0.1734 / 0.1782`). Hub `NonCpxSick` dropped only `5.8%` (`ExE`) & `20.0%` (`NxN`).
- **`K3` (`Costanzo 2021`):** Link shifts $g_e$ explained **`7.5%`** of `|Δε| > 0.08` calls (`3,111` calls `S12/EBI=0.0129` vs `3,082` `0.0123`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Biological Takeaway (`09_scalefree_me` + `10_scalefree_sga`):** Clean quantitative yeast genetics (`Bloom 2015`, `Costanzo 2016/2021`) already sit in well-behaved ratio/inside-link regimes (`π_floor <= 0.0008`) where `Rank-INT` or multiplicative $f_i f_j$ saturates biological precision (`L04`).
- **High-Value Statistical Salvage (`P-02` / `PRIM-17`):** Validated `Part A` **`WLS-ForwardSIM` + De la Peña $E_{\text{SN}}$ (`Theorem G7c`)** cures `RankINT`/`BoxCox` `0.87–1.00` FWER collapse on post-link & censored floors while recovering `2.45×` `ARE` on inverse-link nulls → routed to `17_weft_mirages` (`METHODS_NOTE_ONLY`) & **`P-02`** (`2/5` in `PRIMITIVES_REGISTRY.md`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen for yeast growth/SGA fitness screens. Deploy **`WLS-ForwardSIM + E_SN` (`P-02` / `PRIM-17`)** strictly on interaction screens that pass a Day-0 `DATA_QC` Regime-4 pre-gate confirming **`π_floor >= 15%`** OR **`τ >> 0`** post-link curvature where inverse transforms demonstrably fail `N7–N9`.
