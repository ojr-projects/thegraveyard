# `TOMB.md` — `Multicollis-maximalis__syn115_119_psi_recoding_adar`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Two-Arm Clean Fast-Kill Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__syn115_119_psi_recoding_adar`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/syn115_119_psi_recoding_adar` (`AvsB v2.2 B+B`, Sweep `sw21`, Tier 1 Score `83`)
- **Parent `HEAD` SHA at Compaction:** `33b29a61706951b02c67c6650217daac96bfc684`
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED at v0.05` — clean two-arm fast kill)
- **Original Footprint:** `1,978,518` bytes (`~1.89 MB`; `8` Go files `~68 KB`, `6` Python scripts `~86 KB`, `cluster_splits.tsv` `~1.64 MB`, `v0.05_summary.json` `~42 KB`, docs/results `~35 KB`)
- **Vault Status:** `VAL_DEV (1,433 clusters / 15,750 genes / 34,202 Ψ) & VAULT_FINAL (1,469 clusters / 15,314 genes / 32,104 Ψ) = 100% SEALED UNTOUCHED`
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

Two paired quantitative pseudouridine (`Ψ`) mechanistic hypotheses built strictly on three orthogonal chemical ground-truth assays (`BID-seq`, `PRAISE`, `BACS`):

- **Arm A (`syn115` — Stop-Codon & `TransCODE` ncORF `Ψ` Recoding):** Test whether human quantitative `Ψ` sites enrich at canonical termination codons (`UAA`/`UAG`/`UGA`), `TransCODE` ncORF stop/start codons (`primary` and `comprehensive`), or upstream open reading frames (`is_uorf`), and whether `Ψ` stoichiometry varies by ORF/stop boundary once motif chemistry (`TRUB1 GUΨCN`, `PUS7 UNΨAR`, `poly-U`, exact `5-mer`) and `dist_to_3prime` are controlled.
  - Stratified log-odds via **Cochran–Mantel–Haenszel (CMH)** over `(exact 5-mer, transcript compartment, dist_3p bin)` strata with cluster-block bootstrap (`2,000` replicates over `cluster_id`), plus within-assay logit stoichiometry OLS `FitOLS(logit(frac) ~ feature + covariates)` (`BH FDR <= 0.10` + cross-assay agreement gate).
- **Arm B (`syn119` — `REDIportal v3` + Local `RNAfold` `ADAR` `A:Ψ` vs `A:U` Duplex Crosstalk):** Fold `501-nt` windows around every quantitative `Ψ` site (`RNAfold 2.8.0`), isolate opposite-strand paired duplex rungs `(i:j)` (`A:Ψ` vs same-hairpin `A:U`) as well as same-hairpin `±1–15 nt` (`B2_pm15`) vs outer `±30–150 nt` neighborhoods, and test whether pseudouridylation alters `ADAR` `A-to-I` editing likelihood or GTEx editing level (`REDIportal v3`, `REDInet >= 0.5`).
  - **Mandatory Physical Confounder Fix (`TRUB1 GUΨCN <-> 5'-GA`):** The `+1 C` adjacent to a `TRUB1` `GUΨCN` site directly base-pairs with the `5'-G` immediately upstream of the opposite-strand `A` — the exact `5'-GA` neighbor motif where `ADAR` catalyzes deamination `~16×` slower! Exact `(5'-base, A, 3'-base)` triplet conditioning within each folded hairpin (`cond_within_hairpin_triplet`) is therefore mandatory alongside `Alu`-cluster blocking, `dist != 0` antisense exclusion, `REDInet >= 0.5` filtering, and Holm `FWER <= 0.05` + cross-assay agreement (`EvaluateArmB`).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Primary Valid Chemistry Anchor (`BIDSEQ` + `PRAISE` + `BACS`, `hg38` `'T'`-verified):**
  - `BIDSEQ` (`GSE179798`): `1,580 / 1,580` (`100.0%`) `'T'` match (`845` `DEV` sites).
  - `PRAISE` (`GSE212210` / Springer ESM `41589_2023_1304_MOESM3_ESM.xlsx`, `Zhang et al. Nat Chem Biol 2023`): `2,071 / 2,072` (`99.95%`, `1` non-`'T'` dropped; `1,088` `DEV` sites). *(Note: `GSE201841` in original triage brief was Arabidopsis Hi-C/methylation and corrected pre-run.)*
  - `BACS` (`GSE241849` Table 8 + same-library `HeLa` Table 10 `A-to-I` calls): `1,335 / 1,335` (`100.0%`) `'T'` match (`687` `DEV` sites; `611` `DEV` `HeLa` `A-to-I` sites).
