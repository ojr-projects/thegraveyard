# Synthesis S03 — Unified Cross-Assay Domain-Shift & Epistasis Mirage Auditor (`[SYNTHESIS — UNTESTED]`)

> **Status:** `[SYNTHESIS — UNTESTED]` — Merges the bitterest false-positive audits from `weft-audit`, `MonoPep`, `Multicollis-maximalis__07_twinpeaks`, and `weft-hillclimb__10_weft_dupguard` into a single **pre-claim certification harness**.

---

## 1. Motivation: Four Separate Ways Epistasis & Sequence Claims Fooled Us (`[VERIFIED]`)

| Failure Mode | Corpse Where It Struck | Measured Mirage Magnitude |
|---|---|---|
| **Two-stage residualization + mixed-scale ridge (`Theorem G7b`)** | [`MonoPep`](../interactions/MonoPep.md) | **`+0.00550` (`58%`)** of `Hs_DPP4` `+0.00950` existed on a zero-epistasis additive null; naive CV inflated `Hck` **`8.0×`** & `4G10` **`6.4×`** |
| **Asymmetric floor censoring across paired environments (`dd`)** | [`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md) | **`51` BH FPs** (`max |z| = 30.02`) comparing `CR9114 H1` (`2.6%` floored) vs `H1_cens89` (`89%` floored) — even `MoCHI3S` gave **`43` FPs** |
| **Multi-triad parity absorption saturation (`P-01`)** | [`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md) | Low-rank monotone link (`r=2`) passes `1` planted triad, breaks under $m \approx 70$ real 3D structural motifs |
| **Plasmid-junction & endogenous domain-shift failure (`STEER_31`)** | [`weft-audit`](../interactions/weft-audit.md) | `HARPE DPR` scored `+0.03425/+0.03874` in-assay (`40%` at `+17/+35` plasmid junctions), **`r = -0.0620`** on endogenous `chr8` PRO-cap |
| **Clonal-jackpot replicate bottlenecks (`NN-RMSE` / `Rep1` CV)** | [`10_weft_dupguard`](../interactions/weft-hillclimb__10_weft_dupguard.md) | `7.67×` overdispersion in `PSERM Rep 1` (`CV 0.840 → 0.979`, `Harm-28` transfer `r = -0.025`; Hamming-1 jackpots `1,270` & `234` reads) |
| **Sub-replicate fluctuations, differential missingness & `8`-cell parity loophole** | [`weft-scalefree`](../interactions/weft-scalefree.md) | `eqFP trial1` hit (`gap=0.00657`) collapsed in `trial2` (`0/286, p=1.0`) & `floor=0.25`; `Omicron REGN10987` (`72.3%` missing) fired `p=0.026 -> 1.0`; `U-S34` missed `δ < a/2` |
| **Post-link noise collapse (`N7–N9`) & `DATA_QC` Regime-4 pre-filter** | [`09_scalefree_me`](../interactions/Multicollis-maximalis__09_scalefree_me.md), [`10_scalefree_sga`](../interactions/Multicollis-maximalis__10_scalefree_sga.md) | Inverse transforms (`RankINT`, `BoxCox`, `InvTrans`) exploded **`0.870–1.000`** on `N7–N9` post-link/floor nulls; `WLS-ForwardSIM` (`PRIM-17`) held **`0.010–0.037`** (`ARE 2.45×`), while clean yeast screens failed `π_floor >= 15%` / `τ >> 0` gating |

---

## 2. Six Mandatory Suite Checks in `S03` (`[SYNTHESIS — UNTESTED]`)

Any new epistasis, variant-effect, or differential-interaction (`dd`) pipeline must pass **all 6 automated adversarial gates** implemented in Go (`PRIM-12`, `~10–16×` faster than Python):

1. **Gate A — Synthetic Post-Link & Additive-SIM Nulls (`PRIM-02`, `PRIM-13`, `PRIM-17`):**
   - Benchmark candidate models against both additive-SIM (`y_null = min(g_SIM(phi_SIM) + e_perm, 0)`) AND `N7–N9` post-link/35%-floor nulls (which expose `0.870–1.000` `RankINT`/`BoxCox` collapse vs `PRIM-17` `WLS-ForwardSIM` `0.010–0.037`), plus verify Regime-4 `DATA_QC` (`π_floor >= 15%` or `τ >> 0`) before pitching scale-free forward modeling on real cohorts.
2. **Gate B — Asymmetric Floor-Censoring & Missingness Sweep (`PRIM-13`, `weft-scalefree` `v08`):**
   - Clone Environment A (`< 5%` censored) into synthetic Environment B (`85–90%` floor-censored on identical genotype truth) AND sweep outcome-dependent non-binder imputation (`drop` vs `uniform floor`); require **`0` BH false positives**.
3. **Gate C — Multi-Triad (`m = 50–70`) Capacity Stress Test (`P-01`):**
   - Inject `50` sparse 3D-like Jordan/bilinear couplings under realistic Rank-1/Rank-2 global epistasis; report true contact precision AND verify global-epistasis model neither absorbs real contacts nor leaks non-contact curvature (banned: relying on `U-S34` marginal 8-cell parity dominance alone).
4. **Gate D — Context Projection & Assay-Boundary Integrity (`PRIM-01`, `PRIM-14`):**
   - Apply `Floor 1A` `[order1, C_12df]` QR orthogonalization + **position-stratified junction audit** (`±50 bp` near vector/primer/UMI boundaries) + **unseen endogenous locus transfer** before any claim scales beyond plasmid/synthetic `DEV`.
5. **Gate E — Biological Replicate Ceiling & Discordance Check (`10_weft_dupguard`, `weft-scalefree` `v08`):**
   - Compute empirical replicate noise ceiling $R^2_{\text{rep}}$ (`repa/b/c`, `trial1 vs trial2`), Kish $N_{\text{eff}}$, `>= 5` seeds (`n_boot >= 1000`), and `rev_sp` decoy-flag integrity (`MonoPep` `isDecoy` check) before claiming residuals.
6. **Gate F — Pre-`AUDIT 1` Matched-`N` Internal Shadow Vault & Single-Salt Rule (`weft-scalefree` `Option 1`):**
   - Require `>= 80%` recovery across `K >= 5` disjoint held-out-sized slices inside `DEV` using one single immutable split salt (`GOVERNANCE_LESSONS_WEFT_SCALEFREE.md`).
