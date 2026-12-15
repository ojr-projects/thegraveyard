# `TOMB.md` — `Multicollis-maximalis__syn120_mirna_chromatin_processing`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.05` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__syn120_mirna_chromatin_processing`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/syn120_mirna_chromatin_processing` (`syn120`)
- **Parent `HEAD` SHA at Compaction:** `33b29a61706951b02c67c6650217daac96bfc684` (internal `v0.05` pre-run review commit `aacf0af2`)
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at `SANDBOX v0.05`, O.J.R. sign-off)
- **Original Footprint:** `6,461,493` bytes (`~6.16 MB`; `5` Python scripts `~66 KB`, `10` Go files `~112 KB`, 2-axis cluster TSVs `~6.20 MB`, `results/` `~27 KB`)
- **Vault Status:** `VAL_DEV (483 locus / 642 study clusters) & VAULT_FINAL (505 locus / 586 study clusters) = 100% SEALED UNTOUCHED`
- **External Registry Updates Recorded:** Dataset cards `mirnatissueatlas_2027.md` & `chip_atlas_v3_nar2024.md` tagged `L2_PROBED` + `RICH_RESIDUAL`; `P-190` empirical note logged; spinoff logged in `ANOMALY_INBOX.md`
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Scientific Premise:** Decompose mature human and mouse `miRNA` and tRNA fragment (`tRF`) organ abundance $Y_{g,o}$ (`miRNATissueAtlas 2025/2027`) into **transcriptional promoter/chromatin drive** $\hat{f}(X_{g,o})$ (`ChIP-Atlas BED05`: `ATAC-Seq`, `H3K27ac`, `H3K4me3` at host-gene TSS vs hairpin/paralog windows) and a **post-transcriptional processing residual** $R_{g,o} = Y_{g,o} - \hat{f}(X_{g,o})$, then test:
  1. Cross-organ chromatin predictive variance (`Test 1`, **Island A**: within-locus centered `CLR` ridge regression `FitRidge`; **Island B**: `P-190`-inspired left-censored compositional AFT / Tobit MLE `FitLeftCensoredAFT`) against `HairpinOnly`, `+50 kb` positional decoys, cell-line constant transfer, and static genomic priors.
  2. **`L08` Mechanistic Control (`Test 2`):** On matched `5p`/`3p` mature pairs originating from the same hairpin, test chromatin prediction of **`TotalHairpin = 0.5*(5p + 3p)`** vs **`ArmSelectionRatio = (5p - 3p)`** (expected **`0%`** chromatin explained because transcription affects both arms equally).
  3. **Cross-Species Conservation (`Test 3`):** Test whether chromatin-conditioned residuals $R_{g,o}$ correlate across `hsa ↔ mmu` orthologs across shared `UBERON` organs.
  4. **Human Organoid Maturation Decomposition (`Test 4`):** Test whether organoid-vs-adult chromatin deltas $\Delta\hat{Y}_{\text{chrom}}$ explain organoid-vs-adult small-RNA shifts $\Delta Y$ across `Illumina_healthy` and `DNBSEQ_hzi`.
- **Pre-Registered Kill Gates:**
  - Chromatin model $\hat{f}(X)$ must explain substantial transcriptional variance so residual $R$ isolates processing rather than unmodeled enhancers/cell-type composition.
  - Both `miRNA` and `tRF` chromatin arms must beat organ-block permutation nulls (`p_perm <= 0.05`) with positive `R²_within` and `R²_double_centered`.
  - Organoid chromatin shifts must account for a nontrivial fraction of conserved organoid-vs-adult small-RNA deltas.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Expression Corpora (`B1`, `miRNATissueAtlas 2025 + 2027`, `47` `UBERON` organs):**
  - `hsa miRNA` (`2025` + `2027`): `17,726` `DEV` tissue rows (`31/47` organs `>=1`, `28/47 >=10`, med `74.0`; `Illumina=17,283`, `DNBSEQ_MGI=507`; `1,250 / 2,656` `DEV` vars) + `64` organoids (`SHARED_ORGANOID_ARM`: `Illumina_healthy` Brain `n=9`, Heart `n=3`; `DNBSEQ_hzi` Brain `16`, Heart `7`, Colon `3`, Liver `2`).
  - `mmu miRNA` (`2025` + `2027`): `4,303` `DEV` tissue rows (`40/47` organs, `33/47 >=10`, med `69.5`; `Illumina=3,620`, `DNBSEQ_MGI=683`; `994 / 1,966` `DEV` vars).
  - `hsa tRF` (`2027` only): `2,238` `DEV` rows (`2,174` tissue + `64` organoids; `14/47` organs, `10/47 >=10`; `94.90%` sample `zero_frac_dev`; `247` all-zero samples; `95.1%` organ medians `0`; `1,863 / 4,887` `DEV` vars).
  - `mmu tRF` (`2027` only): **`70` `DEV` rows** (`7/47` organs, **`2/47` with `>=10`**; `91.13%` zeros; `93.5%` organ medians `0`; `2,361 / 5,845` `DEV` vars).
  - Untouched third species in `miRNATissueAtlas 2027`: **`Macaca mulatta` (`49` tissues, `715` samples, `0` rows loaded)**.
