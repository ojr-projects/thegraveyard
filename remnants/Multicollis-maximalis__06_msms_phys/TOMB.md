# TOMB — `Multicollis-maximalis` / `06_msms_phys` (`PORT_MSMS_PHYS`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `c0efe4c3e29175120b83a67aa73bfce273237d78`) |
| **Source Subpath** | `workspaces/06_msms_phys/` (`PORT_MSMS_PHYS`, ported from `weft-hillclimb/workspaces/tier2_lab/14_weft_msms`; probe commit `5863363`) |
| **Kill Date** | `2026-12-15` (Fast-Kill post-`v0.05` curiosity probe & post-literature field sense-check; `1,285.5 s` Go compute, `6/6` Go tests PASS, `all_converged == true`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` post-`v0.05`; gitignored `scratch/06_msms_phys/` `~5.9 GB` already purged) |
| **Vault / Split Status** | **`VAL_DEV` (`97,128` peps / `1,574,090` spectra) & `VAULT_FINAL` (`97,047` / `1,569,828`) = 100% SEALED UNTOUCHED** (`split_summary.json` / SHA256-locked) |
| **Source Footprint** | `2,943,751` bytes (`~2.81 MB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__06_msms_phys/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`PORT_MSMS_PHYS`: Distal `d = 5` Biophysical Coupling vs `20×20` in MS/MS)
Evaluate whether strictly distal residue-pair couplings (`|i - j| >= 3` inside cleavage windows `-7..+7`) explain peptide fragment ion intensity geometry (`log(y1+/b1+)`, centered log-ratio `CLR` cleavage propensity cancelling base-peak `max = 1` closure, Spectrum Contrast Angle `SA`, and paired `HCD vs CID` $\Delta\log(y_{1+}/b_{1+})$ above `0.35 * precursor_mz`) beyond converged local `(-1, +1)` + mobile-proton (`Tier 0`) + `-7..+7` 1D (`Tier 1`) baselines—testing both:
1. Smooth low-rank `d = 5` biophysical bilinear basis (`SiteHarmonicTables`, `Tier 2a`/`2b`, prior `alpha_D5 = 25000`); and
2. Sparse `20×20` discrete residue pairs (`36,400` total pairwise terms, `Tier 2c`/`2d`, prior `alpha_20x20 = 320`),
while assessing practical headroom against `Prosit 2020` (`SA ~ 0.90–0.92`), `FastSpel` (2025), and `MassAnalyzer`/`SHAP-Prosit` (`L08` rediscovery gate).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Sources:** Figshare `ProteomeTools` (`12937092` non-tryptic `HCD+CID` + `6860261` tryptic `HCD`, `3.69 GB` HDF5s; **`ETD` absent**). `174`-ion array layout `(pos-1)*6 + series*3 + (charge-1)` (`y=0, b=1`; codes `1..20 = ACDEFGHIKLMNPQRSTVWY`, `21 = M(ox)`).
- **Single Immutable Salt (`06_msms_phys_v1`):** Assigned by canonical **stripped peptide sequence** (`M(ox) -> M`, `C(cam) -> C`, preventing leakage across charges `2+/3+`, NCE, oxidation, and `HCD/CID`):
  - **`DEV` (`bucket 0..49`, `50%`):** `194,092` unique peptides / `3,139,927` spectra (`tryptic_hcd_ho` `379,196` / `22,750` peps; `nontryptic_hcd` `2,125,304` / `113,129`; `nontryptic_cid` `635,427` / `102,066`; `31,721` paired `HCD ∩ CID`; `52,316` `2+ ∩ 3+`). SHA256 `28cd5685...26f131`.
  - **`VAL_DEV` (`50..74`):** `97,128` peps / `1,574,090` spectra (**SEALED**, SHA256 `9aa8520a...`).
  - **`VAULT_FINAL` (`75..99`):** `97,047` peps / `1,569,828` spectra (**SEALED**, SHA256 `75ca4e67...`). `0` overlap.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Engine (`go_engine/`):**
  - `pkg/msms/io.go` (`138L`): `PeptideBucket`, `IonIndex`, `StreamDEVBinary` (line-1 `bucket < 50` guard).
  - `pkg/msms/biophysics.go` (`292L`): `FitSiteHarmonicTables`, `jacobiSymEigen5`.
  - `cmd/data_qc/main.go` (`489L`, `4.19s` streaming QC across `3.14M` spectra) & `cmd/v005_distal_probe/{main.go,model.go,v005_test.go}` (`Jacobi-PCG` `max_nit <= 361 < 400`, `< 1e-5` central-FD gradients, `6/6` tests PASS).
  - `scripts/extract_dev_spectra.py` (`353L`).
