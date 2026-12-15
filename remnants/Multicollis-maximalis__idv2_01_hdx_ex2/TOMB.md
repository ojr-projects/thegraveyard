# `TOMB.md` — `Multicollis-maximalis__idv2_01_hdx_ex2`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Phase-0 Fast-Kill Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/idv2_01_hdx_ex2`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__idv2_01_hdx_ex2`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/idv2_01_hdx_ex2` (`IDV2-01_HDX_EX2`, Tier 1 `v2` Ideation `#1`, `Mean = 3.50`, self-reported score `89`)
- **Parent `HEAD` SHA at Compaction:** `33b29a61706951b02c67c6650217daac96bfc684`
- **Kill Date & Category:** `2026-12-15` | `PRE_EXEC_KILL` (`Phase 0 Post-Harvest Field Sense-Check`, O.J.R. approved **Option C**)
- **Original Footprint:** `33,145` bytes (`~32 KB`; `5` workspace files: `KILL_REPORT.md`, `LAB_NOTEBOOK.md`, `LITERATURE_INDEX.md`, `README.md`, `STATUS.md`)
- **Vault Status:** `100% VIRGIN / 0 outcomes touched / 0 vault splits created` (`Zenodo 15426072` never downloaded)
- **Salvage Classification:** `NO_VIABLE_SPINOFF` (`docs/datasets/cards/hdx_ex2_zenodo15426072_start2fold.md` marked `SATURATED_SCOOPED` + `L2_PROBED`; `NOVEL_METHOD_COUNTER = 0`)
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Original Premise:** Train a physics-informed residue-level conformational opening predictor (`ln PF_i`) using differentiable EX2 forward integration over overlapping peptide HDX-MS deuteration curves $U(t)$ instead of predicting raw time-dependent Relative Fractional Uptake (`RFU`), anchored jointly on:
  1. `HDXRank` (`Zenodo 15426072`) peptide-level HDX-MS uptake (`RFU`) + apo/holo complexes;
  2. `Start2Fold` early-folding / protection categories;
  3. Differential binding protection ($\Delta\text{RFU}$) across paired apo/holo structures.
- **Forward EX2 & Best–Vendruscolo Physics Equations:**
  - Canonical **Best & Vendruscolo (2006)** baseline:
    $$\langle \ln P_i \rangle = \beta_C \langle N_{C,i} \rangle + \beta_H \langle N_{H,i} \rangle, \qquad \beta_C = 0.35,\;\beta_H = 2.0$$
    counting heavy-atom contacts (`6.5 Å`, excluding $|j - i| \le 2$) and backbone H-bonds (`Bradshaw 2020`, `HDXer`).
  - Peptide EX2 summation with intrinsic rates $k_{\text{int}, i}(\text{pD}, T)$ and peptide back-exchange factor $F_p$:
    $$\text{RFU}_p(t) = \frac{1}{|I_p|} \sum_{i \in I_p} \left(1 - \exp\!\left(-\frac{k_{\text{int},i}(\text{pD}, T)}{\exp(\ln P_i)}\, t\right)\right), \qquad U_p(t) = c_D \, |I_p| \, F_p \, \text{RFU}_p(t)$$
    where canonical fast-exchanging N-terminal skip count is `n-skip = 2` (`Streit 2026`, `Bradshaw 2020`, `Masson 2019`), $\text{pD} = \text{pH}_{\text{read}} + 0.4 \cdot f_{\text{D}_2\text{O}}$, and `HXEnsemble` (`Streit et al. Nov 2026`) adds explicit open-state filters (`M11`/`M12`/`M14`), Debye–Hückel electrostatic protection (`PF_DH`, `--DH_scaling 0.75`), and `3ALA` reference intrinsic rates.
