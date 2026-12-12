# Corpse Interaction Profile — `weft-hillclimb__10_weft_dupguard` (`WEFT-DupGuard`)

- **Source Remnant:** [`remnants/weft-hillclimb__10_weft_dupguard/TOMB.md`](../../remnants/weft-hillclimb__10_weft_dupguard/TOMB.md)
- **Parent Status:** `EXCLUDED_PARTIAL_TRACK` (`weft-hillclimb` stays active; `UTILITY_ONLY_DEFERRED`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved:** [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L06`](../laws/L06_primal_vs_dual_algebra_and_domain_fit.md).
- **Exact Findings (`347bedae` review):**
  - Quantified real PCR duplicates & clonal jackpots across active tracks: `22%–81%` in `02_weft_fiber` targeted `DAF-seq` (`NN-RMSE` valley `0.10–0.14`), and `7.67×` overdispersion in `06_weft_protdd` `PSERM Rep 1` (`CV 0.840 → 0.979`, killing `Harm-28` transfer `r = -0.025`; Hamming-1 jackpots `FGRRTAAY` `1,270` reads & `YGRRTAAY` `234` reads).
  - Proved standalone dedup fails because: (1) Stergachis (*Nat Biotech* 2025), `Fiber-seq`/`ONT-SMF`, `DiMSum`, `Rosace`, `Preseq`, `DADA2` own the field; (2) single-molecule fiber collision splits cleanly along $L_{\text{eff}} D_{\text{KL}} \gtrless \ln N_{\text{true}}$ (`33.9 >> 6.91` open majority-vote consensus vs `2.75 << 7.60` closed collapse); (3) single-rep discrete libraries (`6^8`) are non-identifiable and smoothness smoothing erases true epistasis (`B^perp SKAT`).
- **Salvaged Primitive:** Compact `~150 LOC` helper (`NN-RMSE` valley + majority-vote consensus + openness-stratified $L_{\text{eff}} D_{\text{KL}}/\ln N$ collision check + multi-rep discordance screen).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`weft-qec`](weft-qec.md) + [`weft-microbe`](weft-microbe.md) | **`S04` Single-Molecule Fiber Auditor:** `10_weft_dupguard`'s `NN-RMSE` valley + $L_{\text{eff}} D_{\text{KL}}/\ln N$ guard aborts unidentifiable closed chromatin before `weft-microbe` (`1B`) & `weft-qec` (`PRIM-04`) test ternary co-modification (`S04`). | `[SYNTHESIS — UNTESTED]` |
| [`MonoPep`](MonoPep.md) + [`07_twinpeaks`](Multicollis-maximalis__07_twinpeaks.md) | `PSERM` jackpot bottlenecks complement `MonoPep` naive-CV (`8.0×`) and `07_twinpeaks` asymmetric-floor checks inside **`S03`** Gate E ([`S03`](../syntheses/S03_cross_assay_domain_shift_auditor.md)). | `[SYNTHESIS — UNTESTED]` |
| [`eccdna_investigation`](eccdna_investigation.md) | Quantifies RCA/PCR overdispersion pitfalls (`WT1HS vs WT2HS max_T = 117.1`) relevant to `ecDNA` amplification QC. | `[VERIFIED]` |