- **Chromatin Corpora (`B2`, `ChIP-Atlas v3 BED05`, adult primary organs excluding fetal/embryo):**
  - `hg38 = 478` SRXs (`22` 3-mark organs); `mm10 = 226` SRXs (`27` 3-mark organs).
  - *Mandatory `Bisulfite-Seq` Disclosure:* `ChIP-Atlas` HMR tracks are binary `.bb`/`.bw` (no local `bigBedToBed`/`pyBigWig`), so `v0.05` used **`ATAC-Seq + H3K27ac + H3K4me3`** + static `Pol III` (`BRF1`/`POLR3C`/`SRX19748714`) locus priors.
- **2-Axis Block Split Protocol (`splits/SPLIT_PROTOCOL.md`, Lock `2026-12-15`):**
  - **Immutable Salt (`50 / 25 / 25`):** `REPO_SALT = "syn120_mirna_chromatin_processing_v1"`, `bucket = sha256(REPO_SALT + ":" + kind + ":" + unit_id) % 100`.
  - **Axis 1 (Locus/Paralog/Host-Gene Connected Components):** Merges `hsa`/`mmu` `miRNAs` by canonical `family_stem`, same uppercase `host_gene_name`, or `<= 50 kb` proximity; clusters `tRFs` strictly by cross-species `AA-Anticodon` isoacceptor (`~48` isoacceptors + unmapped singletons) to prevent `50 kb` chr1/chr6 tRNA-array chaining percolation.
    - Counts: `DEV = 962` (`2bedfc72...`), `VAL_DEV = 483` (`ed3a6b68...`, **SEALED**), `VAULT_FINAL = 505` (`1f2ad96c...`, **SEALED**).
  - **Axis 2 (Study Super-Clusters):** Non-SRA project IDs + consecutive SRA run clusters (`gap <= 500` within `(Species, Project, SeqMethod, prefix)`).
    - Counts: `DEV = 1,082` (`acde0fcf...`), `VAL_DEV = 642` (`036e85c8...`, **SEALED**), `VAULT_FINAL = 586` (`f94b8f49...`, **SEALED**). (`SHARED_ORGANOID_ARM` isolated strictly on Axis 1.)
  - Verified `0` overlap across all 3 splits on both axes; RNG seeds: Python `default_rng([120, 20261215])`, Go `rand.NewSource(12020261215)`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python Setup & `DEV` Extraction (`scripts/`):**
  - [`build_locus_catalog.py`](../../Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing/scripts/build_locus_catalog.py) (`canonical_mir_stem`, `canonical_mature_ortholog`, `find_host_gene`, `classify_trf`).
  - [`build_splits.py`](../../Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing/scripts/build_splits.py) (`bucket_split`, SHA256 verification).
  - [`extract_dev_b1.py`](../../Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing/scripts/extract_dev_b1.py) & [`fetch_chipatlas_beds.py`](../../Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing/scripts/fetch_chipatlas_beds.py) -> `study_mean_clr` organ summaries (`0` coerced numerics across `24,401` `DEV` rows) & `BED05` SRX fetching.
