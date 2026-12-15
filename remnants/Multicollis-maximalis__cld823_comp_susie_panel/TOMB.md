# `TOMB.md` — `Multicollis-maximalis__cld823_comp_susie_panel`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.05` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Runtime Reference Warning:** `docs/triage/PRIMITIVES_REGISTRY.md` still lists `workspaces/cld823_comp_susie_panel/go_probe/` as `code_ref` for `P-191` (`TRACK_LOCAL_CODE`).
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld823_comp_susie_panel`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld823_comp_susie_panel`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld823_comp_susie_panel` (`P-191` `Comp-SuSiE`, `AvsB A+A syn141`: `P-105 + P-97`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c` (benchmark base `d36e3a9`)
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at `v0.05` on `DEV`)
- **Original Footprint:** `569,506` bytes (`~556.2 KB`; `6` Go files `~132 KB`, `6` Python scripts `~55 KB`, `3` manifests `~328 KB`, QC/JSON/docs `~44 KB`)
- **Vault Status:** `VAL_DEV & VAULT_FINAL = 100% SEALED UNTOUCHED` across `MAGE`, `Tahoe-100M` (`344`/`321` wells), and `CHyMErA-seq` (`128` guides)
- **Registry Link:** `P-191` (`TRACK_LOCAL_CODE`) in `docs/triage/PRIMITIVES_REGISTRY.md`; spawned `cld823s1_tahoe_survival_deconfound`
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise (`P-191` `Comp-SuSiE`):** Fine-map compositional count vectors $C_i \in \mathbb{N}_0^K$ ($M_i = \sum_{k=1}^K C_{ik}$) across multiple cohorts without simplex closure artifacts by anchoring all $K-1$ additive log-ratios (`ALR`) against a conserved empirical invariant reference category $k_{\text{ref}}$ (`>= 50%` non-zero prevalence) inside a **Dirichlet–Multinomial IBSS** (`Comp-SuSiE`) model with scalar concentration parameter $A_0$, Firth ridge stabilization (`firthLambda = 0.05`), and covariates $Z$:
  $$\eta_{ik} = \alpha_k + Z_i \gamma_k + \sum_{l=1}^L X_i b_{lk}, \qquad \alpha_{k_{\text{ref}}} \equiv 0, \quad b_{l, k_{\text{ref}}} \equiv 0,$$
  comparing directly against Hoffman (2025) **`crumblr-SuSiE`**, `SuSiE-CLR`, `mvSuSiE-CLR`, and `LeafCutter-RankINT-SuSiE`.
- **Pre-Registered Confirmatory Gates:**
  1. Beat or match `crumblr-SuSiE` and `SuSiE-CLR` on 5-fold cross-validated held-out Multinomial Log-Likelihood (`delta_mnll`) and Dirichlet-Multinomial LL (`delta_dmll`).
  2. Suppress semi-synthetic ghost credible sets under dominant-component shift (`O(1/K)` CLR drift mirage) cleanly below incumbents.
  3. Replicate external sQTL credible sets (`MAGE -> GEUVADIS`) with sharper splice-site localization (`<= 50 bp`).

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Stage-2B Live Panel Triage (`8 -> 3` Surviving Cohorts):**
  1. **`MAGE` (`leafcutterRatios.filtered.MAGE.v1.0.txt.gz` `230.11 MB` + NYGC `chr21`/`chr22` VCFs):** `878` `K >= 3` splicing clusters across `730` clean donors (`NA11919`/`SRR19762653` 2026-04-03 sample swap excluded, `HG00237` retained; `93` `GEUVADIS`-overlapping vs `637` strictly disjoint donors); **`487` `DEV` clusters** (`36` dense `DEV` loci spanning `1,990,379` variants; covariates `5` gPCs + `15` PEER + sex). External replication: `GEUVADIS QTD000114.credible_sets.tsv.gz` (`2.0 MB`).
     - *Unit:* `5-Mb` LD-blocks union-find merged across spanning genes (`chr21`/`chr22`).
  2. **`Tahoe-100M` (`obs_metadata.parquet` `2.29 GB`, streamed then deleted):** `95,624,334` QC cells -> `1,344` wells × `K = 50` cell lines (`P = 128` drug/MOA/target/dose/14-plate features); **`679` `DEV` wells** (`p50 = 67,223` cells/well, zero frac `0.0013`), `344` `VAL_DEV`, `321` `VAULT_FINAL`.
     - *Unit:* `canonical_smiles` (`DMSO_TF` split deterministically by `plate`: `DMSO_PLATE_{plate}`).
  3. **`CHyMErA-seq` (`GSE291610_chymera_seq_adata.h5ad` `700.14 MB`):** `21,134` QC nuclei across `274` `hgRNA` guides × `K = 5` states (`Neuroepithelial_0`, `Neurons_1`, `Radial glia_2`, `Endoderm_3`, `Mesoderm_4`), `P = 20` gene features; **`146` `DEV` guides** (`141` perturb + `5` NT, `p50 = 44` nuclei/guide, `zero_frac = 0.1575`).
     - *Unit:* Target `gene` (and `guide` ID for negative controls).
  - **Pruned in Stage-2B:** `GEUVADIS` raw counts (missing fast HTTP junction ints), `OneK1K` (`980`-donor Zenodo), `Danenberg 2022` IMC (`Zenodo 7324285`), `Sun2025` CRISPRon-BE (proportions only), `Tara Oceans`.