- **Non-Obvious Traps Discovered (`DATA_QC.md` & `v0.05`):**
  1. **ITMS `~1/3` Precursor `m/z` Cutoff:** Comparing `HCD` (FTMS) vs `CID` (ITMS) without `> 0.35 * precursor_mz` filtering manufactures spurious low-mass contrast; restricting `> 0.35 * prec_mz` drops predictable `Δlog(y/b)` `R²` from `0.5790` to `0.5049`.
  2. **Severe Asymmetric Zero-Floor Censoring:** Zero intensity accounts for **`64.2%`** (`nontryptic_hcd`, `63.0%` `tryptic_hcd`) vs **`35.3%`** (`nontryptic_cid`) — `>80–96%` on `b2+/b3+/y3+`.
  3. **Base-Peak `max = 1.0` Closure:** `94.5%–100.0%` of spectra have a `1.0` base peak coupling all cleavage bonds (`CLR` / same-bond `log(y/b)` cancels closure).

---

## 5. Verified Quantitative Results & Audit Ledger (`DEV` Only, 5-Fold Peptide-Disjoint CV)

- **Replicate Ceilings (`R²_rep` `I / log(y/b)`):** `tryptic_hcd_ho` `0.9708 / 0.9533` (`21,460` pairs); `nontryptic_hcd` `0.9625 / 0.9585` (`23,124`); `nontryptic_cid` `0.8758 / 0.8995` (`23,884`). `HCD rep1-rep2` null `R² = -0.00678..-0.02759`.
- **Nested CV Scorecard (`M(ox)`-free `z ∈ {2,3}`, `results/v005_distal_probe.json`):**
  - `nontryptic_hcd`: `log(y/b)` (`N=18,206`) `Tier1=0.43563` → `Distal D5=0.44120` vs `Distal 20x20=0.45741` (`Δ=+0.02178`, `All20=0.47328`); `CLR` (`19,976`) `0.39675 → 0.41866 (D5) vs 0.45571 (20x20)` (`Δ=+0.05896`, `All20=0.48718`); `SA` (`19,998`) `0.56046 → 0.58281` (`All20=0.59566`).
  - `nontryptic_cid`: `log(y/b)` (`19,059`) `0.38451 → 0.39053 (D5) vs 0.42240 (20x20)` (`Δ=+0.03789`, `All20=0.44248`); `CLR` (`19,863`) `0.46848 → 0.48216 (D5) vs 0.50778 (20x20)` (`Δ=+0.03931`, `All20=0.53177`); `SA` (`20,000`) `0.55648 → 0.57324` (`All20=0.58398`).
  - `tryptic_hcd`: `log(y/b)` (`16,752`) `0.48155 → 0.49248 (D5) vs 0.50693 (20x20)` (`Δ=+0.02538`, `All20=0.52082`); `CLR` (`18,162`) `0.47709 → 0.49863 (D5) vs 0.53589 (20x20)` (`Δ=+0.05880`, `All20=0.55962`); `SA` (`18,176`) `0.59671 → 0.62010` (`All20=0.63055`).
  - `HCD vs CID` (`>0.35 m/z`, `22,449`): `Tier0=0.41454`, `Tier1=0.49123` (`97.3%` of `Tier2d=0.50488`), `Distal 20x20=0.50093` (`Δ=+0.00969 [0.00853, 0.01076]`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Discrete Pairwise Chemistry Beats Low-Rank `d=5` (`2.3×–6.3×`):** Specific lock-and-key motifs (`Pro`, `Asp/Glu`, `His`, `Arg/Lys`) dominate gas-phase chemistry, crushing smooth `5D` biophysical compression on every arm and target.
2. **Saturated Practical Proteomics + `L08` Risk:** `Prosit` (`SA ~ 0.90–0.92`) and `FastSpel` (2025) saturate canonical HCD/CID proteomics, while closing linear `SA` (`0.58–0.63`) to `R²_rep` (`0.88–0.97`) requires global Boltzmann proton-competition physics (`z > #Arg`), risking rediscovery of `Paizs & Suhai (2005)` / `MassAnalyzer` / `SHAP-Prosit` with low clinical/biological ripple (`NO_VIABLE_SPINOFF`).
3. **Dataset Card:** `proteometools_synthetic_msms` marked `L2_PROBED` (`SATURATED_SCOOPED`). `PRIMITIVES_REGISTRY.md` unchanged.

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen unmodified canonical HCD/CID `ProteomeTools`. Future MS/MS fragmentation physics should target **`ETD`** (`PXD004732`), **non-canonical PTM / cross-linked peptides** (`Prosit-XL`), or **gas-phase ion-mobility `CCS`** corpora.
