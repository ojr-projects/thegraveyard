# Kill Report (`KILL_REPORT.md`) — `06_msms_phys` (`PORT_MSMS_PHYS`)

- **Track:** `06_msms_phys` (`PORT_MSMS_PHYS`)
- **Status:** **`DROPPED` (Fast-Kill post-`v0.05` distal-physics curiosity probe & post-literature field sense-check, `2026-12-15`)**
- **Probe Commit:** `5863363`
- **Held-Out Vault Integrity:** **`VAL_DEV` (`97,128` unique peptides / `1,574,090` spectra) and `VAULT_FINAL` (`97,047` unique peptides / `1,569,828` spectra) remain 100% SEALED & UNTOUCHED (`0` spectra accessed).**
- **Verification Artifacts (`DEV`-Only):** [`results/v005_distal_probe.json`](results/v005_distal_probe.json), [`results/DATA_QC.md`](results/DATA_QC.md), [`LITERATURE_INDEX.md`](LITERATURE_INDEX.md), [`splits/SPLIT_PROTOCOL.md`](splits/SPLIT_PROTOCOL.md).

---

## 1. Executive Summary of Kill Decision

Per `AGENTS.md` §3.4 and O.J.R.'s directive (`2026-12-15`), Track `06_msms_phys` is **`DROPPED`** via Fast-Kill prior to `v0.1` oracle/SKAT construction or any held-out vault access. Two independent findings closed the track:

1. **Post-Literature Field Sense-Check (`LITERATURE_INDEX.md`):** Standard HCD/CID peptide fragment intensity prediction and canonical fragmentation rules are already heavily saturated by `Prosit 2020` (`SA ~ 0.90–0.92`), `Zolg 2017` local `(-1, +1)` LOESS, `FastSpel` (*J. Proteome Res.* 2025, transparent linear CPU predictor), `SHAP-Prosit` (2025), and `MassAnalyzer`. Moreover, the staged Figshare `ProteomeTools` corpus (`12937092` + `6860261`) lacks `ETD`, and Orbitrap `HCD` (FTMS) vs. ion-trap `CID` (ITMS) is severely confounded by ITMS's `~1/3` precursor `m/z` low-mass cutoff and asymmetric zero-floor censoring (`64.2%` zeros in non-tryptic `HCD` vs. `35.3%` in non-tryptic `CID`, `DATA_QC.md`).
2. **Bounded `v0.05` Pure-Go Distal-Physics Probe (`results/v005_distal_probe.json`):** Although strictly distal residue pairs (`|i - j| >= 3`, sparse `20×20`) produce genuine out-of-sample gains over converged `-7..+7` 1D + `(-1,+1)` local + mobile-proton baselines (`+0.0393..+0.0590` `CLR` $R^2$, `+0.0218..+0.0379` `log(y1+/b1+)` $R^2$, `+0.0168..+0.0234` `SA`), three outcomes capped the track's payoff:
   - The core **`d = 5` biophysical bilinear basis lost decisively (`2.3×–6.3×` smaller $\Delta R^2$)** to sparse `20×20` on every arm and every target.
   - Restricting paired `HCD vs. CID` to fragments above `0.35 * precursor_mz` reduced total predictable $\Delta\log(y_{1+}/b_{1+})$ $R^2$ from `0.5790` to `0.5049`, and **`97.3%` (`0.4912 / 0.5049`) of what survives is already captured by 1D/local features** (distal `20×20` adds only `+0.00969` $R^2$).
   - Even with all `36,400` pairwise terms (`Tier 2d`), linear/bilinear `SA` on `(y1+, b1+)` reaches only `0.584–0.631` vs. `Prosit`'s `~0.90–0.92`, and closing the gap to replicate noise (`R²_rep = 0.876–0.971`) via nonlinear competing-bond physics still leaves high `L08` textbook-rediscovery risk and a bounded analytical-chemistry ceiling relative to biological/clinical opportunity cost.

---

## 2. Verified `DEV`-Only Quantitative Evidence (`results/v005_distal_probe.json` & `results/DATA_QC.md`)

All runs used `DEV` spectra strictly (`PeptideBucket(seq) < 50`, `M(ox)`-free `z ∈ {2, 3}`), evaluated via strictly nested peptide-disjoint 5-fold CV with exact Jacobi-PCG convergence (`all_converged == true`, `max_nit <= 361 < 400`, `6/6` Go unit tests passing). Replicate technical ceilings from `DATA_QC.md` are `R²_rep = 0.9708` (`I`) / `0.9533` (`log(y/b)`) for `tryptic_hcd_ho`, `0.9625` / `0.9585` for `nontryptic_hcd`, and `0.8758` / `0.8995` for `nontryptic_cid`.

