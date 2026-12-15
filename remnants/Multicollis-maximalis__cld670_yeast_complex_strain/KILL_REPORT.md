# Kill Report (`cld670_yeast_complex_strain`)

- **Track ID:** `cld670_yeast_complex_strain` — Trans-Chromosomal Aitchison & Tobit Complex-Stoichiometry Buffering Across 942 Wild Yeast Proteomes + 5K Knockouts
- **Kill Classification:** **`DROPPED — Phase 0 Scoop & Feasibility Kill`** (`NARROW_GAP`)
- **Date:** `2026-12-14`
- **Vault & Data Exposure:** **Zero raw data downloaded; zero splits, solvers, or `DEV`/`VAL_DEV`/`VAULT_FINAL` analyses executed** (`PHASE0_SCOOP_REPORT.md` + `LITERATURE_INDEX.md` only).

---

## 1. Primary `cld670` Kill Anatomy (`P-23` × `yeast_1011_teyssonniere2024_proteome`)

1. **Direct Literature Scoop on Aneuploidy Dosage Compensation:**
   - **Muenzner et al. (*Nature* 2024, 630:149–157, `10.1038/s41586-024-07442-9`)** already profiled a 2.5× deeper proteome of the same 1,011 yeast collection (`1,576` proteins × `796` natural isolates, `613` integrated, `MSV000090435`) alongside synthetic disomes (`PXD044526`), 55-isolate dynamic SILAC (`PXD048219`), ubiquitinomics, and >100 aneuploid strains from Messner's 5K KO—proving `70.5%` of proteins on aneuploid chromosomes (`44%` complex subunits, `63%` non-complex) undergo ~25% attenuation via proteasome/UPS turnover.
2. **Pre-Filtered Data Starves `P-23` Tobit & Variant-MNAR Premises:**
   - **Teyssonnière et al. (*PNAS* 2024, 121(19):e2319211121)** retained only `630` proteins (`283` quantified from ≤2 peptides), already applied strain-SNP-aware `CommonPeptide_Approach` (filtering to peptides shared in ≥80% of isolates + removing ~1% absent-peptide false positives), and imputed `<4%` missingness with `impute.knn` + quantile normalization. This leaves too little censoring for two-sided Tobit (`P-23`) to exercise (`D4` non-exercise risk) and narrows complex coverage.
