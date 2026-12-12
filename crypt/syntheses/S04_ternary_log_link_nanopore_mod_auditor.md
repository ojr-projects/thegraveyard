# Synthesis S04 — Ternary-State & Log-Link Stratified Single-Molecule / Nanopore Mod Auditor (`[SYNTHESIS — UNTESTED]`)

> **Status:** `[SYNTHESIS — UNTESTED]` — Recombines `weft-qec` (`{0,1,leaked}` `2×3³` IPF + Schur LRT), `weft-microbe` (`1B` log-additive G-drift discovery), `weft-hillclimb__02_weft_fiber` (`2.43 ms` `u64 POPCNT`, tilted conditional $2^3$ Fisher, `fixed_width` external-flank binning, Sliding-Nucleosome Leakage Theorem), and `weft-hillclimb__10_weft_dupguard` (`DAF-seq` PCR fiber valley + identifiability limit).

---

## 1. Cross-Domain Matchmaking (`[VERIFIED]` Premise → `[SYNTHESIS — UNTESTED]` Wiring)

1. **`weft-qec` solved ternary missing/corrupted state stratification (`PRIM-04`):** In QEC, qubits enter an uninformative `leaked` state alongside `{0, 1}`. `weft-qec` wrote a `C99 u64 POPCNT` **`2×3³` IPF / CMH** solver (directly inherited from `02_weft_fiber` `PRIM-16`!) preserving all three states cleanly across distant-witness strata without collapsing `leaked` into `0` or dropping reads asymmetrically (which creates collider bias!).
2. **`02_weft_fiber` proved physical chromatin-wave traps (`PRIM-16`):** Targeted `DAF-seq` PCR dedup starved `N_uniq` (`242–1,388`), while sliding nucleosomes & `200 bp` array waves (`ACF = -0.97, +0.96, -0.94`) caused equal-quantile valley-straddling and an outer-flank collider cavity (`+0.72 k_B T / 69% FPR`), curable on **unamplified `ONT-SMF` (`E-MTAB-14663`)** using `fixed_width` external binning + 4th-site phase mixture controls.
3. **`weft-microbe` (`1B`) uncovered probability-scale composition artifacts:** An apparent **`dR2 = +0.44297`** Nanopore modification interaction completely vanished under a **log-additive nucleotide composition link** ($R^2 = 0.457$ total, `0.373` explained by a 3-parameter cubic in local G-count `±15 nt`, rising `0.014 → 0.46` across `3 → 15` G's).
4. **`10_weft_dupguard` quantified hidden PCR duplicates in `DAF-seq`:** Targeted single-molecule chromatin deamination fibers carry `22%–81%` PCR duplicates (`NN-RMSE` valley `0.10–0.14`) and obey $L_{\text{eff}} \cdot D_{\text{KL}}(\delta_{\text{intra}} \| \delta_{\text{inter}}) \gtrless \ln N_{\text{true}}$.

---

## 2. How `S04` Unifies Them (`[SYNTHESIS — UNTESTED]`)

Single-molecule chromatin (`ONT-SMF` / `Fiber-seq` / `DAF-seq`) and direct-RNA Nanopore modification studies (`m6A`, `Psi`, `5mC`) suffer the **exact same three pathologies simultaneously**:
- Basecaller probability thresholding creates an indeterminate/low-confidence middle zone (**`leaked` state** between `0` unmethylated and `1` methylated!).
- Local G/C or motif polymerase kinetics shift marginal modification rates multiplicatively (**log-additive drift**, [`Law L01`](../laws/L01_monotone_curvature_and_residualization_mirages.md)).
- PCR amplification or read-quality heterogeneity creates duplicate read families and read-level mixture confounding (**[`Law L02`](../laws/L02_alignment_and_mixture_confounding.md)**).

### Unified `S04` Pipeline (`C99 u64` Bitplane Speed)
1. **Fiber QC (`10_weft_dupguard` `~150 LOC` helper):** Compute `NN-RMSE` curve on PCR-amplified fibers; run majority-vote consensus inside duplicate families when $L_{\text{eff}} D_{\text{KL}} > 2 \ln N$, and **abort closed heterochromatin regions** where $L_{\text{eff}} D_{\text{KL}} \le \ln N$.
2. **Ternary State Encoding (`weft-qec` `PRIM-04`):** Encode each candidate base/footprint site on a read as **`{0 (confident unmod), 1 (confident mod), L (ambiguous/no-call/low-QV)}`** using bitplanes rather than hard thresholding or dropping missing bases.
3. **Log-Additive Base-Composition Null + Distant-Witness Stratification (`weft-microbe` + `weft-qec` `PRIM-03`):**
   - Fit local sequence log-rate background (cubic G/C count in `±15 nt` on complementary log-log / log-odds link) **before** forming residual `2×3³` IPF tables.
   - Stratify reads into fixed-width bins using **read-level global mod rate on distant flanks (`±200–500 bp`, zero overlap with tested triple)** to eliminate cell-cycle / chromatin-openness Simpson heterogeneity.

---

## 3. Kill Criteria (`[SYNTHESIS — UNTESTED]`)

- Any `k >= 2` or `k = 3` chromatin/mod coupling that vanishes under (a) cubic G/C log-link offset OR (b) distant-flank fiber openness stratification, OR sits in closed chromatin with $L_{\text{eff}} D_{\text{KL}} / \ln N < 1.5$ or $\mathbb{E}[n_{111}] < 20$ (`02_weft_fiber` bound), is killed at Gate 0.
