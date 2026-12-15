# `TOMB.md` — `Multicollis-maximalis__05_del_synergy`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Phase-0 Fast-Kill Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/05_del_synergy`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__05_del_synergy`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/05_del_synergy` (`PORT_DEL_SYNERGY`, ported Rank 1 `XD1 -> XD2` from `weft-hillclimb/workspaces/tier2_lab/PRIORITY_QUEUE_2026-12-07.md`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c`
- **Kill Date & Category:** `2026-12-15` | `PRE_EXEC_KILL` (`Phase 0 Post-Harvest Field Sense-Check`, O.J.R. approved)
- **Original Footprint:** `32,054` bytes (`~31.3 KB`; `KILL_REPORT.md`, `LAB_NOTEBOOK.md`, `LITERATURE_INDEX.md`, `README.md`, `STATUS.md`)
- **Vault Status:** `100% VIRGIN / 0 outcomes touched / 0 vault splits created / 0 multi-GB .parquet files downloaded` (`heldout/*dna.csv` `kd` values never read)
- **Salvage Classification:** `NO_VIABLE_SPINOFF` on barcode-only `XD1 -> XD2`; `KinDEL` (`kindel_ddr1_mapk14_del`) marked `RICH_RESIDUAL` and `CA-DEL` (`cadel_ca_multitarget_del`) marked `OPEN_OPPORTUNITY`
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Original Premise:** Compute DNA-encoded library (`DEL`) synthon synergy (`XD1`) and cross-target differential selectivity (`XD2`: `DDR1` vs `MAPK14`) directly from pooled barcode sequencing counts using conditional-binomial log-odds, aiming to identify synergistic disynthon building-block pairs and selective target binders without ML structure models.
- **Planned Algebraic Operators (`v0.0` Blueprint):**
  - Target-vs-NTC disynthon excess over additive monomer marginals (`XD1`): contrast $\log \text{OR}(A_i, B_j \mid \text{target})$ against marginal enrichment of $A_i$ and $B_j$.
  - Cross-target triple-difference (`XD2`): $\Delta\Delta\log\text{OR} = \text{XD1}_{\text{DDR1}} - \text{XD1}_{\text{MAPK14}}$ intended to cancel shared library synthesis yield and DNA-tag PCR amplification skew.
- **Phase-0 Falsification Gate:** Mandatory Opening-`SANDBOX` Literature Harvest (`9` converted full-text papers + `deldenoiser`/`kindel` code + non-outcome `KinDEL` S3 schema metadata) before downloading `~24 GB` `.parquet` files or writing Rust/C++ solvers. Verdict: **`WRONG CORNER`** -> Fast-Kill.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Planned Primary Corpora (Zero Outcomes Touched / 100% Virgin):**
  - **`KinDEL` (`s3://kin-del-2024/data`, Chen et al. *ICML* 2025, `arXiv:2410.08938`):**
    - Verified via non-outcome `reacted_{a,b,c}.csv`: `377 × 1,127 × 190 = 80,727,010` enumerated 3-cycle `(A, B, C)` compounds (published as `378×1128×191`).
    - Full `.parquet` sizes: `DDR1` (`6.78 GB`), `MAPK14` (`6.91 GB`), third untouched target `BCA` (`Bovine Carbonic Anhydrase II`, `6.75 GB`), plus `3.89 GB` Uni-Dock 3D poses (`6FEX` DDR1; 5 MAPK14 PDBs).
    - Biophysical off-DNA heldout panels (`Tables 1–2` / `Appendix B`): only **`n = 33` (`MAPK14`)** and **`n = 49` (`DDR1`)** in-library compounds selected separately per target, with **no paired cross-target `(K_d^DDR1, K_d^MAPK14)` selectivity matrix**.
  - **`CA-DEL` (`arXiv:2605.07439`, Zenodo `17656024`, He et al. 2026):**
    - Pairs `CAS-DEL` (`127.5k` compounds screened identically on anti-target `CAII` vs cancer target `CAXII`) and `DOS-DEL-1` (`108.5k` `CAIX`) with 3D SMINA pose ensembles and **`12,408` ChEMBL $K_i$** ground-truth measurements (`N = 6,396 CAII`, `3,323 CAIX`, `2,689 CAXII`, `valid.zip` `275.61 MB`).
- **Vault State:** None instantiated (`0` split files). Under 3-way splitting (`DEV`/`VAL_DEV`/`VAULT_FINAL`), `KinDEL`'s `n = 33` / `49` off-DNA compounds compress to `~11–16` compounds per vault (fatal `M4-pre` power cliff).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

No solver code was written (`scripts/`, `splits/`, `results/` contain only `.gitkeep`). To reconstruct the Phase-0 field audit, consult [`LITERATURE_INDEX.md`](../../Multicollis-maximalis/workspaces/05_del_synergy/LITERATURE_INDEX.md) and [`LAB_NOTEBOOK.md`](../../Multicollis-maximalis/workspaces/05_del_synergy/LAB_NOTEBOOK.md).