3. **Additional 2025–2026 Crowding:**
   - **Jakobson et al. (*Science* 2025, `10.1126/science.adu3198`)** mapped `6,476` pQTLs / `1,650` single-SNP pQTNs across `851` `RM11×YJM975` segregants × `1,225` proteins.
   - **Van Dyke, Feraru & Albert (*bioRxiv* May 2026, `10.64898/2026.05.26.727960`)** showed across 13 yeast cross datasets that mRNA and protein genetic effects are largely concordant once statistical power/noise are controlled (undercutting naive claims from Teyssonnière's 3% raw overlap).
   - **Besse et al. (*Nature Genetics* 2026, `10.1038/s41588-026-02747-z`)** directly mapped *in vivo* `piQTLs` across 61 yeast protein complexes via PCA.

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Split Hygiene Status:** **Zero `DEV` exposure.** No Zenodo `10567083`, Mendeley `w8jtmnszd9`, or Zenodo `14933903` data matrices were ever downloaded or modeled; all future tracks on these datasets start with 100% clean splits.
- **Systematic Audit of Alternative Primitives (`P-01..P-180`) on the Yeast Proteome Triad (`Messner 2023` × `Jakobson 2025` × `Muenzner 2024`):**
  To test whether a non-saturated, mathematically sound spinoff beats `NARROW_GAP`, two isolated Phase 0 scoop and feasibility subagents audited the two sharpest alternative formulations:

### Spinoff Candidate 1 — `P-167` (`UT-IGSP`) + `P-166` (`ICP`) on Messner `5K KO` → Jakobson `2025` `trans-pQTN`s
- **Verdict:** **`NARROW_GAP` — DO NOT PROMOTE.**
- **Literature Check:** **0 papers (2023–2026)** have applied interventional causal discovery (`UT-IGSP`, `IGSP`, `GIES`, `DCDI`, `NOTEARS`, `DAGMA`, `ICP`, `FCI`, `LiNGAM`, or `inspre`) to Messner's 5K KO proteome or cross-validated KO-inferred proteome DAGs against Jakobson's `trans-pQTN`s. Closest method incumbents are **`inspre`** (Brown et al., *Nat Commun* 2025, `10.1038/s41467-025-64353-7`) and **`IBCD`** (Han, Vo & Brown, *TMLR* 2026, `10.48550/arxiv.2510.01562`) on K562 Perturb-seq, plus Meinshausen et al. (*PNAS* 2016) pooled `ICP` on Kemmeren yeast KO transcriptomics.
- **Fatal Feasibility Gaps:**
  1. **Literal `UT-IGSP` (`P-167`) is mathematically undefined at $n_k = 1$:** In Messner 5K KO, `4,554 / 4,699` KO strains have **$n_k = 1$** replicate (`141` have $n_k = 2$, `4` have $n_k = 3$), while the $n_0 = 388$ clonal WT controls carry >50% pure MS technical variance (`CV 8.1%` pooled vs `11.3%` WT) at $n_0 \ll p = 1,850$. Two-sample conditional invariance tests break at $n_k = 1$, and WT observational CI tests fail under errors-in-variables attenuation.
  2. **Sparse KO∩Protein Node Overlap:** Only `960 / 4,699` (~20%) KOs delete a protein measured in Messner's proteome (`~874` verified reduced/absent, `37` WT-like failed KOs, `44` WT-level-KO-protein secondary-mutation strains), excluding most TFs/kinases/essential genes and Jakobson's flagship `trans-pQTN` hubs (`IRA1/2`, `PDE2`, `FRE1`, `PHO2`, `FUR4`, `RIM15`, `PRP2`).
  3. **Mendeley CLI Friction:** `data.mendeley.com/public-files/.../file_downloaded` hits a Cloudflare JS challenge (`yeast5k_impute_wide.csv` is CLI-accessible only inside Jakobson's 7.84 GB Zenodo `14933903` archive).
- **Narrowed Salvage Note (If Ever Revisited):** Only viable via an **$n_k=1$-native Unknown-Intervention & Low-Rank Confounder Total-Effects SEM** ($R = (D_{\text{KO}} + C_{\text{aneu}} + S_{\text{off-target}} + L Z)(I - B)^{-1} + E$) paired with deconfounded `ICP`, OR by shifting to multi-cell replicate KO data such as the 3,500-KO single-cell yeast atlas (*Nat Commun* 2025, `10.1038/s41467-025-57600-4`).

### Spinoff Candidate 2 — `P-99` (`cML-MA`/`CAUSE`) + `P-28` + `P-166` (`ICP`) on Jakobson `2025` → `5K KO` Fitness
- **Verdict:** **`NARROW_GAP` — DO NOT PROMOTE.**
- **Direct 2025 Yeast Incumbent:** **Renganaath & Albert (*Cell Genomics* June 2025, `10.1016/j.xgen.2025.100873`)** already ran multi-eQTL weighted effect-correlation tests (`≥3` eQTLs/gene) and `IRA2` causal mediation across 46 yeast stress growth traits (using BY×RM mRNA, not proteomics or pleiotropy-robust MVMR/KO benchmarks).
- **Fatal Instrument & Design Gaps (Verified Live on `science.adu3198_data_s4.csv`):**
  1. **77.7% Trans-Hotspot Dominance Destroys `cML-MA` Plurality:** Out of `6,476` genetic pQTLs (`923` proteins; only `126` cis `<= 1 kb`), **`77.7%` (`5,030/6,476`)** sit inside just `86` 50-kb trans-hotspots (≥20 targets; `92.0%` in 150 ≥10-target bins). Only **`32 / 657` (`4.9%`)** of ≥3-instrument proteins retain >50% non-hotspot instruments (`0/657` outside ≥10-target bins), and directional Ras/PKA pleiotropy (`Orr's sign test p < 10^-250`) causes univariable `cML-MA` to lock onto the pleiotropic hotspot slope.
  2. **Weak-IV & Structural Mismatch:** Median per-pQTL `varExp = 0.0102` (`F ≈ 8.8` at $N = 851$); ~400–600 F6 LD blocks under-identify `CAUSE`'s genome-wide polygenic mixture; single-medium proteome (`min glc`) violates cross-stress `ICP`.
  3. **KO Fitness Mismatch:** Messner's `yeast5k_growthrates_byORF.csv` matches only 1 of Jakobson's 12 stress conditions (`min glc_2%`), requiring **Yeast Phenome** (`10.5281/zenodo.7714354`, `yp_haphom_20221025.tar.gz` 637 MB) for drug/stress KO truth.
- **Narrowed Salvage Note (If Ever Revisited):** Only viable as a reframed **Two-Sample Hotspot-Factor-Adjusted Multivariable Weak-IV (`P-28`)** benchmark on the disjoint 851-haploid proteome × 15,000-diploid 12-stress F6 cross against Yeast Phenome (`10.5281/zenodo.7714354`), gated on ≥150 proteins retaining cross-fitted conditional $F_{\text{cond}} \ge 10$ after projecting out top proteome hotspot PCs.

### Final Portfolio Decision
Both spinoff audits rated **`NARROW_GAP`**. No new tracks are created, and `cld670_yeast_complex_strain` is closed cleanly without wasting Phase 1 compute.