- **Pure-Go Engine (`scripts/go/`, `40.57 s` full probe, unit tests in `models_test.go`, `chromatin_test.go`, `vault_test.go`, `main_test.go`):**
  - `pkg/vault/vault.go`: `LoadGuard`, `AssertDevLocus`, `AssertDevStudy`, `AcquireAtomicLock` (`O_CREAT|O_EXCL|O_NOFOLLOW`).
  - `pkg/chromatin/chromatin.go`: `BuildChromIndex`, `MakeWindow`, `ScoreBedOverWindows`, `AggregateSRXGroup`.
  - `pkg/models/models.go`: `FitRidge`, `logNormCDFAndMills`, `EvalAFTLossGrad`, `FitLeftCensoredAFT` (`P-190`-inspired Tobit MLE).
  - `cmd/v005_probe/main.go`: `evalClusterCV`, `runProbeWithStats` (within-locus & double-centered `R²`, `LOO-organ`, cluster perm), `evalAFTClusterCV`, `OrgDecompTrf`. Note `aacf0af2` pre-run audit fixed `5` bugs before execution.

**Non-Obvious Structural Traps Discovered:**
1. **tRNA Genomic Array Percolation:** Standard `50 kb` genomic chaining merges multiple `tRNA` isoacceptors on dense `chr1`/`chr6` clusters into one giant component; clustering strictly by `AA-Anticodon` is mandatory, though multi-copy paralogs still collapse `320` human `tRFs` into only **`19` clusters (`72.97%` multi-copy)**!
2. **LOD + Simplex Depth Coupling (`r(zero_frac, log10(total_reads)) = -0.662` to `-0.361`):** `RPMM` exhibits heavy LOD zero spikes (`hsa tRF 94.9%`, `hsa miRNA 69.7%`), making `study_mean_clr` + `Illumina`-only sensitivity + `LeftCensoredAFT` mandatory.
3. **Unpaired Peak Ceiling vs `FANTOM5`:** Unpaired `ChIP-Atlas BED05` binary/continuous MACS2 peaks capture only `~7.6%` within-locus `miRNA` variance (`r = 0.276`), consistent with `FANTOM5`'s own paired CAGE `r ≈ 0.25–0.27` ceiling—far too small to interpret $R = Y - \hat{f}(X)$ as clean post-transcriptional processing.

---

## 5. Verified Quantitative Results & Audit Ledger

### Test 1: Out-of-Fold Cluster CV (`v005_summary.md`, `DEV` only)

| Arm / Baseline | Loci | Clusters | Organs | `R²_within` | `r_within` (`95% CI`) | `R²_dc` | `R²_LOO` | `p_perm_within` | Verdict |
|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| **`hsa_miRNA_CLRRidge_HostTSS`** | 724 | 347 | 22 | **0.0763** | **0.2764** (`0.2439–0.3071`) | **0.0633** | 0.0653 | `0.0010` | Real signal (`~7.6%`), too low for residual subtraction |
| `hsa_miRNA_HairpinOnly_Ablation` | 724 | 347 | 22 | 0.0152 | 0.1242 (`0.0958–0.1539`) | 0.0085 | 0.0133 | `0.0010` | `5×–7.4×` below Host TSS |
| `hsa_miRNA_Decoy_50kb` | 724 | 347 | 22 | 0.0011 | 0.0390 (`0.0145–0.0624`) | -0.0007 | 0.0015 | `0.0220` | `~70×` below Host TSS |
| `hsa_miRNA_CellLine` / `StaticPrior` | 724 | 347 | 22 | 0.0000 | `-0.0000` | 0.0000 | 0.0000 | `1.0000` | Zero transfer baseline |
| **`mmu_miRNA_CLRRidge_HostTSS`** | 707 | 289 | 27 | **0.0720** | **0.2685** (`0.2240–0.3171`) | **0.0819** | 0.0587 | `0.0010` | Replicated (`7.2%`, vs `50kb` decoy `0.0035`) |
| **`hsa_tRF_CLRRidge_ParalogSet`** | 320 | 19 | 10 | **-0.0178** | 0.1909 (`0.0941–0.2769`) | **-0.3458** | -0.1982 | **`0.3936`** | **FAIL** (Multi-copy `259` `R²=-0.0020`; single `61` `-0.0897`) |

- **Island B (`LeftCensoredAFT`):** `hsa miRNA` drive `r = 0.2057` (`R² = 0.0423`, `N = 15,928`); `hsa tRF` drive `r = 0.2254` (`R² = 0.0463`, `N = 3,200`).

