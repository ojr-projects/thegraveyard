# TOMB — `Multicollis-maximalis` / `12_ecdna_coset` (`QEC-02_ECDNA_COSET`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `d6df403e20e2ae6d40f4399815ccde374fb1dbe2`) |
| **Source Subpath** | `workspaces/12_ecdna_coset/` (`v0.3`, pure Go `go_probe/`) |
| **Freeze / Kill Date** | `2026-12-15` (Freeze `93d01c3` / `6b2d16c`; killed post-`AUDIT 1A` `NO-GO` \|\| `AUDIT 1B` `[T12-D1]`–`[T12-D9]`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`DROPPED` post-`AUDIT 1`; `VAL_DEV` & `VAULT_FINAL` never opened) |
| **Vault / Split Status** | **`VAL_DEV` (`53` canonical units) & `VAULT_FINAL` (`47` units) = 100% SEALED UNTOUCHED** (`post_audit1_native_controls_dev.json`: `val_dev_accessed: 0`, `vault_final_accessed: 0`) |
| **Source Footprint** | `2,495,286` bytes (`~2.38 MB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__12_ecdna_coset/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Hypothesis (`P-186` `Kirchhoff-Coset` Breakpoint-Graph Partition & Student-$t$ Gap)
On short-read `AmpliconArchitect` (`AA`) breakpoint graphs, heavy copy-number noise (`10–30%`) and overlapping/glued cycles might defeat exact circular classification (`AmpliconClassifier 2.0.1` `AC2`). `12_ecdna_coset` formulated a 3-way Kirchhoff flow-balance coset partition (`no-amp`, `HSR/linear`, `ecDNA cyclic`) under an empirical-Bayes Student-$t$ residual likelihood (`EstimateKirchhoffSigma`) and a selective abstention margin `Coset gap` ($\Delta_{\text{gap}}$) over top-ranked topological bases (`MaxBasis=20, MaxSubsetSize=5, MaxStates=4096`).
- **Pre-Registered Gate / Audit Bar (`AUDIT 1A` & `AUDIT 1B`):** Outperform `AC 2.0.1` continuous native outputs and trivial predicted-class prevalence baselines (`1[AC2 not-ecDNA]`) on selective risk-coverage (`AURC`) and within-`AC2 ecDNA+` (`DM` vs `HSR`) ranking on `DEV` FISH (`N=59` / `41`) and `CoRAL` SR↔LR (`N=60` / `115`).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Sources (`11` `AmpliconRepository` projects, `296` project-sample pairs → `169` canonical biological entities):** Short-read `AA` (`AS_bench_hg38`, `Turner2017`, `COLO320_DM_HSR`, `ecDNA_rep_Tang2024`, `DCIS_FISH`, `Pradella`), paired Long-Read `CoRAL_cell_lines` (`6` `DEV` cell lines: `BT474`, `COLO320`, `H2170`, `HCC827`, `SKBR3`, `SNU16`), and metaphase `FISH` (`MOESM4`, Luebeck et al. *Nat. Methods* 2026).
- **Single-Salt Canonical Entity Split (`REPO_SALT = "12_ecdna_coset_v1"`, `bucket = sha256(...) % 100`):** Groups sublines/clones (`GBM39EC`/`GBM39HSR`, `COLO320DM`/`HSR`, etc., `sample_canonical_map.tsv` SHA256 `c578d71b...`):
  - **`DEV` (`0..49`):** `69` canonical units (`147` project-sample pairs, `664` `*_graph.txt`, `304` non-trivial, `217` complex `|E_disc|>=2`, `39` paired `CoRAL` SR↔LR, `59` deduplicated FISH amplicons across `26` lines [`14 DM`, `18 Native HSR`, `18 Non-native HSR`, `7 Unknown HSR`, `2` mixed]; `dev_ids.txt` SHA256 `9f132f83...`).
  - **`VAL_DEV` (`50..74`):** `53` units (**SEALED**, SHA256 `8b1903ac...`). **`VAULT_FINAL` (`75..99`):** `47` units (**SEALED**, SHA256 `57e154e3...`). Zero overlaps.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Engine (`go_probe/`):**
  - `go_probe/internal/graph/`: `graph.go` (`372L`, `ParseGraphFile`, `MaxKirchhoffResidual`), `vault.go` (`161L`, `CanonicalizeSampleID`, `RequireDEV`), `graph_test.go`.
  - `go_probe/internal/coset/`: `SolveCosets`, `ClassifyCisTrans`, `EstimateKirchhoffSigma`.
  - `go_probe/internal/baselines/`, `go_probe/internal/eval/eval_harness.go` (`PairedClusterBootstrap`), `go_probe/cmd/{data_qc,v01_probe,v02_probe,v03_probe}/main.go`.
- **Companion Python (`scripts/`):** `generate_splits.py`, `post_audit1_native_controls_dev.py` (`DEV_ONLY` verification), `plot_stage_fig1/2.py` (interim `stage_fig1/2_v03` flagged invalid).
- **Non-Obvious Traps Exposed:**
  1. **Missing Comparator Baseline Artifact (`AUDIT 1A`/`1B`):** `v0.3` scored official `AC 2.0.1` with constant confidence `1.0` (forcing `AURC = error rate`), creating an illusory `3.2×–3.5×` gain over zero ranking!
  2. **AA Graphs Already Flow-Balanced:** Across `59/59` `DEV` FISH (`664` total `DEV`) graphs, implicit-source Kirchhoff residuals are `<= 3.78e-6` (`median 3.10e-9`), pinning `EstimateKirchhoffSigma` at its hardcoded floor `0.080` so the Student-$t$ engine sits completely inert.
  3. **Pruning Truncation & `gap = 1000.0` Sentinel:** Only `19/59` (`32.2%`) `DEV` FISH and `8/33` (`24.2%`) `DEV` CoRAL graphs enumerate exactly; under `MaxBasis=20, MaxSubsetSize=5, MaxStates=4096`, `27/59` (`45.8%`) FISH amplicons hit an empty ecDNA coset (`gap = 1000.0` sentinel, incl. `HCC827 amp11` & `UACC1598 amp1` true `DM`s).
  4. **Implicit Source Edges in `CoRAL`:** `CoRAL` graphs omit `source` edges (`kirchhoff_raw` median > 0 vs `implicit_source <= 1e-4`).

---

## 5. Verified Quantitative Results & Audit Ledger (`results/post_audit1_native_controls_dev.json`)

- **`DEV` Metaphase FISH `AURC` (Lower = Better; Strict `N=59` [`14 DM / 45 HSR`] & Neutral-Excluded `N=41` [`14 DM / 27 HSR`, dropping `18` `Non-native HSR`]):**
  - **`AC2 signed cc_margin`**: **`0.0618`** (`N=59`) / **`0.0467`** (`N=41`) — dominates all methods (`ac2_acc = 0.8136 / 0.9024` vs `coset_acc = 0.7627 / 0.8049`)
  - `AC2 class_rank`: `0.0786` / `0.0583` | `1[AC2 not-ecDNA]`: `0.0810` / `0.0789` | `-n_seg`: `0.1502` / `0.0532` | `-Amp_complexity`: `0.1509` / `0.0536` | `-max_feature_CN`: `0.1281` / `0.0546`
  - **`Coset P(AC2_call)`**: `0.1095` / `0.0907` | **`Coset gap (v0.3 B5b)`**: **`0.1299`** / **`0.0959`** | `constant`: `0.1864` / `0.0976`.
- **Within-`AC 2.0.1 ecDNA+` Stratum (`n=21` strict `12 DM / 9 HSR`, `n=14` neutral-excl. `12 DM / 2 HSR`):**
  - `AC2 median_feature_CN` AUROC = **`0.8056`** (`0.7917`); `Graph max_CN` = `0.7963` (`0.7917`); **`AC2 -foldback_read_prop`** = `0.6944` (**`1.0000`** neutral-excl.) vs **`Coset P(ecDNA)` = `0.7824 / 0.6875`** and **`Coset gap` = `0.6296 / 0.6667`**.
- **`DEV` `CoRAL` Paired SR↔LR Concordance:**
  - `n_disc >= 2` (`N=60`, `ac2=0.9000`): `1[not-ecDNA] = 0.0106`, `AC2 cc_margin = 0.0137`, `class_rank = 0.0219` vs `Coset` `0.0686 / 0.0389` (`N=22`). All overlapping SR (`N=115`, `ac2=0.9217`): `AC2 cc_margin = 0.0068` (`0.0089` rank, `0.0229` prev).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Physical Non-Identifiability + Native Saturation:** Re-integrated `Non-native HSR`s (`18/59`) preserve closed-cycle short-read junction topology so no Kirchhoff flow-balance solver can distinguish them, while `AC 2.0.1`'s continuous native outputs already saturate distinguishable `DEV` accuracy (`90.2%`, `AURC = 0.0467`).
2. **Spinoff Reflection (`NO_VIABLE_SPINOFF`):** Within `AC2+` calls (`n=21`), the `7` false-positive `Non-native HSR`s had lower focal CN (`max 5.7–61.4` vs `9/12 DM >= 166`) and `THP1 amp1` carried `foldback_read_prop = 0.235`. However, 1-column `AC2 median_feature_CN` already captures `0.8056` AUROC, `~7` cases per split is underpowered, and pre-extracted `AA` graphs lack BAMs.
3. **Registries:** Dataset card `amplicon_repository_coral_decoil_ecdna` upgraded to `L2_PROBED` (`SATURATED_SCOOPED`); `P-186` annotated `DROPPED` (`counter` unchanged at `1/5`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen short-read `AmpliconArchitect` Kirchhoff-coset re-scoring. Future `DM` vs re-integrated `HSR`/`BFB` separation must bypass pre-balanced `AA` summaries and use raw long-read/WGS alignments, subclonal copy-number dispersion, single-cell heterogeneity, or paired cytogenetic/optical-mapping benchmarks (`OM2BFB`, *Nat. Commun.* 2025).