**Non-Obvious DEL Chemistry & Sampling Traps Discovered:**
1. **`KinDEL` 3-Cycle `AB` Truncation-as-"Synergy" Degeneracy:** `PORT_DEL_SYNERGY.md` falsely assumed `KinDEL` was a 2-cycle `(A_i, B_j)` library. In a 3-cycle `(A, B, C)` split-and-pool synthesis (`377 × 1,127 × 190`), whenever cycle-3 coupling fails for an intermediate `(A_i, B_j)`, the uncoupled `AB` side-product carries all `190` distinct `C_k` DNA barcodes and enriches across every `C_k` tag. Pure barcode-count `XD1` therefore mistakes truncated `AB` partial-product binding for cooperative `AB` synergy—and if truncated `AB` preferentially binds `DDR1` over `MAPK14`, `XD2` fails to cancel it!
2. **`{target}_1M.parquet` Truncation Bias:** The convenient `~102 MB` `1M` slices (`ddr1_1M.parquet` vs `mapk14_1M.parquet`) take top-1M compounds by count *separately per target*, so `ddr1_1M != mapk14_1M`, manufacturing fake cross-target exclusivity unless downloading full `~20.4 GB` `.parquet` files (`OPEN_BULKY`).

---

## 5. Verified Quantitative Results & Audit Ledger

No local compute was run on outcomes (`0` outcome rows downloaded). Incumbent field benchmarks verified from literature:

| Incumbent | Model & Likelihood | Verified Performance / Coverage |
|---|---|---|
| **Kómár & Kalinić (`deldenoiser`, *ACS Comb. Sci.* 2020)** | Convex `L1` dispersed-Poisson GLM over all $2^C$ full + truncated (`null-block`) synthons `(A, B, C, AB, AC, BC, ABC)` | Integrates out full-cycle fitness $F_r$ using pre-selection tag imbalance $\hat b_{c, r_c}$ & yields $Y_{c, r_c}$ |
| **Faver et al. (`PMC6372980`) & Wellnitz et al. (`DELi`, `PMC11888370`, 2026)** | Sampling-depth-invariant binomial normalized $z$-scores + Agresti–Coull 95% CIs | Standardizes mono/di/tri-synthon Target-vs-NTC and Target-vs-Target contrasts |
| **Chen et al. (`DEL-Compose`, *JCIM* 2024; `KinDEL`, *ICML* 2025)** | Latent `{a, b, c, ab, ac, bc, abc}` reactions + `seq_load` + `seq_matrix` in `ZIP`/`ZIGP` | Off-DNA Spearman **`ρ = 0.766` (`MAPK14` cluster)** & **`0.509` (`DDR1` random)** vs raw `Counts` (`0.353 / 0.355`) and `Poisson` (`0.166 / 0.441`) |
| **He et al. (`CA-DEL`, *arXiv:2605.07439*, 2026)** | `DEL-Dock` / `DEL-Ranking` on `CAS-DEL` + `DOS-DEL-1` + `12,408` ChEMBL $K_i$ | Cross-target `SubSp = -0.085 to -0.277` and inverts cross-target (`+0.065`) — **unsolved 3D selectivity gap** |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Why Killed:** Barcode-count-only `XD1 -> XD2` repeats Cycle 1's pure-debiaser failure mode against `deldenoiser` (2020), `DELi` (2026), and `DEL-Compose`/`KinDEL` (2024–2025), conflates 3-cycle `AB` truncation with cooperativity, and hits a fatal `n = 33 / 49` unpaired off-DNA `M4-pre` wall.
- **Anti-Pattern:** Treating a `3`-cycle DNA-encoded library as a `2`-cycle disynthon table without modeling truncated intermediates `(A, B, C, AB, AC, BC)`.
- **Salvage Leads Logged in Atlas (Untouched):**
  - `NO_VIABLE_SPINOFF` on barcode-only `XD1 -> XD2`.
  - Future GPU/3D-ML track (`CA-DEL` `Zenodo 17656024` + `KinDEL` `3.89 GB` poses + `BCA`): test paired-target `CAII` vs `CAXII` count calibration inside a 3D SMINA pose model to fix `DEL-Dock`'s cross-target inversion (`SubSp < 0`).

---

## 7. Resurrection Conditions & First Steps

Resurrect **only** under a **3D-structure-coupled paired selectivity architecture** on `CA-DEL` + `KinDEL`:
1. Begin with a `<= 15 min` metadata-only check on `CA-DEL`'s `valid.zip` (`275.61 MB`) to quantify exact paired `CAII ∩ CAXII` ChEMBL $K_i$ overlap (`N_eff >= 100` matched pairs needed).
2. Model all $2^C$ full + truncated synthon reaction states explicitly alongside 3D protein-ligand poses rather than `2`-cycle marginal odds ratios.