- **Single Immutable Salt (`50 / 25 / 25`):** `REPO_SALT = "multicollis_cld823_comp_susie_v1_20261215"`, `int(SHA256(f"{SALT}:{cohort}:{unit_id}")[:16], 16) % 100`, locked via `O_CREAT|O_EXCL|O_NOFOLLOW` + `splits/SPLIT_LOCKS.sha256`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Pure-Go Inference & Benchmark Engine (`go_probe/`, runtime `2108.33 s` = `35m10s`, `7/7` tests PASS, `cmd/eval_harness/main.go` SHA256 `a8c7acf2c6c1512a2e84163352406cade891eef12ccbb1b0e236f02575e8ca10`):**
  - `internal/dm/dm.go`: Dirichlet-Multinomial log-likelihood & Fisher weights (`Comp-SuSiE` reference concentration model).
  - `internal/compsusie/compsusie.go`: `Comp-SuSiE` multivariate ALR IBSS + Firth ridge solver + unit tests (`compsusie_test.go`).
  - `internal/baselines/baselines.go`: `normCDF`, `choleskySPD`, `factorWLS`, `projectWLS`, `fitWeightedUniSuSiE` (`crumblr-SuSiE` exact asymptotic DM-CLR precision weighting), `clrMatrix`, `SuSiE-CLR`, `mvSuSiE-CLR`, `LeafCutter-RankINT-SuSiE`.
  - `cmd/eval_harness/main.go`: `runMagePanel`, `runTahoePanel`, `runChymeraPanel`, `runSemiSyntheticRealOracle`, `eval5FoldCV`, `checkOracleFail`.
  - `scripts/`: `stage2b_triage.py`, `extract_panel_tables.py`, `lock_splits.py`, `prepare_dev_loci.py`, `data_qc.py`, `zip_range_ls.py`.

**Non-Obvious Statistical Traps Exposed:**
1. **`O(1/K)` CLR Decay Makes `crumblr` Beat `ALR` at Moderate/High $K$:** On `Tahoe-100M` (`K = 50`), simplex geometric-mean drift from one dominant perturbation is only `~2%`, so `crumblr-SuSiE` drops semi-synthetic ghosts to **`2.2%`** in `< 10 s` vs `~35 min` for DM-IBSS!
2. **Scalar $A_0$ + Isotropic Prior $I_{K-1}$ Explodes Ghosts Under Treatment Overdispersion:** Fitting a single scalar concentration $A_0$ plus isotropic $I_{49}$ in `Tahoe` (`p50 = 67,223` cells/well) forced `Comp-SuSiE` to dump extra dispersion into spurious non-reference slopes (**`96.1%` ghost rate at $K = 50$**).
3. **`LeafCutter-RankINT` Destroys Count Likelihood:** Applying Rank-INT directly to compositional splicing ratios yields **`-20.037`** (`MAGE`) and **`-15126.65`** (`Tahoe`) out-of-sample MNLL collapse.

---

## 5. Verified Quantitative Results & Audit Ledger

### `MAGE` (`36` `DEV` Loci, `730` Clean / `637` `GEUVADIS`-Disjoint Donors)

