# Kill Report — `syn120_mirna_chromatin_processing` (`DROPPED` at `v0.05`)

- **Kill Date:** `2026-12-15`
- **Stage Reached:** `SANDBOX v0.05` (`DEV` only; `VAL_DEV` & `VAULT_FINAL` remained 100% sealed, `0` held-out samples or loci unsealed)
- **Final Verdict:** `DROPPED` (Fast-Kill with O.J.R. sign-off after `v0.05` real-data ceiling & failure audit)

---

## 1. What Passed vs. Why Killed

### What Worked on `DEV` (`40.57s` pure-Go probe, `hg38=478` & `mm10=226` ChIP-Atlas BED05 SRXs)
- **Intronic Host-Gene TSS Chromatin → Mature `miRNA` (`Test 1`):** `hsa_miRNA_CLRRidge_HostTSS` (`724` loci, `347` clusters, `22` 3-mark organs) achieved out-of-fold `r_within = 0.2764` (`95% CI: 0.2439–0.3071`, `R²_within = 0.0763`), `R²_double_centered = 0.0633` (`p_perm = 0.0010`), and `R²_LOO_organ = 0.0653` — beating hairpin-only coordinates (`R²_within = 0.0152`, `R²_dc = 0.0085`) by **`5×–7.4×`**, `+50 kb` decoy BEDs (`R²_within = 0.0011`, `p_perm_dc = 0.0579`) by **`~70×`**, cell-line constant transfer (`0.0000`), and static genomic priors (`0.0000`). Mouse replicated identically (`mmu`, `707` loci, `27` organs: `r_within = 0.2685`, `R²_within = 0.0720`, `R²_double_centered = 0.0819`, `R²_LOO_organ = 0.0587`, `p_perm = 0.0010`).
- **`L08`-Proof Within-Locus `5p/3p` Control (`Test 2`):** Across `218` matched `5p/3p` hairpin pairs (`4,796` obs), promoter chromatin explained **`10.62%`** of `TotalHairpin 0.5*(5p+3p)` (`r = 0.3261`, `p = 0.0020`) vs **`0.0%`** (`R²_within = -0.0011`, `r = 0.0168`, `p = 0.2695`) of `ArmSelectionRatio (5p-3p)`.
- **Cross-Species Residual Correlation (`Test 3`):** Across `204` orthologs × `15` shared organs, raw `r = 0.5324` (`Illumina 0.4260`), chromatin drive `r = 0.2692`, and residual `r = 0.4610` (`Illumina 0.3444`, `p_perm = 0.0010`).

### Why Killed (Low Ceiling + Two Falsified Pillars)
1. **Insufficient Chromatin Variance Explained (`7.6%` `R²`) for Residual Processing Inference:** Subtracting $\hat{f}(X)$ (`7.6%` `R²_within`, realistic unpaired-atlas ceiling `~15–25%` given `FANTOM5`'s paired-CAGE `r = 0.25–0.27`) leaves **`~90%–92%` of mature miRNA variance unsubtracted** in $R = Y - \hat{f}(X)$. Thus `R` cannot be credibly called "post-transcriptional processing" rather than unmodeled enhancers, quantitative read-depth variation, or cell-type composition.
2. **`tRF` Arm Falsified on Permutation & Coverage:** `hsa_tRF_CLRRidge_ParalogSet` (`320` loci, `19` isoacceptor clusters, `10` organs) failed organ-block permutation (`r_within = 0.1909`, `R²_within = -0.0178`, `R²_dc = -0.3458`, `p_perm = 0.3936`), and `mmu tRF` had only `70` `DEV` rows across `7` organs (`2` shared organs with `>= 3` samples -> `0` pairs). (`LeftCensoredAFT` lifted `hsa tRF` drive to `r = 0.2254`, `R² = 0.0463`, still too thin across 10 organs.)
3. **Human Organoid Chromatin Decomposition (`Test 4`) = `0%`:** Although organoid-vs-adult `ΔY` replicated strongly across `Illumina_healthy` and `DNBSEQ_hzi` (`r = 0.3895` brain, `0.6342` heart; `tRF` brain `0.4146`), `ChIP-Atlas` organoid-vs-adult `ΔŶ_chrom` explained **`<= 0%`** (`r = -0.0664` brain, `-0.0622` heart, `VarFrac = -0.0596` to `+0.0062`), failing the organoid maturation diagnostic.

---

## Post-Kill Dataset Salvage & Spinoff Reflection

> *Grounded strictly in `DEV` observations, `DATA_QC.md`, harvested literature, and kill anatomy (`VAL_DEV` & `VAULT_FINAL` remain 100% sealed).*

1. **Recommended Spinoff Candidate (`mirnatissueatlas_2027` standalone): Algebraically Promoter-Cancelled `5p/3p` miRNA Arm-Switching Across Mammalian Organs (`H. sapiens`, `M. musculus`, `M. mulatta`) & Human Organoids**
   - **Target:** Tissue-specific shifts in `log(5p/3p)` mature arm selection ratios (`~218+` well-expressed `DEV` hairpins; more across full atlas) and organoid-vs-adult arm-switching anomalies.
   - **Why `syn120`'s kill does NOT defeat it:** `syn120` failed because unpaired `ChIP-Atlas` `BED05` only subtracted `7.6%` of transcriptional variance (`92%` leakage). By contrast, `-5p` and `-3p` mature arms come from the **exact same hairpin molecule inside the exact same sRNA-seq library** — `Test 2` empirically confirmed promoter chromatin explains **`0.0%` (`R² = -0.0011`, `p = 0.27`)** of `5p - 3p` arm ratios. Transcriptional drive and donor/cell-composition shifts cancel *algebraically* (`0%` unpaired-atlas ceiling penalty), leaving pure post-transcriptional strand selection / Drosha-Dicer-AGO loading + arm turnover.
   - **Cheapest decisive `v0.05` probe (`15–30 min`):** (i) Unbranded 2024–2026 prior-art check on pan-organ `5p/3p` arm-switching and organoid arm-switching; (ii) pure-Go probe testing whether cross-organ `log(5p/3p)` variance is conserved between human and mouse (`r_ortholog`, controlling for sequencing-platform ligation bias via `Illumina` vs `DNBSEQ_MGI` concordance) and whether human organoids exhibit conserved arm-switching shifts relative to adult brain/heart.
   - **Split hygiene:** Because `syn120` inspected `DEV` `hsa`/`mmu` `5p/3p` totals (`Test 2`), any spinoff MUST draw a **fresh single-salt split** AND use `miRNATissueAtlas 2027`'s **`Macaca mulatta` (`49` tissues, `715` samples) — 100% untouched in `syn120`** — as an independent external confirmation cohort.
2. **Alternative Higher-Ceiling Pairing for Intronic `miRNA` Processing:** Instead of unpaired `ChIP-Atlas` `BED05` peaks, regress intronic `miRNA` expression (`76%` of human `miRNAs`) against **matched host-gene mRNA or nascent transcription (`GTEx` / `DBNascent` `PRO-seq`, `syn130`)** so pri-miRNA transcription is measured quantitatively on matched RNA/nascent reads rather than discrete MACS2 peaks.
3. **Explicitly Exhausted Angle:** Unpaired `ChIP-Atlas` `BED05` (`ATAC/H3K27ac/H3K4me3`) → `tRF` cleavage modeling on `miRNATissueAtlas 2027` (`94.9%` zero-inflation, `10` human / `2` shared mouse `DEV` organs, `72.97%` multi-copy paralog collapse) is exhausted and should not be retried without deep nascent/modified-tRNA sequencing.