| Arm (`N` peps) | Target | `Tier0` (`Local+MP`) | `Tier1` (`+1D`) | `Tier2a` (`Distal D5`) | `Tier2b` (`All D5`) | `Tier2c` (`Distal 20x20`) | `Tier2d` (`All 20x20`) | `Δ(2c - T1)` `[95% CI]` |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `nontryptic_hcd` (`18,206`) | `log(y1+/b1+)` `R²` | `0.37091` | `0.43563` | `0.44120` | `0.45210` | `0.45741` | `0.47328` | **`+0.02178`** `[0.02031, 0.02314]` |
| `nontryptic_hcd` (`19,976`) | `CLR cleavage` `R²` | `0.24118` | `0.39675` | `0.41866` | `0.43986` | `0.45571` | `0.48718` | **`+0.05896`** `[0.05758, 0.06032]` |
| `nontryptic_hcd` (`19,998`) | `Spectrum SA` (`y1+,b1+`) | `0.50516` | `0.56046` | `0.56952` | `0.57710` | `0.58281` | `0.59566` | **`+0.02235`** `[0.02184, 0.02285]` |
| `nontryptic_cid` (`19,059`) | `log(y1+/b1+)` `R²` | `0.31840` | `0.38451` | `0.39053` | `0.40272` | `0.42240` | `0.44248` | **`+0.03789`** `[0.03627, 0.03952]` |
| `nontryptic_cid` (`19,863`) | `CLR cleavage` `R²` | `0.36919` | `0.46848` | `0.48216` | `0.50200` | `0.50778` | `0.53177` | **`+0.03931`** `[0.03821, 0.04037]` |
| `nontryptic_cid` (`20,000`) | `Spectrum SA` (`y1+,b1+`) | `0.52539` | `0.55648` | `0.56185` | `0.57003` | `0.57324` | `0.58398` | **`+0.01675`** `[0.01626, 0.01722]` |
| `tryptic_hcd` (`16,752`) | `log(y1+/b1+)` `R²` | `0.42346` | `0.48155` | `0.49248` | `0.50353` | `0.50693` | `0.52082` | **`+0.02538`** `[0.02409, 0.02705]` |
| `tryptic_hcd` (`18,162`) | `CLR cleavage` `R²` | `0.31920` | `0.47709` | `0.49863` | `0.52284` | `0.53589` | `0.55962` | **`+0.05880`** `[0.05727, 0.05990]` |
| `tryptic_hcd` (`18,176`) | `Spectrum SA` (`y1+,b1+`) | `0.54522` | `0.59671` | `0.60593` | `0.61464` | `0.62010` | `0.63055` | **`+0.02339`** `[0.02289, 0.02388]` |
| `HCD vs CID` (`>0.35 m/z`, `22,449`) | `Δlog(y1+/b1+)` `R²` | `0.41454` | `0.49123` | `0.49409` | `0.49928` | `0.50093` | `0.50488` | **`+0.00969`** `[0.00853, 0.01076]` |
| `HCD vs CID` (`all codetected`, `22,509`) | `Δlog(y1+/b1+)` `R²` | `0.47477` | `0.56533` | `0.56771` | `0.57174` | `0.57535` | `0.57895` | **`+0.01002`** `[0.00911, 0.01107]` |
| `HCD rep1-rep2` (`>0.35 m/z`, `9,456`) | `Δlog(y1+/b1+)` `R²` | `-0.00678` | `-0.01326` | `-0.02270` | `-0.02759` | — | — | `Calibrated zero null` |

---

## 3. Mechanistic Root Causes of Kill