- **Decision Gates Surfaced at Phase 0:**
  - Mandatory Phase 0 Literature Harvest & Post-Harvest Field Sense-Check required verifying whether 2024–2026 incumbents saturated the targets or whether `Zenodo 15426072` methods supported clean EX2 deconvolution before downloading outcomes or locking splits. Result: **`SHARPEN / PIVOT NEEDED` -> `Option C` Fast-Kill**.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Planned Primary Datasets (Never Downloaded / Zero Outcomes Touched):**
  - `Zenodo 15426072` (`250110_HDXRank_dataset.xlsx`, `142 MB` compressed; **Wang et al. *JCTC* 2025**, `PMC12288001`): `88` UniProts across apo states + `25` paired apo/complex systems (`69/346` marked `discard`; `115/346` lacking crystal PDBs, filled via AF3/Vina).
  - `Start2Fold` (**Pancsa et al. *NAR* 2016**, `PMC4702845`): `57` proteins, `219` residue sets, `4,172` entries with per-paper heterogeneous protection thresholds (`~5–15%` early folding heuristic).
  - `HDX-NMR` continuous residue `ln PF` benchmark (`Kan et al. 2026` / `Ferrari et al. 2026` Dataset 4): `16` continuous proteins (`±0.250` per-protein correlation SD).
  - `mHDX-MS` intact-domain folding energy landscapes (`Ferrari et al. *Nature* 2026`, `Zenodo 14983480`): `5,778` designed/natural domains (`28–64 aa`); residue permutation-degenerate (`r = 0.049`).
  - Related benchmark corpora inventoried in `LITERATURE_INDEX.md`: `RosettaHDX` (`9` influenza HA Ab-Ag complexes, `PMC12010952`), `MInt-HDX` (`11` protein–ligand complexes, `1,032` peptides), `AIMS-Fold` (`28` PROTAC/glue/Ab complexes), `Hudgens 2019` NISTmAb Fab (`15` labs, `89,800` measurements, `430` peptides).
- **Split Protocol State:** None instantiated (`0` split files, `0` outcome downloads). Under `<30%` `MMseqs2` identity 50/25/25 splitting, `25` paired apo/holo UniProts would compress to only `~6` complexes in `VAL_DEV` and `~6` in `VAULT_FINAL`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

No `v0.1` production solver or data parser was built (`NOVEL_METHOD_COUNTER = 0`). To decompress the **scientific audit and Phase-0 Sense-Check**, inspect the literature matrix in [`LITERATURE_INDEX.md`](../../Multicollis-maximalis/workspaces/idv2_01_hdx_ex2/LITERATURE_INDEX.md) (`10` locally cached full-text/README conversions + `8` curated bibliographic/method entries from 2006–2026).

**Critical Non-Obvious Domain & Methods Traps Discovered:**
1. **`F = 0.7` Back-Exchange Imputation Mixture (`Wang et al. 2025`):** When papers lacked normalized `RFU`, `Zenodo 15426072` imputed $\text{RFU} = U(t) / (c_D \cdot N(M) \cdot 0.7)$ assuming flat `30%` back-exchange (`F = 0.7`), mixing these with true $100\%$-deuterated controls. Real per-peptide back-exchange spans **`10%–55%`** (`Masson et al. *Nat. Methods* 2019`, `PMC6614034`), and even inter-lab back-exchange-corrected `RFU` carries a **`9.0 ± 0.9%`** SD floor (`6.5 ± 0.6%` at isothermal `25 °C` across `15` labs on NISTmAb, `Hudgens et al. 2019`).
2. **`pH 6–8` + `20–25 °C` Coarse Clustering (`100×` Kinetic Error):** `HDXRank` merged `pH 6–8` measurements into 3 coarse `log10(t)` clusters even though base-catalyzed exchange shifts $k_{\text{int}}$ by $10^{\text{pD}-7}$ (`100×` between pH 6 and 8), making exact EX2 likelihood fitting impossible without per-experiment `pH`, `T`, and `%D2O`.
3. **`n-skip = 1` vs `n-skip = 2` Bug Vector:** `HDXRank` eq. 1 skipped only `1` N-terminal residue, whereas standard physical forward models (`HXEnsemble`, `Bradshaw 2020`, `Masson 2019`) mandate **`n-skip = 2`**.
4. **Reverse Causal Direction (`ΔRFU` from Solved Holo PDB vs Pose Ranking):** Every competitive 2025–2026 complex method (`HDXRank`, `RosettaHDX`, `MInt-HDX`, `AIMS-Fold`) consumes *experimental* differential HDX-MS to rank blind docking/co-folding decoys or flag distal allosteric peptides (`>10 Å`). Predicting `ΔRFU` from an already-solved holo complex crystal/AF structure risks trivial `L08` buried-surface-area (`ΔSASA`) rediscovery.

---

## 5. Verified Quantitative Results & Audit Ledger

No local numerical experiments were executed (`0` `DEV` outcomes accessed). Below are the exact verified incumbent benchmarks extracted from primary papers during the Phase-0 Sense-Check (`2026-12-15`):

