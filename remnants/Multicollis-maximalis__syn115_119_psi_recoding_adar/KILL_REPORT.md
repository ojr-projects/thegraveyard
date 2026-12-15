# Kill Report — `syn115_119_psi_recoding_adar` (`DROPPED at v0.05`)

- **Track ID:** `syn115_119_psi_recoding_adar` (`AvsB v2.2 B+B`, `sw21`, Tier 1 Score `83`)
- **Date:** `2026-12-15`
- **Verdict:** **CLEAN TWO-ARM FAST KILL (`DROPPED at v0.05`)**
- **Vault Hygiene:** `VAL_DEV` (`1,433` gene/locus clusters, `15,750` genes) and `VAULT_FINAL` (`1,469` clusters, `15,314` genes) remain **100% sealed and untouched** (`splits/.vault_locked` `0444`, `splits/cluster_splits.tsv` SHA256 `c875f72027ec875c534d765c44d7d4553e82e8b7f4f42dc11a63a43d9b809bf8`, `0` cross-split genes).
- **Verified Code & Run:** Pure-Go engine (`GOMAXPROCS=3 /usr/local/go/bin/go test -v -count=1 ./...` -> `6/6 PASS` in `0.062s`; `eval_harness.go` SHA256 `83f98852742273df989481e41314759e1e26def2694ed0657e0dab7051a0b0ce`; `go run . -boot 2000` -> `21.88s` exit `0`, [`results/v005_summary.json`](results/v005_summary.json)).

---

## 1. Chemistry Anchor & `DEV` `DATA_QC` Summary

Per [`docs/datasets/cards/psi_atlas_bidseq_praise_2025.md`](../../docs/datasets/cards/psi_atlas_bidseq_praise_2025.md) Gotcha (4), `DRS_DIRECTRMDB` (`134,834` calls) was demoted and excluded as **`POISONED_TRAP`**: on `DEV`, `DRS_DIRECTRMDB` recovered only `4.85%` (`BIDSEQ`), `5.24%` (`PRAISE`), and `9.75%` (`BACS`) of quantitative anchor sites at `0 nt` (`7.34%`, `9.28%`, `10.48%` at `±1 nt`). Legacy `CMC` (`5,705` rows) was also excluded. Note also that `GSE201841` listed in the brief is *Arabidopsis* Hi-C/methylation; human `HEK293T` `PRAISE` (`Zhang et al., Nat Chem Biol 2023`) was sourced from `GSE212210` / Springer ESM `41589_2023_1304_MOESM3_ESM.xlsx` (`2,071/2,072` `hg38` `'T'` match), paired with `BIDSEQ` (`GSE179798`, `1,580/1,580`) and `BACS` (`GSE241849` Table 8, `1,335/1,335`).

Cross-chemistry `DEV` stoichiometry concordance across the three valid chemistries (`BIDSEQ`: `845` `DEV` sites; `PRAISE`: `1,088`; `BACS`: `687`):
- `BIDSEQ ∩ PRAISE`: `206` (`0 nt`, `r_s=0.699`) -> `217` (`±1 nt`, `r_s=0.692`)
- `BIDSEQ ∩ BACS`: `109` (`0 nt`, `r_s=0.556`) -> `151` (`±1 nt`, `r_s=0.653`)
- `PRAISE ∩ BACS`: `239` (`0 nt`, `r_s=0.642, r_p=0.868`) -> `358` (`±1 nt`, `r_s=0.699, r_p=0.905`), cleanly capturing bisulfite poly-U deletion-position jitter (`±1 nt`) against chemical `BACS`.

---

## 2. Why Both Arms Failed at `v0.05`

### Arm A (`syn115`: `TransCODE` ncORF / Stop-Codon `Ψ` Recoding) — **KILLED (`0/30` Conditioned Enrichment Hits)**
1. **Strawman stop-codon signals collapse completely under motif + `dist_3p` conditioning and empirical sparsity:**
   - Unconditioned `canon_stop_vs_3utr` (`BIDSEQ`: `OR=5.251`, `cmh_p=2.45e-4`, `boot_p=0.035`; `BACS`: `OR=3.970`, `cmh_p=0.0369`, `boot_p=0.250`) and `ncorf_stop_comp` (`PRAISE`: `OR=4.019`, `cmh_p=0.0027`, `boot_p=0.069`; `BACS`: `OR=4.816`, `cmh_p=0.0027`, `boot_p=0.104`) look nominally positive only before conditioning.
   - Across the entire `DEV` universe (`2,934` clusters), there are only **`1–4` canonical stop `Ψ` sites**, **`2–3` comprehensive `TransCODE` ncORF stop `Ψ` sites**, **`0` primary `TransCODE` ncORF stops**, and **`0` informative ncORF start codons** per chemistry.
   - Conditioning on exact `5`-mer, transcript compartment, and `dist_to_3prime` bin yields **`0 / 30` endpoints passing `FDR <= 0.10` (every single conditioned MH endpoint across `BIDSEQ`, `PRAISE`, and `BACS` has `FDR = 1.000`)**.