1. **Discrete Lock-and-Key Chemistry Rejects Low-Rank `d=5` Compression:** Gas-phase pairwise chemistry is dominated by specific residue-pair motifs (`\mathcal{B}^\perp`: Pro, Asp/Glu, His, Arg/Lys) rather than 5 smooth global amino-acid coordinates, causing `Distal D5` to lose `2.3×–6.3×` to sparse `Distal 20×20` everywhere.
2. **Global Competing-Bond Physics & `L08` Rediscovery Risk:** Even with `36,400` pairwise terms in `-7..+7`, linear ridge leaves `~40%` of reproducible `log(y/b)` and `CLR` variance on the table (`R² = 0.44–0.56` vs. `R²_rep = 0.88–0.97`) because real proton competition obeys a global Boltzmann/softmax partition across all cleavage sites plus nonlinear mobile-proton regime switches ($z > \#\text{Arg}$ vs. $z \le \#\text{Arg}$). Consequently, a large fraction of the linear distal `20×20` gain risks acting as a linear proxy for textbook `Paizs & Suhai (2005)` / `MassAnalyzer` / `SHAP-Prosit` rules (`L08` / `AUDIT 1B` hazard).
3. **Weak & Confounded Activation Contrast (`HCD vs. CID` Without `ETD`):** Stripping the ITMS `0.35 * precursor_mz` low-mass cutoff leaves `97.3%` of paired `HCD - CID` $\Delta\log(y/b)$ variance inside `Tier 0 + Tier 1`, with only `+0.00969` $R^2$ from distal `20×20`, and `ETD` is absent from the staged Figshare corpus.
4. **Saturated Practical Proteomics & Bounded Biological Ripple:** `Prosit` (`SA ~ 0.90–0.92`) and `FastSpel` (2025) already saturate practical proteomics rescoring, capping even a successful nonlinear physical-chemistry pivot as an analytical-chemistry refinement rather than a high-leverage biological or clinical unlock.

---

## 4. Post-Kill Dataset Salvage & Spinoff Reflection

> *Mandatory check (`AGENTS.md` §3.4): Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?*

- **What `DEV` Observations Showed:** Removing base-peak closure via `CLR` cleavage propensity and `log(y1+/b1+)` and enforcing `> 0.35 * precursor_mz` yielded clean, replicate-null-verified signal (`HCD rep1-rep2 R² <= -0.0068`) showing that strictly distal (`|i - j| >= 3`) sparse `20×20` residue couplings add `+0.0393..+0.0590` `CLR` $R^2$ and `+0.0218..+0.0379` `log(y1+/b1+)` $R^2$ beyond `-7..+7` 1D models across non-tryptic `HCD`, non-tryptic `CID`, and tryptic `HCD` (`194,092` `DEV` peptides explored; `VAL_DEV` and `VAULT_FINAL` remain 100% sealed).
- **Spinoff Verdict (`NO_VIABLE_SPINOFF`):** **`NO_VIABLE_SPINOFF`** on this canonical-AA Figshare `ProteomeTools` HCD/CID corpus. Practical proteomics intensity prediction is saturated near the noise ceiling (`Prosit 2020`, `FastSpel 2025`), `ETD` is absent from the Figshare slice, and even a clean spinoff combining a global Boltzmann competing-bond partition function with sparse distal `20×20` couplings carries severe `L08` overlap risk against `MassAnalyzer` / `SHAP-Prosit` while capping out as an analytical ion-chemistry study with minimal downstream biological/clinical ripple. Any future fragmentation physics effort should bypass canonical unmodified HCD/CID libraries and target `ETD` (`PXD004732`), non-canonical PTM/cross-linked corpora (`Prosit-XL`), or gas-phase ion-mobility collision cross-section (`CCS`) data.

---

## 5. Disposition of Artifacts, Registries & Scratch

- **Workspace Preserved:** [`workspaces/06_msms_phys/`](README.md) (`go_engine/`, `scripts/`, `splits/`, `results/`, `LITERATURE_INDEX.md`, `LAB_NOTEBOOK.md`, `STATUS.md`, `KILL_REPORT.md`) retained as archival record.
- **Dataset Card:** [`docs/datasets/cards/proteometools_synthetic_msms.md`](../../docs/datasets/cards/proteometools_synthetic_msms.md) updated to `L2_PROBED` / **`SATURATED_SCOOPED`**.
- **Primitives Registry:** [`docs/triage/PRIMITIVES_REGISTRY.md`](../../docs/triage/PRIMITIVES_REGISTRY.md) and `NOVEL_METHOD_COUNTER` unchanged (`v0.05` used standard nested Ridge/PCG without building a new primitive or running `P-181`).
- **Scratch Purged:** Deleted gitignored `scratch/06_msms_phys/` (`~5.9 GB`: Figshare `raw/` HDF5s, `dev_spectra.bin`, `.venv`, and local literature cache) to reclaim disk space.