| Method | 5-Fold `mean_delta_mnll` `[95% CI]` | `mean_delta_dmll` | CSs (`Multi`) | `GEUVADIS` (`9` in win: `730` / `637`) | Splice Prox `<=50` / `<=500 bp` | `K=3` Ghost Rate |
|---|---|---|---|---|---|---:|
| **`crumblr-SuSiE`** | **`+2.348`** `[+0.573, +4.751]` | `+0.162` | `123` (`16`) | **`4 / 3`** | **`3/116`** / `16/116` | `1.0` |
| `Comp-SuSiE` (`P-191`) | `+1.676` `[+0.326, +3.955]` | **`+0.241`** | `52` (`11`) | `2 / 3` | `0/91` / `8/91` | **`0.25`** |
| `SuSiE-CLR` | `+1.147` `[-0.237, +3.416]` | `+0.173` | `103` (`16`) | **`4 / 4`** | `1/98` / `14/98` | `1.0` |
| `mvSuSiE-CLR` | `+1.018` `[-0.260, +3.075]` | `+0.157` | `24` (`23`) | `1 / 1` | `1/91` / `16/91` | `1.0` |
| `LeafCutter-RankINT-SuSiE` | `-20.037` `[-35.299, -8.581]` | `-2.072` | `81` (`18`) | `3 / 4` | `1/75` / `7/75` | `1.0` |

### `Tahoe-100M` (`679` `DEV` Wells × `50` Cell Lines, `P = 128`) & `CHyMErA-seq` (`146` `DEV` Guides × `5` States)
- **`Tahoe-100M` 5-Fold CV `mean_delta_mnll` / `K=50` Ghost Rate (`dom_comp=48`):**
  - **`crumblr-SuSiE`:** **`+8564.09`** (`+78.53` DMLL), `43` CSs, **`2.2%` ghosts**!
  - `mvSuSiE-CLR`: `+8554.77` (`+78.47`), `2` CSs, `75.7%` ghosts; `SuSiE-CLR`: `+8437.08`, `63` CSs, `46.5%` ghosts.
  - **`Comp-SuSiE` (`P-191`):** **`+8001.78`** (`+74.25`), `7` CSs (`ref=SW 900`: `log_dose`, `MOA:Protein synthesis inhibitor` `37` neg / `0` pos lines, `RAF`, `MTOR`, `MAPK`, `ALDH2`, `HMGCR`), **`96.1%` ghosts**.
  - `LeafCutter-RankINT-SuSiE`: `-15126.65`, `100%` ghosts.
- **`CHyMErA-seq` (`P = 20`, `146` guides):** **`0` CSs across all 5 methods** (`Comp-SuSiE Firth=0.05` `mnll=+0.000037`, `half_split_conc = -0.118`, `perm_null=0/30`; `crumblr -0.204`; `SuSiE-CLR -0.421`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Cause:** Converged `crumblr-SuSiE` (`2025`) dominates `Comp-SuSiE` in both high-power cohorts (`+2.348 vs +1.676` `MAGE`; `+8564.09` & `2.2%` ghosts vs `96.1%` in `Tahoe`), is `~200×` faster (`<10s` vs `35m10s`), and avoids forcing splice-flux switching into a single uncoupled ALR baseline. `CHyMErA-seq` lacks power at discrete 5-state count resolution (`NO_VIABLE_SPINOFF`).
- **Spinoff Triggered & Also Tested:** `Tahoe-100M`'s recovered viability slopes (`MOA:Protein synthesis inhibitor` `37` neg / `0` pos lines) spun off [`cld823s1_tahoe_survival_deconfound`](../Multicollis-maximalis__cld823s1_tahoe_survival_deconfound/TOMB.md) (subsequently falsified at Stage 1 on `24h` timing).
- **`P-191` Disposition:** Remains `TRACK_LOCAL_CODE` (`go_probe/` referenced by `docs/triage/PRIMITIVES_REGISTRY.md`); not promoted to `kernels/go/`.

---

## 7. Resurrection Conditions & First Steps

Resurrect reference-anchored compositional IBSS **only** under:
1. Low-$K$ (`K <= 6`), heavily closed cohorts (`K=3` dominant-component regime where `crumblr-SuSiE` hit `100%` semi-synthetic ghosts in `MAGE`), paired with **per-observation or covariate-dependent DM overdispersion** (replacing scalar $A_0$) and non-isotropic structured priors.
2. Before deleting `workspaces/cld823_comp_susie_panel`, either mark `P-191` retired/graveyard-archived in `docs/triage/PRIMITIVES_REGISTRY.md` or copy `internal/compsusie/` if needed.