2. **Mechanical single stoichiometry pass (`BIDSEQ is_uorf`) fails domain/compartment checks and shadow-vault power:**
   - Although `EvaluateArmA` mechanically returned `quant_fdr_pass_count = 1` from a single OLS term (`BIDSEQ is_uorf`: `n=836`, `n_feat=10`, `beta_logit_frac=-0.632`, `CI=[-1.004, -0.264]`, `boot_p=0.0030`, `FDR=0.045`), `PRAISE` (`FDR=0.165`, `n_feat=10`) and `BACS` (`FDR=0.790`, `n_feat=10`) miss `FDR <= 0.10`, leaving `cross_assay_agree = false` and **zero** relation to stop-codon recoding.
   - Direct `DEV` compartment-stratified Mann-Whitney U tests confirm `is_uorf` collapses inside both `5UTR` alone (`BIDSEQ` `7` vs `37`, `p=0.152`; `PRAISE` `6` vs `18`, `p=0.119`; `BACS` `9` vs `19`, `p=0.461`) and `CDS` `uoORF` alone (`BIDSEQ` `3` vs `502`, `p=0.160`; `PRAISE` `4` vs `701`, `p=0.704`; `BACS` `1` vs `426`, `p=0.553`). With only `n=10` `DEV` sites (`~5` expected in `VAULT_FINAL`), it also fails the Matched-$N$ Shadow-Vault Power Gate (`K >= 5` folds).

### Arm B (`syn119`: `REDIportal v3` + Local `RNAfold` `ADAR` `A:Ψ` vs `A:U`) — **KILLED (`Survives=false` + Short-Read Alu-Edge Artifact)**
1. **Null across all direct duplex `(i:j)` `A:Ψ` vs `A:U`, binary `±1–15 nt`, and dose-response endpoints:**
   - Pre-registered `EvaluateArmB` failed (`Survives=false`, `conf_fwer_pass_count=1`, `cross_assay_agree=false`).
   - Direct folded `(i:j)` `A:Ψ` vs same-hairpin `A:U` (`cond_within_hairpin_triplet`) is null across all three chemistries (`BIDSEQ`: `n_cl=11, totA=7, OR=2.224, boot_p=0.230, FWER=1`; `PRAISE`: `n_cl=8, totA=6, OR=2.032, boot_p=0.407, FWER=1`; `BACS`: `n_cl=6, totA=3, OR=2.000, boot_p=0.571, FWER=1`).
   - Continuous `B1_gtex_ed_within_hairpin_triplet` is null (`boot_p=0.352, 0.846, 0.498`, `FWER=1`), binary `B2_pm15_vs_pm30_150` MH is null (`OR=0.877, 0.954, 0.689`, `boot_p=0.696, 0.866, 0.333`, `FWER=1`), `B2_pm15_same_vs_opp_gtex_ed` is null (`boot_p=1, 0.616, 1`, `FWER=1`), stoichiometry dose-response `B3_stoich_dose_gtex_ed` has inconsistent signs and null CIs (`BIDSEQ +0.0236, PRAISE -0.0290, BACS -0.0028`; `boot_p=0.178, 0.155, 0.915`), and same-library `BACS` `HeLa` Table 10 `A-to-I` calls (`611` `DEV` sites) have **`0` sites within `±250 nt`** of any `DEV` `BACS` `Ψ` window.