- **Mandatory Excluded Poisoned / Legacy Assays:**
  - `DRS_DIRECTRMDB` (`134,834` calls, `70,420` `DEV`): **`EXCLUDED (POISONED_TRAP)`** — recalled only **`4.85%`** (`41/845` `BIDSEQ`), **`5.24%`** (`57/1,088` `PRAISE`), and **`9.75%`** (`67/687` `BACS`) at `0 nt` (`7.34%`, `9.28%`, `10.48%` at `±1 nt`).
  - Legacy `CMC` (`5,705` rows): excluded.
- **External Annotations (`DEV`-filtered on line 1):**
  - `GENCODE v45 basic` (`63,241` genes).
  - `TransCODE` ncORF & stop/start catalog.
  - `REDIportal v3` (`TABLE1_hg38_v3`, `15,680,832` streamed rows -> `6,991` `DEV` quant-window hits across `2,157` folded `501-nt` windows).
- **Split & Vault Protocol (`splits/SPLIT_PROTOCOL.md`):**
  - **Immutable Salt:** `Multicollis-maximalis::syn115_119_psi_recoding_adar::v1`
  - **Unit of Independence:** `50,000 bp` single-linkage genomic clusters over `GENCODE v45` genes (+ `100,000 bp` intergenic bins `>50 kb` from any gene).
  - **Rule (`50 / 25 / 25`):** `int(sha256(f"{SALT}:{cluster_id}")[:16], 16) % 100` -> `0..49 DEV` (`2,934` clusters, `32,177` genes, `72,467` `Ψ` loci), `50..74 VAL_DEV` (`1,433` / `15,750` / `34,202`, **SEALED**), `75..99 VAULT_FINAL` (`1,469` / `15,314` / `32,104`, **SEALED**). Cross-split gene overlap verified `0`.
  - `splits/cluster_splits.tsv` SHA256: `c875f72027ec875c534d765c44d7d4553e82e8b7f4f42dc11a63a43d9b809bf8`; `splits/.vault_locked` (`0444`).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python `DEV` Extraction & Folding Pipeline (`scripts/`):**
  - [`build_unified_psi.py`](../../Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar/scripts/build_unified_psi.py) (`revcomp`, `read_xlsx_sheet`, `classify_motif`) -> builds unified `hg38` `Ψ` catalog + corrects `GSE201841` -> `GSE212210`.
  - [`lock_splits.py`](../../Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar/scripts/lock_splits.py) -> `GENCODE v45` single-linkage clustering & `splits/.vault_locked`.
  - [`data_qc.py`](../../Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar/scripts/data_qc.py) -> `0 nt` / `±1 nt` concordance & `DRS_DIRECTRMDB` audit.
  - [`extract_arm_a_dev.py`](../../Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar/scripts/extract_arm_a_dev.py) & [`extract_arm_b_dev.py`](../../Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar/scripts/extract_arm_b_dev.py) -> parallel `RNAfold 2.8.0` (`fold_worker`, `parse_dot_bracket`) + `REDIportal v3` window join, strictly excluding `VAL_DEV`/`VAULT_FINAL` on line 1.
- **Pure-Go Confirmatory Engine (`go_engine/`, `GOMAXPROCS=3`, `21.88 s`, `6/6` tests PASS `0.062 s`):**
  - `vault_guard.go` (`LoadVaultGuard`, `AssertDEV`) -> line-1 vault lock enforcement.
  - `stats.go` -> `ComputeMH`, `ComputeMHWithClusterBootstrap` (`cluster_id`), `FitRidgeLogit`, `FitOLS`, `BenjaminiHochberg`, `HolmFWER`.
  - `arm_a.go` (`LoadArmAData`, `RunArmA`, `fitArmAStoich`) & `arm_b.go` (`LoadArmBData`, `RunArmB`, `fitWithinHairpinTripletDiff`, `fitSameVsOppPM15`, `fitArmBStoichDose`).
  - `eval_harness.go` (SHA256 `83f98852742273df989481e41314759e1e26def2694ed0657e0dab7051a0b0ce`) -> `EvaluateArmA`, `EvaluateArmB`.
  - `engine_test.go` -> `TestVaultGuardRejectsHoldout`, `TestGradientFiniteDiffParity`, `TestArmAOracleFail`, `TestArmBOracleFail`, `TestSanitizeForJSON`, `TestArmBFWERAlignment`.

