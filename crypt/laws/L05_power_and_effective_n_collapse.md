# Law L05 — Power & Effective-$N$ Collapse Under Stratification

> **Statement:** High-order interaction detection (`k >= 2` or `k >= 3` discrete states, cross-organ tail cascades, or conditional differential epistasis) requires joint cell occupancy $\mathbb{E}[n_{111}]$ and independent replicate units $N_{\text{eff}}$. **Once clonal kinship, LD blocks, donor concentration, burst sparsity, or marginal censoring are properly controlled, nominal datasets of `10^4–10^6` events routinely collapse to single-digit effective replicates.**

---

## 1. Quantitative Collapse Ledger (`[VERIFIED]`)

| Corpse | Nominal Dataset Size | Controlling Bottleneck | Exact Collapsed $N_{\text{eff}}$ / Joint Count |
|---|---|---|---|
| **[`chromatin-repair`](../interactions/chromatin-repair.md)** | `HMF` + `PCAWG` whole genomes (`2,000+` donors) | Dual-axis `DEV` autosome × `DEV` donor × whole-147bp nucleosome split; top-3 donor skewness | `HMF ecDNA` = **`153` rot** (`363` thinned); `PCAWG TMEJ vs c-NHEJ` = **`429 vs 356`**; paired `SBS13 vs SBS2` = **`N_eff = 7.12` donors** (`48` total, top-3 donor share **`45.8–65.5%`**) |
| **[`weft-epidemiology`](../interactions/weft-epidemiology.md)** | `M. tuberculosis` & `GISP` bacterial panels (`thousands` of isolates) | WHO AMR loci span **`>80%`** within `±100 kb`; clonal clade blocking + drug-censoring | Only **`7 / 100`** neutral *M. tb* panels exist (`0/3` Gate-3 controls usable: `Rv0678×mmpL5` **`eff_clades = 0.483–0.488`**, **`floor = 0.95–1.00`**; `eis×KAN` **`n_11 = 2`**) |
| **[`MonoPep`](../interactions/MonoPep.md)** | `qPISA`, `pTyr-Var`, `SORTCERY` proteomic & DMS screens | Complete `2×2` double-mutant (`R&R`) square density in multi-AA libraries (`20^L`) | Double-mutant square coverage = **`0.02%`** (`qPISA`), **`0.30%`** (`pTyr-Var`), **`0.99%`** (`SORTCERY`); **`0`** scan hits (`Hs_DPP4 min_p=0.0998`, `Ce_DPF3 min_p=0.0559`) |
| **[`weft-qec`](../interactions/weft-qec.md)** | Google `Willow 105Q`, `Sycamore`, `72Q` (`10^5–10^6` shots) | Real QEC runs are burst-sparse (`0` `>2×` median shots); correlated `R6` margin tiny (`-0.23%`) | **`0` burst-excess shots** for cosmic-ray / burst modeling; `R6` `PyMatching 2.4.0` CV margin only **`-340` errors** (`0.294582 → 0.293902`), `O3` trades `X` (`-373..-410`) for `Z` (`+250..+275`) |
| **[`07_weft_radon`](../interactions/weft-hillclimb__07_weft_radon.md)** | `Mikl 2020` PRF (`GSE145684`) viral frameshift library | Shared viral backbone autocorrelation (`cluster_id` grouping) | **`N_eff ≈ 1`** per viral backbone (`3/8` positive, `5/8` negative `-0.0265..+0.0538`) |
| **[`eccdna_investigation`](../interactions/eccdna_investigation.md)** | `HMF` + `PCAWG` `ecDNA` (`1,096` breaks) & `svCapture` (`Gate 1`) | Filtering `68%` `cis`-shards + `29/103` non-unique `k=14` seeds; `POLQ` WT/KO sample size | Only **`12 / 103` (`1.09%`)** unique intact `Option B` fold-backs (`HMF000014`, `HMF003607`); `Gate 1` `VAULT_FINAL` `n = 15 vs 4` |
| **[`weft-hillclimb triage`](../interactions/weft-hillclimb__triage_graveyard.md)** | `Sarkisyan avGFP` (`06_weft_protdd`), shallow `30–100× Fiber-seq`, `GWTC-4`, `ticks`, `finch` | Random combinatorial vs targeted combinatorial sampling; rare `n_111` triple occupancy | **`0.20`** expected variants/triple (`avGFP`); **`𝔼[n_111] ≈ 0.5–1.6`** (`30–100× Fiber-seq`, **`1.3`** `ticks`); **`N_eff = 3–4`** (`canary/finch`); **`~150`** (`GWTC-4`) |
| **[`02_weft_fiber`](../interactions/weft-hillclimb__02_weft_fiber.md)** | `PRJNA1203351` targeted `DAF-seq` (`K562_C2 N_raw = 5,027`) | Natural-deamination PCR duplicate collapse (`10_weft_dupguard` `22–81%`) | Collapsed `5,027 → 976` unique fibers (`DEV N_uniq = 242–1,388`), pushing blind 4k-triplet `MDE_80%` to **`1.14–1.78 k_B T`** (`1` 3-way survivor) `[CONFIRMED]` |
| **[`weft-scalefree`](../interactions/weft-scalefree.md)** | `Wong 2018` `32,768` & `HARPE` `274,482` | Two-salt set intersection (`01 ∩ 04`) + cross-phylum applicability cliff (`BCWGA`) | Compressed `Wong` `VAULT_FINAL` to **`6.25%` (`N ~ 969`)** and `HARPE` to `22,495` (`2/7` matched interior pairs); retired `F4 APOBEC3A` & `F7 PSERM` on `VAL_DEV` `[CONFIRMED]` |
| **[`cld17_splicedrug_ortho_demix`](../interactions/Multicollis-maximalis__cld17_splicedrug_ortho_demix.md)** | `ELP1` 5'SS MPSA `DEV` (`16,133` variants across `DMSO`, `rg`, `nvs`) | Ultra-weak upstream 3'SS pins **`97.7%`** of variants to `<= 1%` PSI in all 3 arms | Common `[1%, 99%]` `rg & nvs` interior collapsed to **`N = 138` (`0.86%`)** vs `p = 210` rank-deficient (`105` all-3 interior; `R²_rep(rg-nvs) = 0.0062`) `[CONFIRMED]` |
| **[`cld66_scp_mnar_factors`](../interactions/Multicollis-maximalis__cld66_scp_mnar_factors.md)** | `nPOP` `pSCoPE` WM989 (`1,970 × 363`, `66.01%` missing) | Factor/covariate IPW (`1/p_ijt`) across a connected graph (`2,101/2,101` at `q_ij >= 15`) | Clipped propensity `p_min=0.05` collapsed **Hajek $N_{\text{eff}}$ to `p05 = 16.7 / p50 = 44.4`**, triggering Xiong–Pelger Theorem 3 variance loss (`dCDC_rho = -0.1012`) `[SHARPENED]` |

---

## 2. Pre-Data Power Gate Protocol (`[VERIFIED]`)

Never launch an inference pipeline before computing these four numbers on `DEV` without peeking at outcomes:
1. **Cluster-Adjusted $N_{\text{eff}} = (\sum w)^2 / \sum w^2$** by donor, strain, chromosome-arm, or viral backbone.
2. **Expected Triple / Pair Occupancy** ($\mathbb{E}[n_{11}]$, $\mathbb{E}[n_{111}]$, or `R&R` square completeness).
3. **Floor / Ceiling Mass** (reject if differential censoring $> 20\%$ or absolute floor $\ge 0.90$, cf. `07_twinpeaks` & `weft-epidemiology`).
4. **Exogenous Perturbation Fraction** (`Willow` burst shots $> 2\times$ med $= 0$; `NHANES` extremal co-exceedances $\hat\nu = 22.79$ = near-Gaussian).
