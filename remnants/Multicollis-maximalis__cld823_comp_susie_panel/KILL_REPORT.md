# Kill Report — `cld823_comp_susie_panel` (`P-191` `Comp-SuSiE`)

- **Track ID:** `cld823_comp_susie_panel`
- **Track Name:** `P-191` (`Comp-SuSiE`): Closure-Free Reference-Anchored Dirichlet-Multinomial IBSS Fine-Mapping Across Open Compositional Genomics Cohorts
- **Verdict:** **`DROPPED` (Fast-Kill at `v0.05` on `DEV`; `VAL_DEV` & `VAULT_FINAL` 100% SEALED)**
- **Date / Benchmark Commit:** `2026-12-15` | Base commit `d36e3a9` | Locked `go_probe/cmd/eval_harness/main.go` SHA256 `a8c7acf2c6c1512a2e84163352406cade891eef12ccbb1b0e236f02575e8ca10`
- **Eval Runtime:** `2108.33s` (`35m10s`, `2026-12-15T13:29:20Z` → `2026-12-15T14:04:28Z`)

---

## 1. Executive Decision

`Comp-SuSiE` (`P-191`) is cleanly **falsified at `v0.05` on `DEV`** against converged incumbent Hoffman (2025) `crumblr-SuSiE` and standard `SuSiE-CLR` across all three surviving Stage-2B compositional genomics cohorts (`MAGE` splicing, `Tahoe-100M` single-cell cell-line abundance, and `CHyMErA-seq` microexon perturbation state counts). Because `Comp-SuSiE` loses on held-out predictive log-likelihood in both high-power cohorts (`MAGE` and `Tahoe-100M`), trails incumbents on external `GEUVADIS` credible-set replication and splice-site proximity in `MAGE`, suffers severe semi-synthetic ghost inflation at high $K$ (`96.1%` vs. `crumblr-SuSiE`'s `2.2%` on `Tahoe-100M`, $K=50$), and finds `0` credible sets on `CHyMErA-seq` (`DEV`), we execute an immediate Fast-Kill without unsealing `VAL_DEV` or `VAULT_FINAL`.

---

## 2. Stage-2B Live Multi-Cohort Triage Summary (8 → 3 Cohorts)

All 8 Stage-2A panel candidates were probed live for open raw integer count $(C_i, G_i/X_i)$ availability and fast HTTP extraction (`<= 5–10 GB`):

| Cohort | Stage-2B Disposition | Reason / Extracted `DEV` Scope |
|---|---|---|
| `MAGE` (`leafcutterRatios.filtered.MAGE.v1.0.txt.gz` + NYGC `chr21`/`chr22` VCFs) | **KEPT (`DEV=487` clusters)** | Raw integer `num/denom` counts (`230.11 MB` via HTTP-Range); `730` clean donors (`NA11919`/`SRR19762653` removed per `2026-04-03` swap fix, `HG00237` retained; `93` GEUVADIS overlaps flagged, `637` strictly disjoint); `36` dense `DEV` `chr21`/`chr22` clusters mapped across `1,990,379` variants; external `GEUVADIS QTD000114.credible_sets.tsv.gz` (`2.0 MB`) held as replication reference. |
| `Tahoe-100M` (`obs_metadata.parquet` `2.29 GB`) | **KEPT (`DEV=679` wells)** | Streamed `95,624,334` full-QC single cells into `1,344` wells × `50` cell lines (`P=128` drug/MOA/target/dose/plate features); `DEV` SMILES-disjoint `679` wells (`p50=67,223` cells/well, `14` plates); raw parquet deleted immediately after extraction. |
| `CHyMErA-seq` (`GSE291610_chymera_seq_adata.h5ad` `700.14 MB`) | **KEPT (`DEV=146` guides)** | Extracted `21,134` QC nuclei across `274` guides × `5` Leiden states (`DEV` gene-disjoint `146` guides = `141` perturbations + `5` negative controls; `p50=44` nuclei/guide, `zero_frac=0.1575`). |
| `GEUVADIS` (raw counts arm) | **PRUNED** | Missing raw ENA/raw junction integer count access in fast slice (retained `QTD000114.credible_sets.tsv.gz` strictly as external CS replication ref). |
| `OneK1K` (`980`-donor Zenodo) | **PRUNED** | Access/payload structure unsuitable inside fast Stage-2B HTTP slice. |
| `Danenberg 2022` IMC (Zenodo `7324285`) | **PRUNED** | Pruned during live Stage-2B triage after dataset inspection/coverage check (`L2_PROBED`). |
| `Sun2025` CRISPRon-BE | **PRUNED** | Only normalized proportions accessible rather than required raw integer counts (`L2_PROBED`). |
| `Tara Oceans` | **PRUNED** | Pruned during live Stage-2B triage (`L2_PROBED`). |

---

## 3. `v0.05` `DEV` Benchmark Results (Pure Go, `7/7` Unit/Oracle Tests Pass)

### A. `MAGE` (`36` `DEV` Loci, `N=730` Clean / `637` `GEUVADIS`-Disjoint Donors)

| Method | 5-Fold Donor-CV `mean_delta_mnll` [95% CI] | `mean_delta_dmll` | Total CSs | Multi-Comp Loci | `GEUVADIS` Hits (`9` in win: Full `730` / Disjoint `637`) | Splice Proximity (`<= 50 bp` / `<= 500 bp`) | Semi-Synth `K=3` Ghost Rate (`10` reps, `recall=1.0`) |
|---|---|---|---|---|---|---|---|
| **`crumblr-SuSiE`** | **`+2.348`** [`+0.573`, `+4.751`] | `+0.162` | `123` | `16` | **`4` / `3`** | **`3/116`** / `16/116` | `1.0` |
| `Comp-SuSiE` (`P-191`) | `+1.676` [`+0.326`, `+3.955`] | **`+0.241`** | `52` | `11` | `2` / `3` | `0/91` / `8/91` | `0.25` |
| `SuSiE-CLR` | `+1.147` [`-0.237`, `+3.416`] | `+0.173` | `103` | `16` | **`4` / `4`** | `1/98` / `14/98` | `1.0` |
| `mvSuSiE-CLR` | `+1.018` [`-0.260`, `+3.075`] | `+0.157` | `24` | `23` | `1` / `1` | `1/91` / `16/91` | `1.0` |
| `LeafCutter-RankINT-SuSiE` | `-20.037` [`-35.299`, `-8.581`] | `-2.072` | `81` | `18` | `3` / `4` | `1/75` / `7/75` | `1.0` |

### B. `Tahoe-100M` (`N=679` `DEV` Wells × `K=50` Cell Lines, `P=128` Features)

| Method | 5-Fold Scaffold-Unit CV `mean_delta_mnll` [95% CI] | `mean_delta_dmll` | Full `DEV` CSs | Semi-Synth `K=50` Ghost Rate (`dom_comp=48`, `10` reps, `recall=1.0`) |
|---|---|---|---|---|
| **`crumblr-SuSiE`** | **`+8564.09`** [`+3629.15`, `+13320.33`] | **`+78.53`** | `43` | **`0.022`** |
| `mvSuSiE-CLR` | `+8554.77` [`+3607.12`, `+13318.14`] | `+78.47` | `2` | `0.757` |
| `SuSiE-CLR` | `+8437.08` [`+3612.16`, `+13319.94`] | `+76.88` | `63` | `0.465` |
| `Comp-SuSiE` (`P-191`) | `+8001.78` [`+3099.93`, `+12828.87`] | `+74.25` | `7` (`ref=SW 900`) | `0.961` |
| `LeafCutter-RankINT-SuSiE` | `-15126.65` [`-20514.02`, `-10332.44`] | `-126.54` | `37` | `1.0` |

*(Note: `Comp-SuSiE` full-`DEV` `7` CSs anchored to `ref=SW 900`: `log_dose`, `MOA:Protein synthesis inhibitor` with `37` neg / `0` pos lines, `MOA:RAF inhibitor`, `TGT:MTOR`, `MOA:Other MAPK inhibitor`, `TGT:ALDH2`, `TGT:HMGCR`.)*

### C. `CHyMErA-seq` (`N=146` `DEV` Guides × `K=5` States, `P=20` Features)

- **Full `DEV` Credible Sets:** **`0` across all 5 methods** (`Comp-SuSiE` `ref=Neurons_1`).
- **5-Fold CV `mean_delta_mnll`:** `Comp-SuSiE Firth=0.05`: `+0.000037` (`[-0.000041, +0.000098]`); `Firth=0.0`: `+0.000035`; `LeafCutter-RankINT-SuSiE`: `-0.166`; `crumblr-SuSiE`: `-0.204`; `SuSiE-CLR`: `-0.421`; `mvSuSiE-CLR`: `-0.424`.
- **Null / Half-Split Checks:** `perm_null_fp_out_of_30`: `SuSiE-CLR=2`, `LeafCutter-RankINT=1`, `Comp-SuSiE=0`, `crumblr=0`, `mvSuSiE=0`; `half_split_conc`: `Comp-SuSiE_beta_corr = -0.118`.
- **Semi-Synthetic `K=5` (`dom_comp=0`, `10` reps, `recall=1.0`):** Ghost rates: `Comp-SuSiE=0.0`, `crumblr-SuSiE=0.40`, `SuSiE-CLR=0.425`, `LeafCutter-RankINT=0.50`, `mvSuSiE-CLR=0.775`.

---

## 4. Root-Cause Anatomy of Falsification

1. **$O(1/K)$ CLR-Closure Decay Defeats Reference Anchoring at Moderate/High $K$:** On `Tahoe-100M` ($K=50$), centered log-ratio geometric-mean drift from a single perturbed cell line is only $O(1/K) \approx 2\%$. Consequently, Hoffman (2025) `crumblr-SuSiE` already reduces semi-synthetic ghosts to **`2.2%`** while delivering higher out-of-sample multinomial LL (`+8564.09` vs. `+8001.78`) in `<10s` vs. `~35 min` for iterative DM-IBSS.
2. **High-$M$ Drug-Dependent Overdispersion & Isotropic Prior Misspecification:** In `Tahoe-100M` (`p50=67,223` cells/well), wells exhibit strong treatment-dependent overdispersion. Fitting a single scalar concentration $A_0$ plus a dense isotropic prior $I_{49}$ across $K-1=49$ coordinates causes `Comp-SuSiE` to absorb variance into spurious sparse non-reference slopes, exploding its $K=50$ semi-synthetic ghost rate to **`96.1%`**.
3. **Conserved Splice-Flux Switching vs. Unbounded Single-Intron Expansion (`MAGE`):** Biological sQTLs primarily redistribute bounded splice reads across competing junctions rather than exploding a single non-reference intron relative to a fixed baseline. `crumblr-SuSiE`'s exact asymptotic DM-CLR precision weighting captures this switching cleanly (`+2.348` MNLL, `4/9` GEUVADIS full-cohort hits, `3/116` CSs within `<= 50 bp` of annotated splice sites) and dominates `Comp-SuSiE` (`+1.676` MNLL, `2/9` GEUVADIS full-cohort hits, `0/91 <= 50 bp`).
4. **Statistical Power Floor (`CHyMErA-seq`):** With `146` `DEV` guides spanning `18` genes (`~4–8` guides/gene) and `p50=44` nuclei/guide, discrete 5-state perturbation counts carry insufficient signal for any sparse fine-mapper (`0` CSs across all 5 methods; `Comp-SuSiE_beta_corr = -0.118`), even though `Comp-SuSiE` cleanly prevents pseudocount distortion (`+0.000037` vs. `-0.204` to `-0.424` MNLL).

---

## Post-Kill Dataset Salvage & Spinoff Reflection

- **`Tahoe-100M` (`RICH_RESIDUAL` — Strong Spinoff Candidate: Cell-Village Viability-Selection vs. Transcriptome Decoupling):**
  - *What `DEV` showed:* In `Tahoe-100M` `DEV` (`679` drug-disjoint wells, `p50=67,223` cells/well), `Comp-SuSiE` anchored on `SW 900` recovered strong drug-class survival signatures including `MOA:Protein synthesis inhibitor` (`37` negative vs. `0` positive cell-line slopes) alongside `log_dose`, `MOA:RAF inhibitor`, `TGT:MTOR`, `MOA:Other MAPK inhibitor`, `TGT:ALDH2`, and `TGT:HMGCR`, plus substantial plate-to-plate depth variation (`61k–97k` across `14` plates).
  - *Analytical implication beyond `P-191`:* Any single-cell perturbation atlas pooled as a multi-line cell village experiences massive cell-line survival attrition (compositional bottlenecking) across cytotoxic drug classes. Standard differential expression or compositional abundance analyses treat post-treatment cell-line fractions as passive endpoints rather than using well-level cell-line survival shares (`1,344 × 50` integer table already extracted at `< 2 MB`, no `2.29 GB` parquet download required) jointly with cell-level transcriptional stress/cell-cycle programs to decouple **cell-line death/selection** from **cell-intrinsic transcriptional drug response**.
  - *Proposed spinoff & split hygiene:* Launch a targeted spinoff modeling differential drug sensitivity (e.g., `crumblr`-weighted log-ratios or cell-line-aware survival hazard against `DepMap`/`PRISM` drug-sensitivity ground truth or transcriptional response decoupling). Note that `679` SMILES-disjoint `DEV` wells are already exposed to exploratory inspection (`VAL_DEV=344` and `VAULT_FINAL=321` remain 100% sealed); any spinoff reusing `Tahoe-100M` must freeze predictions strictly against sealed `VAL_DEV`/`VAULT_FINAL` or validate on an independent external viability cohort (`PRISM`/`GDSC`). Cheapest `v0.05` probe (`< 15 min` on `< 2 MB` existing well-by-line matrix): test whether `crumblr` cell-line log-abundance slopes predict external drug-mechanism sensitivity without collapsing under plate depth shift.
- **`MAGE` (`RICH_RESIDUAL` — Narrow Mechanistic Residual Only):**
  - *What `DEV` showed:* `crumblr-SuSiE` already beats `Comp-SuSiE` on held-out MNLL (`+2.348` vs. `+1.676`), `GEUVADIS` full-cohort replication (`4/9` vs. `2/9`), and `<= 50 bp` splice proximity (`3/116` vs. `0/91`), confirming standard weighted CLR fine-mapping is largely adequate—except `LeafCutter-RankINT-SuSiE` severely harms multinomial fit (`-20.037` MNLL) and `crumblr-SuSiE` still triggers `100%` semi-synthetic ghosts under extreme single-intron dominance (`K=3`). Because all `36` `DEV` `chr21`/`chr22` loci were exposed here, any future `MAGE` follow-up must lock new `DEV` loci on untouched chromosomes or validate externally on `GTEx`/`GEUVADIS`, focusing strictly on **junction-switching invariance / isoform-physics priors** rather than reference-anchor regression.
- **`CHyMErA-seq` (`NO_VIABLE_SPINOFF` on Discrete 5-State Guide-Level Counts):**
  - `NO_VIABLE_SPINOFF` on discrete 5-state cluster proportions: `146` `DEV` guides (`p50=44` nuclei/guide, `0` CSs across all `5` methods, `Comp-SuSiE_beta_corr = -0.118`) lack statistical power for fine-mapping at discrete cell-state resolution. (Continuous single-cell transcriptome / pseudotime trajectory analysis per cell—not guide-level 5-state compositional counts—would be required, which is outside this compositional panel's count table.)
