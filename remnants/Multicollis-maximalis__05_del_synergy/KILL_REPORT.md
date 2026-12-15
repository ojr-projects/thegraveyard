# Kill Report (`05_del_synergy`)

- **Track:** `05_del_synergy` (`PORT_DEL_SYNERGY`) — KinDEL Synthon Synergy (`XD1`) & Cross-Target Selectivity Triple-Difference (`XD2`)
- **Lead Brief:** [`docs/triage/ported_weft_tier2/PORT_DEL_SYNERGY.md`](../../docs/triage/ported_weft_tier2/PORT_DEL_SYNERGY.md)
- **Final Status:** **`DROPPED` (Phase 0 Post-Harvest Field Sense-Check Fast-Kill)**
- **Kill Date:** `2026-12-15` (O.J.R. approved)
- **Vault & Outcome Exposure:** **`0` outcomes touched; `0` vault splits created; `0` multi-GB `.parquet` files downloaded (`heldout/*dna.csv` `kd` values never read; `DEV` / `VAL_DEV` / `VAULT_FINAL` never instantiated)**
- **Primitives Built / Counter:** `0` (`NOVEL_METHOD_COUNTER` unchanged)

---

## 1. Kill Anatomy (Why Fast-Killed at Phase 0)

1. **Direct Incumbent Overlap (`XD1`) & Cycle-1 Pure-Debiaser Trap:**
   - **Kómár & Kalinić (`deldenoiser`, *ACS Comb. Sci.* 2020)** already fit a convex `L1`-regularized dispersed-Poisson GLM over all $2^C$ full-cycle and truncated (`null-block`) synthon compositions (`A, B, C, AB, AC, BC, ABC`) using pre-selection tag imbalance ($\hat{b}_{c,r_c}$) and cycle yields ($Y_{c,r_c}$), analytically integrating out full-cycle fitness $F_r$.
   - **Faver et al. (`PMC6372980`, *ACS Comb. Sci.* 2019)** and **Wellnitz et al. (`DELi`, *J. Cheminform.* 2026, `PMC11888370`)** already standardize sampling-depth-invariant binomial normalized $z$-scores with Agresti–Coull 95% CIs across mono/di/tri-synthons for parallel Target-vs-NTC and Target-vs-Target comparisons.
   - **Chen et al. (`DEL-Compose`, *JCIM* 2024, `arXiv:2310.13769`)** and **Chen et al. (`KinDEL`, *ICML* 2025, `arXiv:2410.08938`)** already embed `{a, b, c, ab, ac, bc, abc}` latent reactions + `seq_load` + `seq_matrix` + replicate factors inside a `ZIP`/`ZIGP` count likelihood, achieving off-DNA Spearman $\rho = 0.766$ (`MAPK14` cluster) and $0.509$ (`DDR1` random) vs. raw `Counts` ($0.353 / 0.355$) and `Poisson` enrichment ($0.166 / 0.441$). A barcode-count-only `XD1 -> XD2` score cannot generalize out-of-library and falls squarely into Cycle 1's `0 / 9` pure-debiaser failure mode.
2. **Truncation-as-"Synergy" Degeneracy in 3-Cycle DELs:**
   - Verified via `reacted_{a,b,c}.csv` (`377 × 1,127 × 190 = 80,727,010` compounds, published as `378×1128×191`) that `KinDEL` is a **3-cycle `(A, B, C)` library**, not a 2-cycle `(A_i, B_j)` disynthon library as stated in `PORT_DEL_SYNERGY.md`.
   - When cycle-3 coupling fails for an `(A_i, B_j)` intermediate, truncated `AB` side-products carry `190` distinct `C_k` DNA barcodes and light up across `C_k`, generating massive `AB` disynthon excess over `A` and `B` marginals. Thus `XD1` conflates truncated `AB` partial-product binding with cooperative `AB` synergy, and if a truncated `AB` binder preferentially binds `DDR1` over `MAPK14`, `XD2` (`DDR1 - MAPK14`) fails to cancel it.
3. **Fatal `M4-pre` Off-DNA Validation Bottleneck & `1M` Slice Bias:**
   - `KinDEL` Tables 1–2 and Appendix B show biophysical validation covers only **`n = 33` (`MAPK14`)** and **`n = 49` (`DDR1`)** in-library off-DNA compounds, **selected separately per target** from top ML-predicted hits + Butina clustering, with no paired cross-target `(K_d^DDR1, K_d^MAPK14)` selectivity panel. Splitting `n = 33`/`49` into `DEV / VAL_DEV / VAULT_FINAL` leaves `~11–16` compounds per vault—an immediate Matched-$N$ Shadow-Vault Power Gate failure.
   - The fast `~102 MB` `{target}_1M.parquet` files are top-1M-by-count slices **per target** (`ddr1_1M ≠ mapk14_1M`), creating severe truncation/selection bias unless pulling the full `6.78 GB` (`DDR1`) + `6.91 GB` (`MAPK14`) (+ `6.75 GB` `BCA`) Parquets (`OPEN_BULKY`).

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Vault Hygiene Disclosure:** **`0%` `DEV` exposure.** Zero outcome columns, read counts, or `kd` tables were downloaded or inspected; all `KinDEL` and `CA-DEL` datasets remain `100%` unconsumed for any independent future track.
- **On barcode-count-only `XD1 -> XD2` (`KinDEL`):** **`NO_VIABLE_SPINOFF`** for pure barcode-index conditional-binomial synergy/selectivity on `KinDEL` alone.
- **On `KinDEL` (`kindel_ddr1_mapk14_del`, `RICH_RESIDUAL`) + `CA-DEL` (`cadel_ca_multitarget_del`, `OPEN_OPPORTUNITY`):** Two genuine structural/selectivity resources remain untouched and unexploited by pure 2D/count baselines (logged for potential future GPU/3D-ML triage, not auto-launched here):
  1. **`KinDEL` Unused 3D Poses & 3rd Target (`BCA`):** `s3://kin-del-2024/data` includes `3.89 GB` of Uni-Dock 3D poses (`6FEX` DDR1; 5 MAPK14 PDBs) plus `bca.parquet` (`6.75 GB`, Bovine Carbonic Anhydrase II) untouched by `Chen 2025`'s 2D paper baselines.
  2. **`CA-DEL` Multi-Target Selectivity + `12,408` ChEMBL $K_i$ Ground Truth (`arXiv:2605.07439`, Zenodo `17656024`):** Pairs `CAS-DEL` (`127.5k` compounds screened identically on anti-target `CAII` vs. cancer target `CAXII`) and `DOS-DEL-1` (`108.5k` `CAIX`) with 3D SMINA pose ensembles and **`N = 6,396` (`CAII`), `3,323` (`CAIX`), and `2,689` (`CAXII`) ChEMBL $K_i$ compounds**, where `DEL-Dock`/`DEL-Ranking` still stall at `SubSp = -0.085 to -0.277` and invert cross-target (`+0.065`). A future **3D/structure-coupled selectivity calibration** track could test whether paired-target count calibration inside a 3D/compositional model fixes cross-target rank inversion—starting with a `<= 15 min` metadata check of paired `CAII ∩ CAXII` ChEMBL $K_i$ overlap in `valid.zip` (`275.61 MB`).
