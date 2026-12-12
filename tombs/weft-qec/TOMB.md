# TOMB — `weft-qec` (`WEFT-QEC`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-qec` (`ojr-projects/weft-qec`) |
| **GitHub Remote** | `git@github.com:ojr-projects/weft-qec.git` |
| **Compacted `HEAD` SHA** | `04dfaf45e2ba058fc201964537c6d2dc283cf59a` (`2026-12-11T11:48:35+00:00`) |
| **Upstream Lineage** | Promoted from `ojr-projects/weft-hillclimb` Track `12_weft_qec` at `15e04c8` (`AUDIT 3 VERIFIED` at `a92e7de`) |
| **Kill / Park Date** | `2026-12-11` |
| **Kill Category** | `STRATEGIC_PARKED` (archived technical note; `AUDIT 1–3`, external OOD transfer, `R1–R9` upgrades, and `R6 Route A` decoding all passed cleanly, parked for strategic domain-fit reasons) |
| **Vault / Split Status** | `DEV` (`r01..r70` open), `VAL_DEV` (`r90..r150` spent `AUDIT 2`), `VAULT_FINAL` (`r170..r250` spent `AUDIT 3` + post-confirmatory `R6`); Sycamore `6804040` `d5` & 72Q `d29` rep evaluated post-confirmatory (`dc05636`→`30fb235`); **`72Q` surface-code archives (`set1`, `set2`) = 100% PERMANENTLY SEALED (`0` files)** |
| **Frozen Integrity Lock** | `21/21` SHA256 confirmatory lock checks intact via `scripts/verify_promotion_integrity.py` (`LOCK_SHA256.txt` + `LOCK_VAULT_FINAL_SHA256.txt`) |
| **Local Source Footprint** | `78,750,387` bytes (~75.1 MB / 78M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/weft-qec/TOMB.md` + `KILL_REPORT.md` (~26 KB; ~3,000× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Audit physical quantum error-correction (QEC) detector event correlations against circuit-level Detector Error Models (DEMs) in Google Quantum AI Willow & Sycamore hardware using **Dual-WEFT XOR-DEM parity-moment inversion** + **collider-free fixed-width distant-witness stratification**, preventing both primal log-linear misspecification (`FWER = 1.00`) and fine-stratification Neyman–Scott / cosmic-ray burst inflation.

### Formal Mathematical Engine (`scripts/weft_qec_core.py`, 2,448 LOC)
1. **Why Primal Log-Linear Models Fail on Pauli XOR Circuits:** Independent Pauli hyperedges act by XOR ($\oplus$ on $\mathbb{F}_2^3$), not multiplicative log-linear probability ratios; primal $2\times 2^3$ IPF (`primal_ipf_dd_batch`) triggers `FWER = 1.00` (`Gate 1 Oracle-Fail #1`).
2. **Walsh–Hadamard Parity-Moment Inversion (Dual-WEFT XOR-DEM):**
   - For a binary triplet $(i,j,k) \in \{0,1\}^3$ indexed by $b = 4i + 2j + k \in \{0..7\}$ and 7 subset weights $w = (w_i, w_j, w_k, w_{ij}, w_{ik}, w_{jk}, w_{ijk})$ (`S_MASKS_3 = [4, 2, 1, 6, 5, 3, 7]`):
     $$p_b = \frac{1}{8} \sum_{a=0}^7 H_8[b, a]\, \exp\!\big(-2 (M_{\text{XOR},3} w)_a\big), \qquad C_a = (H_8 p)_a = \exp\!\big(-2 (M_{\text{XOR},3} w)_a\big)$$
   - **Exact closed-form 8-term Möbius identity (`xor_dem_w123_plugin`):**
     $$w_{ijk} = \frac{1}{8} \sum_{a=0}^7 (-1)^{\text{pop}(a)} \log C_a, \qquad p_{\text{phys}} = \frac{1 - e^{-2w}}{2}$$
   - Extends identically to 4-body (`H_16`, `15` weights `xor4_dem_probs`) and ternary `{0, 1, leaked}` (`2×3^3` 4-marginal `e`-flat IPF + 8-df CMH, `primal_ternary_dd_cmh`).
3. **Collider-Free Distant-Witness Stratification (`compute_joint_strata_pair`):**
   - Crosses `n_time_blocks = 4` × `fixed_width` distant-witness activity bins (`CANONICAL_ACT_EDGES = [0.02, 0.04, ..., 0.35, 0.50]`, `15` bins → `s_max = 60`, `min_stratum_n = 500`, excluding detectors within topological/temporal neighbor radius of tested motif to eliminate collider bias).
   - *Key anti-pattern caught:* Equal-quantile binning (`method="quantile"`) straddles quiet vs. burst valleys; fixed-width bins isolate quiet (`0.01–0.04`) from cosmic-ray bursts (`0.15–0.30`).
4. **Constrained Profile Likelihood Ratio Test (`dd_xor2_stratified_batch`, `_schur_solve_ab_h0`):**
   - Within each active stratum $s$ ($N_{A,s}, N_{B,s} \ge 25$), parameterizes $w^{(A,s)} = (u^{(A,s)}, \gamma_s + \Delta)$ vs. $w^{(B,s)} = (u^{(B,s)}, \gamma_s)$ and tests $H_0: \Delta = 0$ via batched Schur-complement Newton–Raphson profile MLE (`G²_dd-XOR2`, `1` df), avoiding Neyman–Scott nuisance proliferation (`strat_dmw_w0` fine-stratified Wald inflates!).

### Pre-Registered Confirmatory & Post-Confirmatory Gates
- **`H1` (`VAL_DEV` / `VAULT_FINAL`):** `strat_1s_w0` (`1`-sample distant control) Bonferroni-calibrated (`0` hits) + Order-4 distant control mean $G^2 \le 1.60$.
- **`H2` (Withdrawn at `AUDIT 2`):** Cross-basis (`X` vs `Z`) `B1 Class I` Pearson `r >= 0.90` on `d7` *(FAILED `3/4` `VAL_DEV`, `4/5` `VAULT_FINAL`)*.
- **`H3` (`r170`):** $R_{4/3}$ physical separation between `25` same-round `D1` plaquettes and `9` enclosing `B2_df` quads on `7` data qubits (`B = 200` shot-cluster bootstrap).
- **`H4`:** Top-10 frozen circuit-forbidden `Class II` triples replicate same-sign & Bonferroni-significant across all `d7` held-out runs + temporal hotspots (`0`, `26`).
- **`R6 Route A` (`splits/R6_DECODING_PREREG.md`):** 2-fold CV across `10` `VAULT_FINAL` `d7` runs (`500k` shots, `PyMatching 2.4.0`) testing whether `O4/A4` and `O3/O4/A4` hyperedges lower logical error rate (LER) vs. `base_si1000`, `base_rl`, and parity-relearned `base_pij`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

| Dataset | Accession / Source | Scope & Access | Splits (`DEV` / `VAL_DEV` / `VAULT_FINAL`) |
|---|---|---|---|
| **Willow 105Q Surface Code** | Zenodo `13273331` (`google_105Q_surface_code_d3_d5_d7.zip`, `5.72 GB`, `14` patches × `2` bases × `15` cycle runs) | HTTP Range requests via `willow_io.py` + `vault_guard.py`; raw downloads kept out of repo (`/tmp/`) | `DEV`: `r01,10,13,30,50,70`; `VAL_DEV`: `r90,110,130,150`; `VAULT_FINAL`: `r170,190,210,230,250` (`d7_at_q6_7`, `d5_at_q4_7`); `obs_flips_*.b8` sealed until `R6 Route A` (`901a655`) |
| **Sycamore `d5` (External OOD)** | Zenodo `6804040` (`google_qec3v5_experiment_data.zip`) | Post-`AUDIT 3` authorized (`dc05636`), cached in `/tmp/` | `10` runs (`2,000` controls) |
| **Willow 72Q `d29` Repetition (External OOD)** | Zenodo `13273331` (`google_72Q_repetition_code_d29.zip`) | Post-`AUDIT 3` authorized (`dc05636`), cached in `/tmp/` | `4` runs (`24.9M` windows/run, `800` controls + cycle-500 slice) |
| **Willow 72Q Surface Code** | Zenodo `13273331` (`set1.zip`, `set2.zip`) | **PERMANENTLY SEALED (`0` files touched)** | Never downloaded or opened |

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Module Map (`scripts/`)
- `weft_qec_core.py` (2,448 LOC): C99 bitplane POPCNT wrapper, `compute_joint_strata_pair`, `xor_dem_probs`, `xor_dem_w_from_probs`, `xor_dem_w123_plugin`, `fit_xor2_profile_mle_batch`, `_schur_solve_ab_h0`, `dd_xor2_stratified_batch`, `dd_xor3_stratified_batch`, `quad_mix2_barrier_dd`, `primal_ipf_dd_batch`, `primal_ternary_dd_cmh`, `baseline_delta_method_wald_*`.
- `bitplane_popcnt.c`: Fast `u64` bitplane AND + POPCNT triplet contingency extractor across strata.
- `willow_io.py` + `vault_guard.py`: Central-directory ZIP parser + HTTP Range fetcher + first-line split guard.
- Confirmatory & validation runners: `v01`–`v05`, `run_val_dev_audit2.py`, `run_vault_final_audit3.py`, `run_external_ood_transfer.py`, `run_r2_r4_r5_r7_upgrades.py`, `run_r6_decoding_validation.py`, `verify_promotion_integrity.py`.

### Critical Non-Obvious Traps & Findings
1. **Fine-Stratified Wald (`strat_dmw_w0`) Neyman–Scott Inflation:** Summing per-stratum Wald statistics without profiling common nuisance parameters inflated `d7` control `mean G² = 1.3890` (`3/2,000` Bonf hits) and `6,180` pairwise-only null tests to `38/6,180` (`max 61.24`), whereas Schur-profiled `strat_1s_w0` / `strat_lrt` held `0/2,000` (`mean 0.9662`) and `0/6,180`.
2. **Real Hardware Is Burst-Sparse (`R7`):** Across all 58 real Willow 105Q, 72Q rep, and Sycamore acquisitions, `0` shots exceeded `2×` median (`<= 0.006%` transient windows `> 0.20`), so on unperturbed real runs `pooled_dmw_w0` (`0/2,000`) matches `strat_1s_w0` (`0/2,000`). Stratification's burst-immunity (`0/600` vs `277/600` pooled Wald at 2.0% bursts) is thus rarely triggered on public archive data.
3. **Composable `O3` Triples Help `X` Yet Harm `Z` in Decoding (`R6`):** Across `WEFT`, `Arms`, and `Loose` selectors, adding `O3` reduced `X` errors (`-373` to `-410`) but increased `Z` errors (`+250` to `+275`), wiping out net gains; only `O4 + A4` (`pij_plus_weft_o4_a4`) improved both bases (`-173 X`, `-167 Z`).
4. **Literal Precision (`[T12-S18](b)`):** `crit48 = chi2.isf(0.05/48, 1) = 10.752` (not `10.73`), `d5` control body exceedance `86/2,000 = 4.30%` (not `4.35%`).

---

## 5. Verified Quantitative Results & Audit Ledger

- **Confirmatory `AUDIT 1–3` (`{H1, H3, H4}` PASS; `H2` FAIL):**
  - `H1`: `d7` `strat_1s_w0` `mean G² = 0.9662` (`4.25% > 3.8415`, `0/2,000`); `d5` `mean = 0.9715` (`86/2,000 = 4.30%`, `0/2,000`); Order-4 distant controls `mean G² = 1.1223 <= 1.60` (`mean_W = 51.0`).
  - `H2` (**FAIL**): `d7 B1 Class I` cross-basis Pearson `r < 0.90` in `3/4` `VAL_DEV` and `4/5` `VAULT_FINAL` (`0.7634, 0.7308, 0.5326, 0.4791`; only `r170 = 0.9584`).
  - `H3` (`r170`): `25` `D1` plaquettes vs `9` `B2_df` quads: `X` `0.7628 vs 0.2504` (`+0.5124 [0.4918, 0.5348]`, $\hat{p}=0.00527$ vs `0.000225`); `Z` `0.7629 vs 0.2165` (`+0.5464 [0.5237, 0.5671]`, $\hat{p}=0.00505$ vs `0.000190`).
  - `H4`: Top-10 `Class II` triples replicated `10/10` across all `18/18` `d7` runs (`min G² = 281.5`, med $\hat{p}=0.000729–0.001690$); boundary stabilizer `0` (`10/10`, $\hat{p}=0.000375$), interior `26` (`9/10`, `A4 6/10`, $\hat{p}=0.000219$).
- **External OOD & `R2/R4/R5/R7`:**
  - Sycamore `d5`: `strat_1s_w0 mean=1.0338`, `0/2,000` vs **`Arms Alg. 4` `197/2,000` hits (`mean 5.8007`)**!
  - Willow 72Q `d29` rep: `0/800` vs `Arms` `2/800` (full) & `9/800` (cycle-500).
  - Local pairwise-only DEM null (`6,180` tests, `R5`): `strat_lrt` `0/6,180` vs `pooled_dmw` `8/6,180`, `arms_alg4` `12/6,180`, `strat_dmw` `38/6,180`.
  - `R4` undecomposed `15`-term `DEPOLARIZE2` Stim DEM: exact `240/1,236` support (`0` newly supported).
- **`R6 Route A` Decoding (`500k` `d7` shots, 2-fold CV, `PyMatching 2.4.0`):**
  - `base_si1000`: `0.307728` (`153,864` err); `base_rl`: `0.298296` (`149,148`); `base_pij`: `0.294582` (`147,291`).
  - **`pij_plus_weft_o4_a4` (`36.0` templates / `7,512` edges):** **`0.293902` (`146,951` err, `−340` net vs `base_pij`, McNemar $p = 1.85 \times 10^{-4}$; `X −173` $p=0.0120$, `Z −167` $p=0.0052$; `9/10` runs)**.
  - `rl_plus_weft_o4_a4`: `0.297762` (`−267` vs `RL`, $p=0.0020$).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Why Parked (4 Strategic Reasons):** (1) Walsh–Hadamard parity-moment inversion independently exists in QEC literature (`Wagner 2022`, `Blume-Kohout & Young 2025`, `Takou & Brown 2025`, `Arms 2025`, `Takou 2026`, `Ye & Zhang 2026`, `Schwartzman-Nowik 2026`; `max |Δp̂| = 1.34e-5`); (2) real hardware acquisitions are burst-sparse (`0` `>2×` median shots); (3) `-0.23%` (`-340` err) selective decoding gain over `pij` is modest; (4) keeps `weft-repair` 100% focused on mutagenesis without QEC referee overhead.
- **Reusable Assets:** `weft_qec_core.py` + `bitplane_popcnt.c` (high-speed `u64` stratified contingency scanner, exact Walsh–Hadamard Möbius engine, Schur-complement stratified LRT, and collider-free fixed-width stratification).

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** (1) testing on **high-burst QEC hardware** (e.g., cosmic-ray / TLS burst rates `≥ 0.5%–2%` where `pooled_dmw`/`Arms` suffer `46%–80%` false-discovery blowup and `strat_lrt` gives decisive separation), **or** (2) folding `weft_qec_core.py` into a dedicated **hypergraph / belief-propagation / neural-MWPM decoder** benchmark where Order-4 + temporal `A4` hyperedges can be routed natively without `PyMatching` graph-decomposition limits.

### First Steps to Reconstruct
1. Verify `python3 scripts/verify_promotion_integrity.py` (`21/21` SHA256 intact) and keep `72Q` surface-code `set1`/`set2` sealed unless explicitly unsealing for a new confirmatory study.
2. Reuse `scripts/weft_qec_core.py` + `scripts/bitplane_popcnt.c` + `scripts/willow_io.py` directly.
3. For decoding experiments beyond `PyMatching`, adapt `scripts/run_r6_decoding_validation.py` with full hypergraph DEM exports.