2. **Deconstruction of the sole `FWER <= 0.05` continuous hit (`B2_pm15_gtex_ed_within_hairpin_triplet`):**
   - `BACS` (`beta=-0.000262`, `boot_p=0.0010`, `FWER=0.0210`) achieved `FWER <= 0.05`, with sub-threshold nominal negative shifts in `PRAISE` (`beta=-0.000525`, `boot_p=0.0160`, `FWER=0.320`) and `BIDSEQ` (`beta=-0.000483`, `boot_p=0.0320`, `FWER=0.608`).
   - **`DEV` spatial stratification exposes a short-read Alu-mappability edge artifact rather than local `Ψ` suppression:**
     - Among **`NON_ALU`** `REDInet >= 0.5` edited sites, per-nt density across `[1,15], [16,30], [31,60], [61,100], [101,150]` is **completely flat** (`BIDSEQ`: `2.47, 2.33, 2.00, 2.65, 1.86` sites/nt; `PRAISE`: `2.67, 2.27, 2.00, 2.50, 2.40`; `BACS`: `1.87, 2.13, 1.43, 2.00, 1.64`).
     - In contrast, **`ALU`** edited-site density rises monotonically away from the short-read `Ψ` anchor out to `101–150 nt` (`BACS`: `0.20 -> 0.60 -> 0.67 -> 1.30 -> 2.08` sites/nt, `median |d|=141.5 nt`; `BIDSEQ`: `2.27 -> 3.38`, `median |d|=115.0 nt`; `PRAISE`: `3.87 -> 4.58`, `median |d|=114.0 nt`). Because short-read bisulfite/chemical `Ψ` callers (`BID-seq`/`PRAISE`/`BACS`) require unique k-mer alignment, they map at unique Alu margins rather than deep inverted-Alu cores where `REDIportal` `ADAR` hyper-editing concentrates—and unedited vs edited positions inside Alu windows exhibit the same distance gradient even after excluding `polyu_ambig`.

---

## 3. Post-Kill Dataset Salvage & Spinoff Reflection

Strictly grounded in `DEV` observations, [`results/DATA_QC.md`](results/DATA_QC.md), literature, and the kill anatomy above (zero peeking at sealed `VAL_DEV`/`VAULT_FINAL`):

1. **Salvage Lead 1 (`TransCODE` + `BIDSEQ`/`PRAISE`/`BACS`): High-Density CDS `Ψ` (`433–705` `DEV` sites/chemistry) × Enzyme-KO / Codon-Resolved Ribo-seq Elongation Pauses *(Conditional Park — Not Recommended for Immediate Launch on Static Catalogs Alone)*:**
   - While stop-codon and ncORF `Ψ` recoding is fatally sparse (`1–4` sites/assay in `DEV`), **coding-sequence (`CDS`) `Ψ` is abundant (`BIDSEQ 507`, `PRAISE 705`, `BACS 433` `DEV` sites)** and cross-chemistry quantitative stoichiometry is strong (`PRAISE ∩ BACS` `±1 nt r_s=0.699, r_p=0.905`).
   - Testing whether `CDS` `Ψ` causes codon-specific ribosome dwelling/frameshifting requires **paired WT vs `TRUB1`/`PUS7`/`DKC1` KO ribosome profiling** matched to quantitative `Ψ` stoichiometry, rather than static `TransCODE` ncORF boundary annotations. Any future track reusing `BIDSEQ`/`PRAISE`/`BACS` must note **`DEV` cluster exposure (`2,934` clusters)** and either draw a fresh single-salt vault split on the external Ribo-seq KO cohort or treat existing `DEV` strictly as discovery priors without claiming unexposed splits.
2. **Salvage Lead 2 (`REDIportal v3` × `Ψ`): Native Long-Read (`ONT RNA004` / `Dorado pseU`) Intra-Alu Co-Occurrence *(Technology-Gated Park)*:**
   - The `syn119` kill proves that **short-read `Ψ` (`BID-seq`/`PRAISE`/`BACS`) cannot probe inverted-Alu dsRNA cores** due to repeat multi-mapping, while **legacy `RNA002` `DRS_DIRECTRMDB` is a `POISONED_TRAP` (`4.85–10.48%` `DEV` concordance)**. Only native long-read **`ONT RNA004` (`Dorado` basecalling `Ψ` + `A-to-I` on the same single RNA molecule)** can directly test cis `Ψ`–inosine anti-/co-occurrence inside full-length Alu dsRNAs.
3. **Final Recommendation:** **Do NOT launch an immediate spinoff track** on the current short-read `Ψ` tables for either stop recoding or Alu editing; leave `transcode_riboseq_ncorfs_nar2026` and `rediportal_v3_nar2025_editing` marked `RICH_RESIDUAL` for high-density non-`Ψ` tracks (e.g., `Disome-seq`/CDS translation or non-Alu/tumor `ADAR` dsRNA tracks).
