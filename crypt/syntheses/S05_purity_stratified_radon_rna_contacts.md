# Synthesis S05 — Purity-Stratified Base-Exclusive `LOO-Radon` for Non-Canonical RNA Contacts (`[SYNTHESIS — UNTESTED]`)

> **Status:** `[SYNTHESIS — UNTESTED]` — Exact mathematical marriage between `weft-hillclimb__07_weft_radon` (`radon_v03_engine.py`), `weft-qec` (`CANONICAL_ACT_EDGES` collider-free fixed-width stratification), and `weft-microbe` (`3A/3C` saturation lessons).

---

## 1. Exact Diagnosis of Why `07_weft_radon` Broke & How `weft-qec` Fixes It (`[VERIFIED]` Problem → `[SYNTHESIS — UNTESTED]` Solution)

`07_weft_radon` died despite a mathematically crisp Amari $H_2$ influence engine (`PRIM-08`) because of **two explicit defects audited in `T07-S1/S3` and `T07-S6`**:
1. **`T07-S1/S3` Mixture Mirage (`12–73%` FP rate):** When `LOO-Radon` aligned only `45–51%` of sequences (vs `37.5%` chance), pooling aligned stems ($\pi$) with misregistered background ($1-\pi$) induced spurious pairwise $H_2$ & `D_3` residuals $\pi(1-\pi)(g-u)(a-u)^\top \neq 0$ whenever flanking loop marginals differed (`L1 45% G`, `L4 45% A`).
2. **`T07-S6` Base-Sharing Softmax Bias (`-1.40` z-bias):** Competitor anti-diagonals $c'$ inside denominator $Z$ shared base `i` or `j` with target `(i, j)`.
3. **Wrong Biological Target (`L04`):** Testing canonical `cUUCGg` hairpins & *E. coli* `Rend-seq` terminators was `RNAfold`-redundant (`AUC ~ 0.90`, 6-mer `p = 2.7e-9`).

---

## 2. Three-Part Algebraic Repair (`[SYNTHESIS — UNTESTED]`)

1. **Base-Exclusive Softmax Denominator (`T07-S6` Fix):** For target pair $(i, j)$ on register $c = i+j$, exclude from denominator $Z_{ij}$ *both* the Markov buffer $|c' - c| \le 3$ **and** every competitor rung sharing index $i$ or index $j$ (eliminating the $\sqrt{N}$ negative normalizer bias).
2. **Distant-Witness Purity Stratification (`weft-qec` `PRIM-03`):**
   - Partition cohort sequences into **fixed-width bins** of alignment purity $p_{\text{aln}}^{(-ij)}$ computed *strictly from the LOO flanking stems* (zero overlap with tested pair `(i,j)` — collider-free!), and evaluate `C_WC_INV`, `C_GU_AC_PURE`, `C_GA_CU` (sheared `G·A` pairs!), and `C_CG_ORIENT` **within-stratum via CMH / Schur profile LRT**, eliminating $\pi(1-\pi)$ mixture variance.
3. **Target Strictly `RNAfold`-Blind Domains (`L04`):**
   - Enforce a hard `RNAfold + 6-mer` residual baseline (`M_base = RNAfold_MFE + 3'-polyU_suffix + k-mer`).
   - Test **only** high-$N$ non-canonical / tertiary RNA families (`N >= 2,000` independent clusters — *not* `Mikl` `N_eff = 1` per viral backbone!): e.g. large covariation-annotated Rfam/ribozyme/`G·A` kink-turn ensembles conditioning out canonical Watson–Crick stems via `RNAfold`.

---

## 3. Mandatory Gate-0 Null Suite (`[SYNTHESIS — UNTESTED]`)

1. Run `T07-S1/S3` adversarial benchmark (`45%` aligned + `L1 45% G / L4 45% A` loop skew): require **FWER <= `0.05`** across `40` replicates (down from `12–73%` in unstratified `LOO-Radon`).
2. Run `T07-S6` `N = 6,400` pure i.i.d. background null: require `mean z_wc ∈ [-0.15, +0.15]` (eliminating `-1.06` normalizer drift).
3. Verify zero shared samples between Pillar A `VAL_DEV` and Pillar B `DEV` (fixing `T07-S7` split collision).