### Tests 2, 3 & 4 (`L08` Control, Cross-Species, Organoids)
- **Test 2 (`L08`-Proof Matched `5p/3p`, `218` loci × `22` organs = `4,796` obs):**
  - `TotalHairpin 0.5*(5p + 3p)`: **`R²_within = 0.1062` (`r = 0.3261`, `R²_dc = 0.0847`, `p = 0.0020`)**.
  - `ArmSelectionRatio (5p - 3p)`: **`R²_within = -0.0011` (`r = 0.0168`, `R²_dc = -0.0050`, `p = 0.2695`)** -> **`0.0%` chromatin variance!**
- **Test 3 (`hsa ↔ mmu` Orthologs, `204` loci × `15` organs = `3,060` pairs):**
  - `miRNA`: Raw `r = 0.5324` (`Illumina 0.4260`); chromatin-predicted drive `r = 0.2692`; **chromatin-conditioned residual `r = 0.4610`** (`Illumina 0.3444`, organ perm `p = 0.0010`).
  - `tRF`: Only **`2`** shared `DEV` organs (`>= 3` samples in both) -> **`0` pairs** (`raw r = 0.0000`).
- **Test 4 (Human Organoids vs Adult Tissue):**
  - Brain: `Illumina_healthy` (`855` loci, 3 marks) `r(ΔY, ΔŶ_chrom) = -0.0664`, `VarFrac = -0.0596`; `DNBSEQ_hzi` (`877` loci) `r = -0.0388`, `VarFrac = -0.0489`; cross-platform `ΔY r = 0.3895`, `Resid r = 0.4213`.
  - Heart (`ATAC-Seq_only`): `Illumina_healthy` (`613`) `r = -0.0622` (`VarFrac = -0.0370`); `DNBSEQ_hzi` (`677`) `r = 0.0369` (`VarFrac = -0.0095`); cross-platform `ΔY r = 0.6342`, `Resid r = 0.6409`.
  - Organoid `tRF` cross-platform `ΔY`: brain `r = 0.4146` (`N=632`), heart `r = -0.0193` (`N=494`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Why Killed:**
  1. Regressing on unpaired discrete `ChIP-Atlas BED05` leaves `~90–92%` variance in $R = Y - \hat{f}(X)$ (fatal enhancer/cell-type/depth leakage).
  2. `tRF` arm is unusable on public atlas matrices (`94.9%` zero-inflation, `19` paralog clusters, `p_perm = 0.3936`, `mmu` `70` rows / `2` shared organs).
  3. Organoid chromatin `ΔŶ_chrom` explained `<= 0%` of replicated organoid `ΔY`.
- **Top Recommended Spinoff (`mirnatissueatlas_2027` standalone):** **Algebraically Promoter-Cancelled `5p/3p` miRNA Arm-Switching Across Mammalian Organs (`H. sapiens`, `M. musculus`, & untouched `Macaca mulatta`) & Human Organoids.** Because `-5p` and `-3p` share the exact same hairpin precursor and sample library, **Test 2** proved promoter chromatin explains **`0.0%` (`p = 0.27`)** of `5p - 3p` arm ratios—eliminating the `92%` transcriptional ceiling algebraically!
- **Alternative Intronic Upgrade:** Pair intronic `miRNAs` (`76%` of human miRNAs) with **matched sample host-gene mRNA or nascent transcription (`GTEx` / `DBNascent` `PRO-seq`, `syn130`)** instead of unpaired `ChIP-Atlas` peaks.
- **Exhausted Angle (Do Not Retry):** Unpaired `ChIP-Atlas BED05` -> `tRF` cleavage modeling on `miRNATissueAtlas 2027`.

---

## 7. Resurrection Conditions & First Steps

1. **For the Clean `5p/3p` Spinoff (Direct Follow-Up):**
   - Draw a **fresh single-salt split** (mandatory because `syn120` inspected `DEV` `hsa`/`mmu` `5p/3p` totals in Test 2), and hold out `miRNATissueAtlas 2027`'s **`Macaca mulatta` (`49` tissues, `715` samples) — 100% untouched in `syn120`** — as an external cross-primate validation cohort.
   - Run a `15–30 min` unbranded 2024–2026 prior-art check + pure-Go probe verifying cross-species `log(5p/3p)` conservation controlling for library ligation (`Illumina` vs `DNBSEQ_MGI`).
2. **For Resurrecting Transcriptional Residualization:** Wait for **paired single-sample chromatin + nascent PRO-seq + small-RNA-seq** (`>= 20` matched primary organs) rather than unpaired `ChIP-Atlas` MACS2 peaks.