**Non-Obvious Biological & Mapping Traps Exposed:**
1. **`PRAISE`/`BID-seq` `±1 nt` Poly-U Deletion Jitter:** `PRAISE ∩ BACS` jumps from `239` (`r_s = 0.642, r_p = 0.868`) at `0 nt` to **`358` (`r_s = 0.699, r_p = 0.905`)** at `±1 nt`, directly measuring bisulfite deletion-position ambiguity inside poly-U tracts vs single-base chemical `BACS`.
2. **`TRUB1 GUΨCN` ↔ `5'-GA` Pairing Illusion:** Because `+1 C` base-pairs opposite `5'-G` of `ADAR` `A`, unconditioned `A:Ψ` looks hypomethylated purely from `5'-GA` sequence suppression (`~16×` slower deamination). Triplet conditioning eliminates this cleanly (`5'-G` rate `29.9%–37.1%` at `A:Ψ` vs `29.2%–31.8%` at `A:U`).
3. **Short-Read Unique-kmer `Alu`-Margin Artifact (Key Arm B Discovery):** Because short-read bisulfite/chemical `Ψ` callers (`BID-seq`/`PRAISE`/`BACS`) demand unique k-mer alignment, called `Ψ` anchor at **Alu margins**, whereas `REDIportal` `ADAR` hyper-editing peaks inside **unmappable inverted-Alu repeat cores** `100–150 nt` away—manufacturing a completely synthetic distance decay (`B2_pm15` negative slope)!

---

## 5. Verified Quantitative Results & Audit Ledger

### `DEV` Cross-Assay Shape & Compartment Distribution (`DATA_QC.md`)

