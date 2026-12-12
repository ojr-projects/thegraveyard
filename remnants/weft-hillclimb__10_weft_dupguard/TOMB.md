# TOMB — `weft-hillclimb` / `10_weft_dupguard` (`WEFT-DupGuard`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `weft-hillclimb` (`git@github.com:ojr-projects/weft-hillclimb.git`, `HEAD` `a886e646ad5eb59778b1853a74384a9b490afa80`) |
| **Source Subpath** | `workspaces/tier2_lab/10_weft_dupguard/` + `tracks/10_weft_dupguard.md` |
| **Kill / Reclassification Date** | `2026-12-05` (independent review `347bedae`) |
| **Kill Category** | `UTILITY_ONLY_DEFERRED` (Standalone Climbability `5.5 / 10`, Standalone Upside `2.5 / 10`, Shared Helper Value `8.0 / 10`; `0` code written) |
| **Vault / Split Status** | `N/A` (no data touched) |
| **Source Footprint** | `2,139` bytes (`UTILITY_ONLY.md`) + `tracks/10_weft_dupguard.md` |
| **Remnant Footprint** | `remnants/weft-hillclimb__10_weft_dupguard/TOMB.md` + `UTILITY_ONLY.md` (~6 KB) |

---

## 2. Scientific Premise & Identifiability Limits

Proposed a universal UMI-free sequence-space duplicate deconvolution & Kish $N_{\text{eff}}$ estimator motivated by three empirical duplicate mirages:
1. `02_weft_fiber`: `22%–81%` hidden PCR amplification duplicates in targeted `DAF-seq` (bimodal `NN-RMSE` valley at `0.10–0.14`).
2. `06_weft_protdd`: `7.67×` clonal-jackpot overdispersion in `PSERM` Emibetuzumab Round-3 `Rep 1` (inflating within-`Rep 1` CV `0.840 → 0.979`, killing cross-replicate `Harm-28` transfer `r = -0.025`).
3. `05_weft_ribo` / `eccdna_investigation`: batch overdispersion (`WT1HS vs WT2HS max_T = 117.1`) and RCA duplicates.

### Why Closed as a Standalone Track (`347bedae`)
1. **Not a WEFT primitive & crowded 2024–2026 incumbents:** Stergachis et al. (*Nat Biotech* 2025) published natural-UMI deamination dedup for `DAF-seq`; `Fiber-seq` & `ONT-SMF` (2026) are PCR-free; `DiMSum` (2020) and `Rosace` (2024) own DMS bottleneck/overdispersion; `Preseq`, `DADA2`, `CD-HIT`/`MMseqs2` own the rest.
2. **Fiber Identifiability Chasm:** Single-molecule fiber separation is governed by $L_{\text{eff}} \cdot D_{\text{KL}}(\delta_{\text{intra}} \| \delta_{\text{inter}}) \gtrless \ln N_{\text{true}}$ — either a trivial $9\sigma$ empty chasm in open `DAF-seq` (`33.9 >> 6.91`, where majority-vote consensus strictly beats Kish weighting) or information-theoretic collapse + state-dependent closed-fiber false merges (`2.75 << 7.60` at $p = 0.05$).
3. **Discrete Library Non-Identifiability (`PSERM` `6^8`):** Single-replicate UMI-free discrete libraries are provably non-identifiable; neighborhood-smoothness filtering deletes true stereospecific epistasis (`B^perp SKAT`) AND is fooled by real `PSERM Rep 1` jackpots (`FGRRTAAY` `1,270` reads & `YGRRTAAY` `234` reads — Hamming distance 1 apart!).

---

## 3. Datasets, 4. Blueprint, 5. Results, 6. Salvage, 7. Resurrection

- **Deferred Shared Helper Scope (~150 LOC if ever needed):** Automatic 2-component `NN-RMSE` valley + majority-vote consensus + openness-stratified collision risk diagnostic ($L_{\text{eff}} D_{\text{KL}}/\ln N$) for PCR-amplified single-molecule fibers (`02_weft_fiber`), and a multi-replicate discordance diagnostic for combinatorial DMS.
- **Resurrection:** Do **not** spin as a standalone paper; reuse strictly as an internal ~150-LOC QC helper when ingesting UMI-free PCR-amplified fiber data.
