# TOMB — `Multicollis-maximalis` / `cld319_bridge_rna_epistasis` (`P-04` × `IS110` Bridge RNA)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `870ccd03501b09daeff2ec540244eb11d29b8368`) |
| **Source Subpath** | `workspaces/cld319_bridge_rna_epistasis/` (`v0.1`, pure Go `go_probe/`) |
| **Kill Date** | `2026-12-13` (pre-run lock `97a4a8f`, clean-context integrity audit `45ad0e9b`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` / `PROBED_KILL`, AvsB `S3_PROBED / EMPIRICAL_NULL`) |
| **Vault / Split Status** | **`VAL_DEV` (`4,190` Target / `4,117` Donor / `350` Core) & `VAULT_FINAL` (`4,194` / `6,217` / `525`) = 100% SEALED UNTOUCHED** (`splits/.vault_locked` verified; `go test` `5/5` PASS) |
| **Active Spinoff Created** | Spawned [`workspaces/11_bridge_rna_biophysics/`](../../Multicollis-maximalis/workspaces/11_bridge_rna_biophysics/STATUS.md) (copied split TSVs locally; note `11` references gitignored `scratch/cld319_bridge_rna_epistasis/literature/`) |
| **Source Footprint** | `1,982,245` bytes (~`1.89 MB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld319_bridge_rna_epistasis/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-04` Joint Alternating Cubic-Spline SIM + 1-df Outer Product + CR3)
In `IS621` bridge RNA (`~177 nt`, Durrant et al. *Nature* 2024) combinatorial mismatch screens across 9 programmable pairing positions `{1..7 (LTG/LDG), 10..11 (RTG/RDG)}`, pooled `log10(CPM+1)` regression passes underlying recombination propensity $\eta$ through a monotone `lod_floor` (`CPM = 0`) and saturation link $g(\eta)$, fabricating `Theorem G7b` gradient-wedge epistasis $\frac{1}{2}g''(\eta)(\nabla f_i \wedge \nabla f_j)$.
- Fit **`P-04`** (`AdditiveSIMModel` monotone cubic-spline link $\hat{g}(\hat{\eta})$ alternating with additive group potentials $\hat{f}_p(Z_p)$ + structured 1-df $\alpha \sum f_i f_j$ + Woodbury CR3 cluster jackknife over sequence families) across:
  1. Global 1-df outer product $\alpha_{\text{global}}$;
  2. Arm-arm `LTG × RTG` (`LDG × RDG`) coupling;
  3. Adjacent vs distant pairs (`|p - q| = 1`);
  4. Exact `36`-pair BH epistasis + `Fig. 4B` Core-Core (`LTG Core × RTG Core`) screen.
- **Kill Condition:** If `B3_AdditiveSIM` ($\alpha = 0$) collapses naive epistasis and `P-04` yields calibrated null FWER `<= 0.05` with zero CR3 significance and zero 10-fold CV `ΔR²` gain.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Primary Sources:** Durrant et al. (*Nature* 2024) `41586_2024_7552_MOESM3_ESM.zip` (`hsulab-arc/BridgeRNA2024`) + ENA/SRA `PRJNA1013328` (`SRR25921716–SRR25921719`, `44.2M` R2 reads for Target `Fig. 4C` bioreplicates 1 & 2). *Schema correction vs brief:* `Fig. 4C` varies **`Target × TBL`** (`18,056` oligos) and `Fig. 5C` varies **`Donor × DBL`** (`20,937` oligos) *separately*, not jointly (`Zenodo 10452646` is auxiliary tool `fgsv`). `Fig. 4B` tests `1,610` Core mutants (`46` pairs).
- **Bipartite Graph-Component Splits (`Multicollis-maximalis::cld319_bridge_rna_epistasis::v1`, `bucket = sha256(...) % 100`):**
  - **Target `Fig. 4C` (`TBL`):** Connected components linking `Target` and `TBL` across `mm <= 2` (`656` cross-split `mm=9` controls excluded; `0` shared `Target`, `TBL`, or `Barcode`): `DEV = 9,016` (`1,531` families: `3,260 mm=0`, `4,598 mm=1`, `930 mm=2`, `228 mm=9`), `VAL_DEV = 4,190` (`751`), `VAULT_FINAL = 4,194` (`734`). SHA256 `43ddcd08...f162d65`.
  - **Donor `Fig. 5C` (`DBL`):** Connected components across `mm <= 2` (all `1,080` `mm=2` Donor oligos lie inside `4` indivisible backbone components): `DEV = 10,603` (`2,533` families: `4,202 mm=0`, `5,940 mm=1`, `432 mm=2`, `29 mm=9`), `VAL_DEV = 4,117` (`1,285`), `VAULT_FINAL = 6,217` (`1,332`). SHA256 `5ecb30a0...9833a`.
  - **Core `Fig. 4B`:** `(LTG Core, RTG Core)` pairs: `DEV = 735` (`21`), `VAL_DEV = 350` (`10`), `VAULT_FINAL = 525` (`15`). SHA256 `bc7b5adc...a850cc`.
- *Note:* `11_bridge_rna_biophysics` inherits this exact partition verbatim with `VAL_DEV`/`VAULT_FINAL` sealed.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Engine (`go_probe/`):**
  - `p04_sim.go` (`1,259L`): `FitAdditiveSIM`, `FitJointAlphaSIM`, `buildStructInteractionTerms`, spline link + CR3 Woodbury jackknife (`< 1e-10` parity with fallback).
  - `barcode.go` (`251L`): R2 constant-flank barcode counter anchoring at `pos=30..42` (recomb, `42.4–43.2%` mapping) and `pos=53..65` (control, `80.3–80.6%` mapping) + right flank `TCCCTATCAGTG` -> reproduces `SupplementaryTable3.xlsx` on `DEV` at Pearson **`r = 0.97744`**.
  - `baselines.go` (`307L`), `dataqc.go` (`565L`), `eval_harness.go` (`920L`), `linalg.go` (`508L`), `probe_test.go` (`469L`, `5/5` PASS incl. FD `< 1e-5`, 200-rep `G7b` oracle-fail `0.945 -> 0.030`, planted `alpha=1.68` `dR2=+0.1125`, thread invariance `< 1e-12`).
- **Python Utilities (`scripts/`):** `build_splits.py` (`278L`), `extract_tables.py` (`119L`), `fetch_target_reps.sh`.
- **Non-Obvious Traps:**
  1. Strong `lod_floor` zero-censoring (`Target DEV All π_zero=0.015`, `mm=2 0.024`; **`Donor DEV All π_zero=0.260`, `mm=2 0.620`**) drives **`100%` (`200/200`) FWER** on naive pairwise OLS and 2-stage SIM nulls.
  2. Donor `DEV mm=2` has only `kCl = 2` families (due to the `4` indivisible backbone components).
  3. Replicate noise ceiling (`Target DEV`): `R²_rep = 0.7801` overall (`r=0.8833`), dropping sharply by mismatch count: `mm=0: 0.7713`, `mm=1: 0.4164`, `mm=2: 0.1715`, `mm=9: 0.0512`.

---

## 5. Verified Quantitative Results & Audit Ledger (`v0.1` `DEV` Only)

- **Naive Mirage Collapse:**
  - `B1_OLS_LogPair` fired **`36 / 36` Bonferroni pairs** (`p = 2.11e-89`, 1-df `p = 1.16e-134`) on Target `DEV` and `p = 2.44e-14` on Donor `DEV` (`94.0%` of exact Donor `mm=2` quartets had `|ΔΔY| > 0.2`).
  - Under `P-04` + `B3_AdditiveSIM`, exact Donor quartet `|ΔΔY| > 0.2` collapsed **`94.0% -> 6.5%`**.
- **Calibrated `P-04` CR3 Endpoints (All Zero):**
  - **Target `DEV`:** `global_pair` $\hat{\beta} = -0.00004 \pm 0.00199$ (`p_cr3 = 0.9849`, `p_perm = 0.9801`), `LTG×RTG arm` `p_cr3 = 0.5970`, `G7bWedge` `p_cr3 = 0.0685`, `adj_dist` `p_cr3 = 0.0560` (failed Donor `p_cr3 = 0.7288` & CV), **`0 / 36` BH** (`min p_bh = 0.9916`).
  - **Donor `DEV`:** `global_pair` $\hat{\beta} = +0.00089 \pm 0.00499$ (`p_cr3 = 0.8609`), `arm p = 0.8584`, `adj_dist p = 0.7288`, `G7bWedge p = 0.6958`, **`0 / 36` BH**.
  - **Core Mutants (`Fig. 4B`, `N=735`, `k_eff = 3.24`):** `LTG_Core × RTG_Core` $\hat{\beta} = -0.00203 \pm 0.0883$ (`p_cr3 = 0.9835`).
- **10-Fold Family-Disjoint CV:**
  - **Target `DEV`:** `B3_AdditiveSIM` = **`R²_all = 0.5987`** (`R²_mm2 = +0.0199` vs `-4.9403` `B1_OLS_LogAdd` & `-3.8842` `B1_OLS_LogPair`); `P04_JointGlobal` `ΔR² = +0.0002 [-0.0009, +0.0013]`, `P04_JointArm = -0.0005`, `P04_JointAdjDist = +0.0007 [-0.0011, +0.0025]` (`mm=2 CI [-0.0054, +0.0265]`), `P04_SimPlusPair36 = -0.0002 [-0.0004, -0.00003]`.
  - **Donor `DEV`:** `B3_AdditiveSIM` `R²_all = 0.5465`; `P04_JointGlobal` `ΔR² = +0.0001 [-0.0006, +0.0008]`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Biophysical Proof:** Programmable bridge RNA mismatch tolerance obeys an **additive 1D free-energy index passed through a monotone `lod_floor` link** — all `36/36` pairwise mismatch interactions were a link-curvature mirage (`L01`).
- **High-Signal Spinoff Already Launched (`11_bridge_rna_biophysics`):** Comparing $R^2_{\text{rep}}$ against mononucleotide `B3_AdditiveSIM` exposed **`~45–50%` unexplained reproducible 1D variance** at `mm=0` (`0.7713` vs `0.4220` Target / `0.4888` Donor; `BridgeRNADesigner` `-0.2255 / -0.0256`) and `mm=1` (`0.4164` vs `0.2092` / `0.2291`). Dec 2026 sweep confirmed `CLEAR_SPACE` on:
  1. `mm=0` 177-nt bRNA misfolding + RNA:DNA vs DNA:DNA stacking + `HSG` (`p6/p7`);
  2. `mm=1` 16-state non-canonical base-pairing tensor + flanking stacks (`Fig. 4D 133` + `Fig. 5D 117` complete `4×4` blocks);
  3. Link-invariant `Target↔Donor` transfer;
  4. Sequence-only off-target predictor combining TBL mismatches + DBL half-match (`Xie et al.` bioRxiv `2026.08.31.748434`) validated on 4 external 2026 cohorts (`PRJNA1307969`, `PRJNA1313122`, `PRJNA1264786`, `PRJNA1546393`).

---

## 7. Resurrection Conditions & First Steps

**Never** resurrect pairwise mismatch × mismatch epistasis on `MOESM3_ESM`. The active continuation is already running in `workspaces/11_bridge_rna_biophysics/` using the exact inherited splits (`DEV` reuse disclosed, `VAL_DEV`/`VAULT_FINAL` sealed) and requiring `ΔR²_mm0 >= +0.10` and `ΔR²_mm1 >= +0.08` in 10-fold CV over the `54`-feature baseline. *(If deleting `workspaces/cld319_bridge_rna_epistasis`, note `11_bridge_rna_biophysics/LITERATURE_INDEX.md` cites gitignored `scratch/cld319_bridge_rna_epistasis/literature/` — outside the `workspaces/` folder.)*