| Assay | `DEV` Sites | `N_eff` (Clusters) | `5UTR` | `CDS` | `CANON_STOP` | `3UTR` | `ncORF_comp` (`prim`) | `ncStop_comp` (`prim`) | `TRUB1` | `POLY_U` | `A:Ψ` (`REDInet>=0.5`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BIDSEQ` | 845 | 131.4 | 44 | 507 | **4** | 283 | 31 (4) | **2** (1) | 36 | 60 | 425 (**9**) |
| `PRAISE` | 1,088 | 203.7 | 24 | 705 | **1** | 312 | 29 (3) | **4** (1) | 77 | 64 | 421 (**8**) |
| `BACS` | 687 | 179.0 | 34 | 433 | **2** | 197 | 27 (7) | **3** (2) | 75 | 33 | 264 (**3**) |

### Arm A (`syn115`) & Arm B (`syn119`) `v0.05` Results (`results.tsv` / `v0.05_summary.json`)
- **Arm A Conditioned MH Enrichment:** **`0 / 30` endpoints pass `FDR <= 0.10` (all `FDR = 1.000`)**. Naive unconditioned `canon_stop_vs_3utr` (`BIDSEQ OR=5.251, cmh_p=2.45e-4, boot_p=0.035`; `BACS OR=3.970, boot_p=0.250`) and `ncorf_stop_comp` (`PRAISE OR=4.019, boot_p=0.069`; `BACS OR=4.816, boot_p=0.104`) vanish under exact `5-mer + compartment + dist_3p` conditioning and `1–4` site sparsity.
- **Arm A Isolated Mechanical Stoichiometry Flag (`is_uorf`):** `BIDSEQ` (`n=836, n_feat=10, beta_logit=-0.632 [-1.004, -0.264], boot_p=0.0030, FDR=0.045`) fails `PRAISE` (`FDR=0.165, n_feat=10`) and `BACS` (`FDR=0.790, n_feat=10`), fails inside `5UTR` alone (`p = 0.152, 0.119, 0.461`) and `CDS` `uoORF` alone (`p = 0.160, 0.704, 0.553`), and collapses power (`~5` in `VAULT_FINAL`).
- **Arm B Direct Duplex & Dose Tests (`FWER = 1.0` across all discrete & dose arms):**
  - Direct `(i:j)` `A:Ψ` vs same-hairpin `A:U`: `BIDSEQ` (`n_cl=11, totA=7, OR=2.224, boot_p=0.230`), `PRAISE` (`n_cl=8, totA=6, OR=2.032, boot_p=0.407`), `BACS` (`n_cl=6, totA=3, OR=2.000, boot_p=0.571`).
  - `B1_gtex_ed_within_hairpin_triplet` (`boot_p = 0.352, 0.846, 0.498`); `B2_pm15_vs_pm30_150` (`OR = 0.877, 0.954, 0.689`, `boot_p = 0.696, 0.866, 0.333`); `B2_pm15_same_vs_opp_gtex_ed` (`boot_p = 1, 0.616, 1`); `B3_stoich_dose_gtex_ed` (`+0.0236, -0.0290, -0.0028`, `boot_p = 0.178, 0.155, 0.915`); same-library `BACS HeLa Table 10` (`611` `DEV` `A-to-I`): **`0`** within `±250 nt` of any `BACS Ψ`.
- **Arm B Spatial Alu-Edge Artifact Proof (`B2_pm15_gtex_ed` `BACS beta = -0.000262, boot_p = 0.0010, FWER = 0.0210` vs `PRAISE FWER = 0.320`, `BIDSEQ 0.608`):**

| Subset | `[1,15]` nt | `[16,30]` nt | `[31,60]` nt | `[61,100]` nt | `[101,150]` nt | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| **`NON_ALU`** `REDInet>=0.5` (`BIDSEQ` / `PRAISE` / `BACS` sites/nt) | `2.47 / 2.67 / 1.87` | `2.33 / 2.27 / 2.13` | `2.00 / 2.00 / 1.43` | `2.65 / 2.50 / 2.00` | `1.86 / 2.40 / 1.64` | **Completely flat** (`0` suppression) |
| **`ALU`** `REDInet>=0.5` (`BACS`, `med |d|=141.5 nt`) | **`0.20`** | `0.60` | `0.67` | `1.30` | **`2.08`** | **`10×` monotonic rise outward into Alu core** (`BIDSEQ 2.27->3.38`, `PRAISE 3.87->4.58`) |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** Both hypotheses died cleanly on `DEV` without touching `VAL_DEV`/`VAULT_FINAL`. Stop-codon/ncORF `Ψ` recoding lacks sample size (`1–4` sites/chemistry), while Alu dsRNA editing (`syn119`) is physically inaccessible to short-read unique-kmer `Ψ` callers (`BID-seq`/`PRAISE`/`BACS`), which falsely look anti-correlated due to Alu-boundary anchoring (`median |d| = 114–141.5 nt`).
- **Reusable Technical Salvage:**
  - `go_engine/stats.go` (`ComputeMHWithClusterBootstrap`, `HolmFWER`) and `extract_arm_b_dev.py` (`RNAfold 2.8.0` batch worker + triplet `(5', A, 3')` pairing extractor).
  - Verified QC rule: **Never use `DRS_DIRECTRMDB` (`4.85%–10.48%` recall)**, always verify `GSE` species (`GSE201841` ≠ human), always check `Alu` vs `NON_ALU` spatial radial gradients for any short-read epitranscriptomic modification co-occurrence test.
- **No Immediate Spinoff Recommended:** Leave `transcode_riboseq_ncorfs_nar2026` and `rediportal_v3_nar2025_editing` as `RICH_RESIDUAL` for non-`Ψ` tracks.

---

## 7. Resurrection Conditions & First Steps

Resurrect **only** when native single-molecule long-read modification basecalling solves repeat mapping and co-occurrence simultaneously:
1. **For Arm A (`CDS Ψ` Elongation Pausing, not stop recoding):** Because `CDS` `Ψ` is dense (`433–705` `DEV` sites/chemistry), pair quantitative `BIDSEQ`/`PRAISE`/`BACS` stoichiometry with **matched WT vs `TRUB1`/`PUS7`/`DKC1` KO ribosome profiling** (new vault split required because `2,934` `GENCODE v45` clusters are `DEV`-exposed).
2. **For Arm B (`Alu` `Ψ` × `A-to-I` Cis-Coupling):** Require native **`ONT RNA004` (`Dorado pseU` + `A-to-I`)** co-called on single full-length Alu dsRNA molecules, bypassing both short-read unique-kmer boundary bias and legacy `RNA002` `DRS_DIRECTRMDB` noise.