| Benchmark / Source | Incumbent Method | Verified Metric | Comparison vs Planned `idv2_01` Pilot |
|---|---|---|---|
| `Kan et al. (*bioRxiv* Dec 2, 2026)` | Multi-relational GNN (`BV` + geom/chem, LOOCV) on `16` HDX-NMR anchors | **`r = 0.437 ± 0.250`**, `ρ = 0.407`, `MAE = 0.821` | `BV` baseline `r = 0.320` (`Δr = +0.117`); intact `mHDX-MS` (`3,590` domains) failed residue `ln PF` (`r = 0.049`, `SASA r = 0.169`) |
| `LMEFold (*IJMS* 2026)` | Sequence pLM classifier on `Start2Fold` | **`ROC AUC = 0.831`** | Severely exceeds `v2` pilot `Start2Fold` AUROC `0.7507` (`BV 0.7414`) |
| `Wang et al. (*JCTC* 2025)` (`HDXRank`) | `GearNet` subgraph GNN on `Zenodo 15426072` (`>85%` `RFU 0–0.7`) | `RMSE = 0.233`, `ρ = 0.553` (`8` held-out proteins, cluster 1) | Constrained by `9.0%` NIST interlab RFU SD and `F = 0.7` mixture |
| `Lu et al. (*Nat. Commun.* 2026)` (`PFNet`) | Inverse ML peptide-curve → residue $\Delta G_{\text{op}}$ deconvolution | `R = 0.63–0.91` vs HDX-NMR, `RMSE = 2.49–5.53` | Requires experimental HDX-MS input for target protein (inverse, not de novo) |
| `Streit et al. (*bioRxiv* Nov 23, 2026)` (`HXEnsemble`) | `M14` open-state + `PF_DH` (`--DH_scaling 0.75`) + `3ALA` + `n-skip=2` on MD/`BioEmu` | Supersedes static `Best & Vendruscolo (2006)` (`β_C=0.35, β_H=2.0`) | Benchmarking against 2006 `BV` alone triggers `AUDIT 1B` obsolescence |
| `Shtrikman et al. (*arXiv* May 2026)` (`AIMS-Fold`) | Guided `Boltz-2` co-folding (`28` PROTAC/glue/Ab complexes) | `DockQ >= 0.23` on `82–89%` (`100` models) vs `11–18%` unguided | Saturates HDX-guided complex structural steering |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Why Fast-Killed:** Acute Nov–Dec 2026 scoop-race crowding (`Kan et al.` Dec 2, 2026 Merck GNN explicitly naming peptide EX2 deconvolution as next work with proprietary pharma back-exchange controls; `HXEnsemble` Nov 23, 2026; `PFNet`, `LMEFold`, `MInt-HDX`, `AIMS-Fold`), uncompetitive `Start2Fold` pillar (`0.751` vs `0.831`), contaminated public normalization (`F = 0.7` fallback, `pH 6–8` pooling, `n-skip=1`), and extreme small-$N$ public ceilings (`16` NMR anchors; `25` paired complexes → `~6` per vault fold).
- **Anti-Patterns Exposed:**
  1. Do not trust secondary ML meta-datasets (`Zenodo 15426072`) without reading the Methods section of the compiling paper (`Wang et al. 2025` exposed `F = 0.7` and `pH 6–8` clustering immediately).
  2. Do not score a static predictor against `2006 Best & Vendruscolo` or `Start2Fold` categorical labels when 2026 incumbents (`LMEFold`, `HXEnsemble`, `Kan 2026`) already raised the floor.
- **Salvage & Disposition:** `NO_VIABLE_SPINOFF` on `hdx_ex2_zenodo15426072_start2fold`. Informational-only note logged on `Ferrari et al. (Nature 2026, Zenodo 14983480, 5,778 domains)`: distribution-level opening cooperativity / subglobal unfolding breadth across matched folds is chemically distinct from residue-level `ln PF`, but requires reading full text first.

---

## 7. Resurrection Conditions & First Steps

Resurrect only if **all three** external conditions change:
1. A large, uniformly back-exchange-controlled (`m_100%` per-peptide measured, single-pD/temperature or exact-metadata recorded) multi-timepoint peptide HDX-MS repository (`N >= 200` `<30%`-nonredundant proteins + paired complex decoys) becomes public without Merck/Kan-style proprietary lock-in.
2. Experimental HDX-NMR `ln PF` ground truth grows substantially beyond `16` anchors.
3. **First Step Upon Resurrection:** Inspect metadata completeness (`m_100%` control flag, `pH_read`, `T`, `%D2O`, peptide overlap depth) BEFORE outcome download (the **Option B `15-min` gate**), then implement exact `Streit 2026 M14 + PF_DH + 3ALA + n-skip=2` as the mechanistic null floor before fitting any learned correction.
