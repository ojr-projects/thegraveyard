# Corpse Interaction Profile — `weft-hillclimb__07_weft_radon` (`WEFT-Radon`)

- **Source Remnant:** [`remnants/weft-hillclimb__07_weft_radon/TOMB.md`](../../remnants/weft-hillclimb__07_weft_radon/TOMB.md)
- **Parent Status:** `EXCLUDED_PARTIAL_TRACK` (`weft-hillclimb` stays active; `VAL_DEV`/`VAULT_FINAL` 100% sealed)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings:**
  - `LOO-Radon` (`markov_buf = 3`) rescued *E. coli* `Rend-seq` canonical hairpins (`z_wc = +18.95, p = 2.32e-80`) and *B. subtilis* (`z_wc = +16.24, p = 1.38e-59`), **but failed every `RNAfold`-blind target**:
    - *E. coli* `cUUCGg`: 6-mer `CU[ACGU]CGG` (`FG 91/1348 vs BG 28/1348`, `p = 2.7e-9`), 10-line stem (`G²_D3 = 47.7–82.7`), and `RNAfold` (`50.2–66.4`) matched/beat `LOO-Radon` (`46.56–75.86`).
    - *B. subtilis* `GU-vs-AC` collapsed (`+2.64 → +0.95, p = 0.172` at `s=3..19`); `Mikl 2020` PRF (`N_eff ≈ 1` per viral backbone) lost on `5/8` backbones; *B. subtilis* `ΔnusA` `dd` added `ΔR² = -0.0113` below `RNAfold + U-tract`.
  - Discovered two critical theorems during `AUDIT 1` (`T07-S1..S14`):
    1. **`T07-S1/S3` Mixture Mirage:** Partial alignment (`45–51%`) + positional loop skew (`L1 45% G`, `L4 45% A`) creates fake $H_2$ / `D_3` residuals $\pi(1-\pi)(g-u)(a-u)^\top \neq 0$, causing **`12–73%` (`5–29/40`) false rejections**.
    2. **`T07-S6` Base-Sharing Softmax Bias:** Competitor rungs sharing base `i` or `j` in denominator `Z` induce $\sqrt{N}$ negative `z_wc` bias (`-0.41 → -1.06 → -1.40`).
- **Salvaged Primitive:** **`PRIM-08`** (Amari $H_2$ contrasts `C_WC_INV`, `C_GU_AC_PURE`, `C_GA_CU`, `mask_polyu_3prime_suffix`, plus `T07-S1/S3` & `T07-S6` algebraic diagnostics).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-qec`](weft-qec.md) | **`S05` Exact Rescue:** `weft-qec`'s collider-free fixed-width distant-witness stratification (`PRIM-03`) applied to LOO alignment purity $p_{\text{aln}}^{(-ij)}$ + base-exclusive denominator (`T07-S6`) neutralizes the `12–73%` mixture mirage (`S05`). | `[SYNTHESIS — UNTESTED]` |
| [`09_weft_snapback`](weft-hillclimb__09_weft_snapback.md) | `09_weft_snapback` proved pre-execution that `07_weft_radon`'s `markov_buf = 3` mathematically self-blinds `2–6 bp` `POLQ` hairpins (`0.00–0.50` helper rungs). | `[VERIFIED]` |
| [`Multicollis triage`](Multicollis-maximalis__triage_graveyard.md) | `QEC-08`'s bulk `Pore-C` cell-state Simpson paradox is structurally identical to `T07-S1/S3`'s aligned/unaligned mixture mirage (`L02`). | `[VERIFIED]` |
| [`weft-microbe`](weft-microbe.md) & [`weft-audit`](weft-audit.md) | Shared `Rend-seq` / `ΔnusA` target and shared `RNAfold`/Puffin incumbent ceiling (`L04`). | `[VERIFIED]` |
