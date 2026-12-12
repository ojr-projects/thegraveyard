# Kill Report — `MonoPep`

**Status:** **`PARKED / ARCHIVED (2026-12-11)`**  
**Reason:** Honest self-audit eliminated every remaining biological epistasis discovery claim, leaving a specialist calibration/methodology paper whose benchmark ceiling did not justify the multi-week Phase 2 investment relative to active projects with genuine biological discoveries.

> [!CAUTION]
> **Do NOT submit, cite, or circulate [`manuscript/MonoPep_manuscript.pdf`](manuscript/MonoPep_manuscript.pdf) as evidence that human DPP4 retains pairwise epistasis while *C. elegans* DPF-3 does not.** The compiled M6.5 draft predates the post-hoc additive-null audit below, which showed that **58% of DPP4's `+0.0095` residual pairwise signal (`+0.00550 [+0.00349, +0.00737]`) is fabricated under a strictly additive, zero-epistasis null** due to two-stage residualization leakage and mixed-scale Gauss–Newton early stopping.

---

## 1. What We Tried

Originating from [`ojr-projects/weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `16_weft_pepbind` (`WEFT-PepBind`), `MonoPep` asked whether apparent pairwise amino-acid cooperativity ("epistasis") in high-throughput peptide screens survives once **monotone assay nonlinearity** (detection floors, left-censoring, ratio compression, saturation), **sequence homology leakage**, and **scale/depth differences between enzymes** are rigorously controlled.

We built and locked an end-to-end statistical pipeline:
1. **Homology-disjoint clustering** (union-find on shared accession / N-terminal 6-mer / 8-mer in proteases; shared gene / 7-mer in kinases; Hamming ≤ 2 in HLA peptidomes and BH3 variants) with three-way splits (`DEV`, `VAL_DEV`, and single-shot `VAULT_FINAL`, promoted after `AUDIT 3 PASS`).
2. **Regularised monotone single-index model (`fit_monotone_sim`):** `C¹` I-spline link + 1D additive sequence/covariate index, cluster-effective sample sizing, and a two-stage out-of-fold PAVA isotonic fallback (`iso2`), evaluated on held-out clusters against linear 1D and linear-plus-pairwise (`OLS + Pair`) models.
3. **Rescaled, additive-orthogonalised paired-enzyme contrast (`H2`):** Fold-isolated symmetric quantile alignment (`sym_qmap`), shared paired SIM residuals, mandatory two-block ridge orthogonalisation (`Z1_c` before `Ze`), and 5D physicochemical `VHSE` + sparse-cell `SKAT` (`WEFT_Unified`) scoring calibrated against empirical replicate and no-enzyme controls.
4. **Cross-platform evaluation across four cohorts:**
   - **HLA immunopeptidomics:** Mono-allelic HLA-I peptidomes (`Sarkizova 2020`) and HLA-B44 / tapasin-KO (`PXD046825`).
   - **Quantitative protease turnover MS (`qPISA` `PXD042089`):** Human DPP4 vs. *C. elegans* DPF-3 (`41,550` peptides / `5,933` clusters).
   - **Bacterial tyrosine-kinase display (`pTyr-Var`):** 7 tyrosine kinases, 3 SH2 domains, and `4G10` pan-pTyr antibody control (`7,382` 1Y 11-mers + `370` 0Y controls).
   - **External zero-tuning transfer benchmark (`SORTCERY`):** Yeast-displayed Bcl-xL, Mcl-1, and Bfl-1 binding to `6,436` combinatorial BIM/PUMA 22-mers.

---

## 2. Chronological Falsification Trail (Where Every Biological Headline Ended Up)

Every stage of adversarial checking pushed the biological discovery claims closer to zero:

1. **HLA Immunopeptidomics (`v0.2`–`v0.3`, `DEV` fast-kill):**
   - Filtering unflagged `rev_sp` decoys (`isDecoy="false"`) in `PXD046825` left **0/36** surviving paired `B44` hits.
   - In `Sarkizova 2020`, `Allele EL vs. random proteome 9-mer background` produced `32–36/36` apparent pairwise hits (`B1501`, `C1601`) under raw 1D projection, all of which collapsed to **0/36 across all 6 tested alleles** once cysteine masking and MS flyability hinges (`net charge`, `GRAVY`) were added (`v03_arma_antimirage.json`).
   *(Note: A dedicated ~95-allele immunopeptidomics study focusing on eluted-ligand vs. synthetic-affinity biases remains a strong **separate** future project, but fell outside `MonoPep`.)*
2. **Protease Pair-Level Localisation (`AUDIT 2`, `VAL_DEV` — retired):**
   - In the paired DPP4 vs. DPF-3 contrast, the leading pairwise hit shifted from `P1:P1'` (`DEV`) to `P2:P1` (`VAL_DEV`), and the pre-registered 12-cell driver sign test scored **8/12 (`p = 0.1938`)**. Pair-level localization was permanently retired.
3. **Protease Paired Differential Epistasis (`AUDIT 3`, `VAULT_FINAL` — shrank to calibration floor):**
   - On `≥ 10`-aa peptides (`N = 7,919`), `Hs_DPP4 vs. Ce_DPF3` passed all confirmatory calibration checks (`0/11` negative controls clearing zero; max control UB `+0.0012`), **but** the primary differential pairwise component shrank to **`ΔR² = +0.0061 [+0.0047, +0.0079]`** (`+0.00157` of raw variance `0.2604`, **0.16%** of contrast variance), smaller than the leftover additive contrast (`+0.0157`) and 3.6× smaller than the `VAL_DEV` estimate (`+0.0221`). This was a resolution-floor calibration demonstration rather than a biologically actionable discovery.
4. **Critical External Review & Pre-Committed Gate 1 (`2026-12-11` — Final Kill Switch):**
   - Critical review ([`manuscript/MonoPep_review_notes.md`](manuscript/MonoPep_review_notes.md), [`manuscript/MonoPep_rescue_plan_response.md`](manuscript/MonoPep_rescue_plan_response.md)) rightly noted that (a) monotone global-epistasis correction is already consensus in DMS/MAVE (`Otwinowski 2018`, `MAVE-NN 2022`, `MoCHI 2024`), so the contribution is methodological transfer + reanalysis rather than discovering global epistasis; (b) `MAVE-NN`/`MoCHI`/`ProBound`/`R&R` head-to-head benchmarks were missing; and (c) the last remaining biological claim—*"pairwise epistasis dissolves in DPF-3 (`+0.0005`) while surviving in DPP4 (`+0.0095`)"*—was severely confounded with **dynamic range** (`DPF-3`: 92.0% flat / 8.1% cleaved at `y < −0.5` / 4.2% informative share vs. `DPP4`: 76.8% flat / 13.1% cleaved / 7.0% informative share) and **covariate dependence** (`Hs_DPP4` without covariates dropped to `+0.0022`).
   - We pre-registered Gate 1 (`Branch A` vs. `Branch B`) in [`manuscript/GATE1_PRECOMMITMENT.md`](manuscript/GATE1_PRECOMMITMENT.md) and ran [`scripts/run_gate1_diagnostics.py`](scripts/run_gate1_diagnostics.py) (`results/gate1_diagnostics.json`):
     - Under `1A_steep_thinned` (20 draws matching DPF-3's 91.98% flat fraction), DPP4 dropped to median `ΔR²_unif = +0.00355` with **`11/20` draws clearing zero**, triggering **Branch B**.
     - Crucially, **`corr(r2_sim_1d, dR2_unif) = -0.7722` (`p = 6.62e-5`)** across those 20 draws: whenever `SIM-1D` converged (`r2_sim_1d >= 0.694`), DPP4 collapsed to `-0.0002` to `+0.00047` (DPF-3 levels); spikes in `1A_inf_matched` (`+0.0208`), `1A_whole_cluster` (`+0.0213`), and `1B_depth_shift` (`+0.0113`) occurred only when `fit_monotone_sim` degraded (`iso2` linear-OLS index fallback or Gauss–Newton early stopping).
   - An **independent adversarial statistical audit** then tested the exact frozen `eval_continuous_sim_cv` pipeline against a **strictly additive, zero-epistasis synthetic null** (`y_null = min(g_SIM(phi_SIM) + e_perm, 0)`, permuting residuals within 20 `phi`-quantile bins):

| Regime (`Hs_DPP4`, `VAULT_FINAL`) | Real `Hs_DPP4` `dR2_unif` [95% CI] | Strictly-Additive Zero-Epistasis Null [95% CI] | Artifact Share |
|---|---:|---:|---:|
| **Unmodified `Hs_DPP4` (6-site + cov)** | `+0.00950 [+0.00581, +0.01331]` | **`+0.00550 [+0.00349, +0.00737]`** | **58% fabricated** |
| **Unmodified `Hs_DPP4` (6-site NO-cov)** | `+0.00220 [+0.00052, +0.00405]` | **`+0.00185 [+0.00097, +0.00267]`** *(null `yhat` had cov)* | **~84%** |
| **`1B_depth_shift` (`+1.10`, cov)** | `+0.01125 [+0.00629, +0.01751]` | **`+0.00969 [+0.00527, +0.01423]`** | **86% fabricated** |
| **`1A_inf_matched` draw 03 (cov)** | `+0.03298 [+0.02236, +0.04285]` | **`+0.01669 [+0.00931, +0.02577]`** | **Massive false positive** |

   - **Exact root cause:** `eval_continuous_sim_cv` (`scripts/pepbind_core.py:2814-2839`) fits pairwise terms **linearly on residuals** `y - g_hat(phi_hat)` rather than jointly inside `g(phi_add + phi_pair)`. In `fit_monotone_sim`, the 32 standardized continuous covariates (`diag(Z^T Z) ≈ 9,100`) share one scalar isotropic ridge and early-stopping step `best_it` with 106 sparse binary AA indicators (`diag(Z^T Z) ≈ 50–1,000`). On `Hs_DPP4 + cov`, Gauss–Newton early-stopped at `it = 2–5` (even reducing `pooled_oos` `R²` from `0.7412` nocov to `0.7329` cov), leaking 1D nonlinearity directly into the second-stage pairwise ridge. Without covariates (`nocov`), unmodified `Hs_DPP4` had `dR2_unif = +0.00220`, `dR2_vhse = +0.00069 [-0.00063, +0.00203]` (NS), and **`0` significant Neyman-orthogonal scan hits (`min_p = 0.0998`)**, indistinguishable from `Ce_DPF3` (`0` hits, `min_p = 0.0559`).

*(Transparency note: The four power-matching designs in [`scripts/run_gate1_diagnostics.py`](scripts/run_gate1_diagnostics.py) were also audited as methodologically flawed—`1A_steep_thinned` and `1A_inf_matched` conditioned inclusion on `g'(phi)`, `1A_whole_cluster` conditioned on outcome `y < −0.5`, and `1B_depth_shift` used an additive shift rather than multiplicative `[E]·t` depletion—and are retained strictly as part of the forensic audit trail.)*

---

## 3. Decision Rationale: Why Park Instead of Pivoting to "Branch B"?

With every biological discovery claim dissolved (DPP4 vs. DPF-3 epistasis discrimination, pair localization, HLA decoy/flyability at scale), the strongest defensible manuscript left ("Branch B") is a **calibration, homology-clustering, and negative-control methods paper** (*PLOS Computational Biology* / *Bioinformatics* ceiling). Doing Branch B justice would require:
- A tuned `MAVE-NN` (`additive-GE` vs. `pairwise-GE`) benchmark across all three platforms plus bin-permuted additive-null calibration,
- `MoCHI` and `R&R` rank-statistics comparisons on `SORTCERY`,
- Multi-timepoint `Kinase-seq` c-Src (`5/20/60 min`, `GSE175942`) `β`-invariance + `ProBound` c-Src interaction-matrix comparison, and
- Rebuilding the manuscript framing and figures from scratch.

With active projects holding genuine biological discoveries competing for limited bandwidth, archiving cleanly now is the highest-value portfolio decision.

---

## 4. What Still Holds Up (Reusable Methodological Lessons)

Even though the project is parked, several verified quantitative results from [`results/gate1_diagnostics.json`](results/gate1_diagnostics.json), [`results/external_sortcery_transfer.json`](results/external_sortcery_transfer.json), and [`results/v06_vault_final_confirmatory.json`](results/v06_vault_final_confirmatory.json) are solid and worth carrying forward to future work:

1. **Monotone global-epistasis correction works cleanly for 1D prediction (`SIM-1D` vs. `OLS + Pair`):** Held-out gains of `+0.0798` (`DPF-3`), `+0.0312` (`DPP4` nocov: `0.7412` vs. `0.7100`), `+0.1460` mean across 4 active kinases (`pTyr-Var`), and `+0.0988` to `+0.1520` (`SORTCERY` Bcl-2 paralogs).
2. **Never test epistasis on first-stage residuals under mixed-scale covariates or `iso2` fallback:** Two-stage `y - g_hat(Z @ beta_hat)` scoring converts 1D convergence lag into fake pairwise `ΔR²` (`+0.0055`–`+0.0097` on a 100% additive null). Fit `g(phi_add + phi_pair)` **jointly** and always run a bin-permuted strictly-additive null check.
3. **Homology-disjoint clustering is essential on tiled proteome libraries (Gate 1 Check 3):** On `pTyr-Var` (`VAULT_FINAL`), naive peptide-level random 5-fold CV inflated residual pairwise `ΔR²_unif` **3.5× on c-Src** (`+0.00557 → +0.01952`), **8.0× on Hck** (`+0.00451 [−0.00039, +0.01027]` → `+0.03609`), and **6.4× on the `4G10` antibody negative control** (`+0.01288 → +0.08288`, even flipping `SIM-1D` vs. `OLS+Pair` from positive to `−0.0468`). By contrast, short N-terminal protease windows (`qPISA` 6-site) showed minimal leakage (`+0.00950 → +0.01110`).
4. **Why link-free rank statistics (`R&R`) cannot replace link estimation on proteome libraries (Gate 1 Check 4):** Exact background-matched double-mutant squares (`00/10/01/11`) cover only **0.02%** of `qPISA` peptides (`2` squares across `41,550` sequences; `1.38%` within isolated 6-mer windows), **0.30%** of `pTyr-Var` (`9` squares), and **0.99%** of `SORTCERY` (`24` full-context squares across 16 encoded positions).
5. **Within-experiment censoring invariance of additive weights `β` (Gate 1 Check 2):** `SORTCERY` full vs. resolved-only fits on matched cohorts recover near-identical `β` (`r = 0.9982–0.9993`, cosine `0.9991–0.9997`) even as link steepness shifts (`max g'` `3.51 → 5.03` on Mcl-1, `1.63 → 2.29` on Bfl-1); `qPISA` biological replicates agree at `r = 0.9974–0.9997`.
6. **Empirical negative-control suite:** `4G10` antibody strictly below zero (`-0.0074 [-0.0138, -0.0006]`), `11/11` protease controls null (`max ΔR² = +0.0003`), `6/6` `SORTCERY` replicate controls null (`<= +0.000006`), and **`6/6` BH3 inter-paralog contrasts snapping to `<= +0.000004`** even where `+0.0494` additive paralog divergence persists.

---

## 5. Frozen Artifacts & Clean Next Entry Points (If Ever Revived)

- All 8 locked confirmatory files still pass `python3 scripts/verify_promotion_integrity.py` (**8/8 SHA256 parity**).
- If anyone revives this codebase as a pure **calibration & homology-leakage methods note**:
  1. Replace two-stage residual pairwise scoring in `qPISA`/`pTyr-Var` with a tuned joint `MAVE-NN` (`additive-GE` vs. `pairwise-GE`) comparison + strictly-additive bin-permuted null check.
  2. Download NCBI GEO `GSE175942` (`200205_Src-Kinase_{5m,20m,60m}.10000000.tsv.gz`, verified at `14,109–15,484` unique 11-mers per timepoint with `c0 >= 5 & c0+c1 >= 15`) + `PyProBound` `Src_HPLC.tsv` to run the `[E]·t` `β`-invariance test and `ProBound` c-Src interaction-matrix benchmark.
  3. Keep the ~95-allele HLA immunopeptidomics MS-flyability study as a completely separate project.
