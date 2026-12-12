# Kill Report & Retrospective (`KILL_REPORT.md`) — `eccdna_investigation` (`juncmech`)

> **STATUS: PARKED / KILLED AS MANUSCRIPT — 2026-12-11**
> **Decision:** Following confirmatory evaluations across `Gate 1`–`Gate 2B` and `Option B`, an independent specialist review, and a decisive `DEV`-only four-part shard & copy-number control experiment ([`scripts/optionb_shard_test_dev.py`](scripts/optionb_shard_test_dev.py); [`results/optionb_mmbir/OPTIONB_SHARD_TEST_DEV.md`](results/optionb_mmbir/OPTIONB_SHARD_TEST_DEV.md)), **`eccdna_investigation` (`juncmech`) is cleanly parked and will not be submitted or polished as a flagship biological paper.**

---

## 1. Executive Verdict: Sound Process, Insufficient Discovery

This repository did **not** fail because of loose statistics, data leakage, or sloppy engineering. Its two-speed governance (`SANDBOX` on isolated `DEV` splits → read-only adversarial audits `AUDIT 1–4` → single-shot `VAL_DEV` and `VAULT_FINAL` evaluations) worked as intended: it falsified weak sub-hypotheses in real time, prevented overclaiming, and made it straightforward to recognize when the remaining positive result still had an unaddressed domain explanation.

When every pre-registered gate, prior-art critique, and follow-up diagnostic was assembled side-by-side, the project reduced to:
1. **Real-genome sequence calibration & masking hygiene** that works reliably, but is an engineering baseline rather than a biological discovery;
2. **A cell-line `POLQ` sanity check (`Gate 1`)** that separates Polθ-active from Polθ-blocked samples mostly via local templated insertions (`TINS` — confirming Schimmel et al., 2019), over a weak `≥2 bp exact MH` baseline (`0.47–0.59` AUROC) with untested marginal gain over a two-feature baseline;
3. **A null / tied short-read PCAWG clinical check (`Gate 0`, `Gate 2A`)** that added zero calibrated discrimination on top of `ID6` + burden and failed histology-adjusted `POLQ` RNA validation, while short-read MAF subclonal timing (`Δ_TMEJ`) proved negatively biased across `70.4%` (`DEV`) / `72.5%` (`VAULT_FINAL`) of donors;
4. **A failed `ecDNA`-vs-`BFB` topology replication (`Gate 2B`)** on Hartwig `AmpliconRepository` (`VAL_DEV` `MMBIR-like` contrast `q = 0.607`); and
5. **An apparent 5× intra-amplicon distant-insertion signal (`Option B`)** that looked positive against non-amplified shifted decoys on both `DEV` (`103/1,096 = 9.40%` vs `1.73%`) and `VAULT_FINAL` (`20/310 = 6.45%` vs `1.29%`), **but fractured under the follow-up `DEV` shard test**: **`68.0%` (`70/103`)** of hits sit `≤1 kb` from graph edges or discordant SV breakpoints (**`43.7%`** on tiny `≤1 kb` segments or `≤50 bp` from breaks, median `285 bp` vs `62,557 bp` uniform null, `p = 2.20e-37`), matching known short-read **"genomic shards" / templated-insertion chains** (`SvABA`, `LINX`, Setton et al. 2023), while only **`12/103` (`1.09%` of tested insertions)** survive as genome-unique hits inside unbroken `>5 kb` interior segments.

Parking here preserves intellectual honesty and avoids trying to polish a negative/methods note into a flagship paper.

---

## 2. Method-by-Method Retrospective: What Was Used, What It Saw, and Why It Failed

### 2.1 Per-Junction 5-Component Mixture & Real-Genome Null Calibration (`src/juncmech/`)
- **Methods Used:** Shift-invariant exact MH + dinucleotide-calibrated 1-bp-interrupted MH (`gapped_mh.py`), dinucleotide-calibrated `±100 bp` local `TINS` + snap-back (`tins.py`), Umap `k50 == 1.0` + RepeatMasker + flanking 3-mer diversity nuisance routing (`tracks.py`, `coords.py`), combined in a 5-component per-junction mixture (`c-NHEJ`, `alt-EJ/TMEJ-compatible`, `SSA`, `MMBIR-like`, `Artifact`; `mixture.py`) whose emissions were hand-specified on `DEV`.
- **What It Saw:**
  - Real-genome shifted decoys eliminated substantial naive decoy inflation: on Hartwig `VAULT_FINAL` (`Option B`), unmasked matching inflated decoy false positives **`12.8×`** (`1.29% → 16.45%`); in `svCapture` and PCAWG, dinucleotide + mappability/RepeatMasker filtering prevented simple-repeat and low-complexity flanks from mimicking `TINS` or microhomology.
- **Why It Didn't Work Out:**
  - *Not fitted from data:* Mixture emission parameters were hand-specified rather than learned via EM or held-out calibration.
  - *Component misnaming (`POLQ_KO` floor):* In `svCapture`, the "TMEJ" component stayed at **`0.593–0.658` in `POLQ_KO`** (vs `0.05–0.09` random chance null) because `≥2 bp` exact MH deletions still occur without Polθ; only `TINS` collapsed cleanly toward zero (`0.000` `DEV`, `0.0016` `VAULT_FINAL`). Continuing to call that component "alt-EJ/TMEJ share" obscures what Polθ actually drives.
  - *Blind spot on TA repeats:* Routing all RepeatMasker/low-complexity loci into `Artifact` is clean calibration hygiene against false MH, **but** Sfeir lab (*Nature* 2026) directly showed ecDNA breaks cluster at TA repeats and depend on Polθ for maintenance — meaning global repeat suppression throws away a real locus class instead of stratifying it.

### 2.2 Mechanistic Benchmark on `svCapture` Cell Lines (`Gate 1`)
- **Methods Used:** Patient/sample-level separation of Polθ-active (`WT`, `NHEJ_blocked`) vs Polθ-blocked (`POLQ_KO`, `ART558`, `novobiocin`) cell lines (`scripts/gate1_svcapture_benchmark.py`), pre-registered for within-batch technical replication on `VAL_DEV` and single-shot confirmation on `VAULT_FINAL`.
- **What It Saw:**
  - Sample-level active-vs-blocked AUROC passed every split: **`0.9325`** on `DEV` (`36` vs `14`), **`0.9429`** on `VAL_DEV` (`10` vs `7`), and **`0.9167`** on `VAULT_FINAL` (`15` vs `4`, Holm `p = 0.028`).
  - `TINS` (`neg_log10_p_tins_dinuc >= 1.5`) alone reached **`0.8472`** (`DEV`), **`0.8000`** (`VAL_DEV`), and **`0.8500`** (`VAULT_FINAL`); a simple 2-feature logistic model reached **`0.8591`** on `DEV` (but **`0.5167`** on `VAULT_FINAL`, `n = 4` blocked).
- **Why It Didn't Work Out:**
  - `baseline_exact_mh2` (`≥2 bp` exact MH) sat near random (`0.5665` `DEV`, `0.5857` `VAL_DEV`, `0.4667` `VAULT_FINAL`), making it a soft comparator. The incremental improvement of the full 5-component mixture over `TINS` alone (~`+0.07` to `+0.14` AUROC across `4–14` same-batch blocked samples, pooling genetic KO with two drugs) was never isolated in a formal superiority test. Scientifically, confirming that `TINS` vanishes in `POLQ_KO` reproduces an established finding (Schimmel et al., 2019).

### 2.3 Pan-Cancer PCAWG Short-Read Clinical Biomarker & `Δ_TMEJ` Timing (`Gate 0`, `Gate 2A`)
- **Methods Used:** Filtering the consensus PCAWG ICGC short-read MAF (`scripts/gate0_pcawg_power.py`, `scripts/gate2a_pcawg_deconvolution.py`) for biallelic `BRCA1/2` discrimination, histology-adjusted RNA-seq correlation (`POLQ`, `MAD2L2`, `SHLD1/2`, `TP53BP1`), and clonal-vs-subclonal timing `Δ_TMEJ = π_subclonal - π_clonal`.
- **What It Saw:**
  - *Attrition (`Gate 0`):* From `350,379` `DEV` deletions across `1,070` ICGC MAF donors, `≥5 bp` filtering gave `70,701` deletions, dropping to `31,240` after strict `M50 == 1.0`, non-RepeatMasker, non-repeat-unit filters.
  - *BRCA tie (`Gate 2A` `VAULT_FINAL`):* `tmej_activity_score` achieved **`0.9843`** pan-cancer AUROC (`8` biallelic BRCA vs `343` non-HRR-driver donors), statistically tied with **`id6_count` (`0.9825`, `Δ = +0.0018`, 95% CI `[-0.0036, 0.0073]`)** and even raw **`n_jxn_all` (`0.9789`)**. Adding `pi_bio_TMEJ` to `log1p(n_jxn) + log1p(id6)` yielded `χ² = 0.015 (p = 0.901)` (`histology + id6`: `p = 0.478`).
  - *RNA failure:* Initial apparent correlations with `MAD2L2`/`SHLD1` vanished upon histology adjustment (confounded by ovarian cancers). On `VAULT_FINAL`, histology-adjusted `POLQ` (`p = 0.626`) and `POLQ_prolif_resid` (`p = 0.439`) were null.
  - *`Δ_TMEJ` failure:* Subclonal deletions in short-read MAF indels were longer (`18.0 bp` median vs `11.0 bp` clonal on `VAULT_FINAL`), shifting `Δ_TMEJ` systematically negative in **`70.4%` (`DEV`) / `72.5%` (`VAULT_FINAL`)** of all donors (`93.8%` of length-20-powered donors `< 0`). It was withdrawn from confirmatory endpoints before `VAL_DEV`.
- **Why It Didn't Work Out:**
  - Consensus short-read MAF indels discard or under-call local `±100 bp` templated insertions compared with assembly-exact SV/complex-indel callers (unlike Carvajal-Garcia et al., 2020 and Hwang et al., 2022) and carry length/VAF calling bias at low CCF. Without real-time `Δ_TMEJ` or histology-independent `POLQ` validation, the clinical selection thesis had no edge over `ID6`.

### 2.4 Cancer `ecDNA` vs. `BFB` / Linear Amplicons (`Gate 2B`, Hartwig `AmpliconRepository`)
- **Methods Used:** Deconvolving all assembly-exact `*_SV_summary.tsv` junctions across AmpliconClassifier classes (`ecDNA`, `BFB`, `Complex-non-cyclic`, `Linear`, `FAN`) using fixed-uniform priors, `n`-matched bands, paired Wilcoxon tests, and patient-clustered bootstraps (`scripts/gate2b_hmf_ecdna_deconvolution.py`).
- **What It Saw (`VAL_DEV`, `1,624` amplicons, `6,999` exact junctions):**
  - Pooled `ecDNA` `alt-EJ/TMEJ` was **lower** than `BFB` (`0.632` vs `0.768`), driven compositionally by `~63%` foldback inversions in `BFB`.
  - The pre-registered topology-controlled `MMBIR-like` contrast (`ecDNA` vs `BFB`) failed on `VAL_DEV` (`diff = +0.012`, `q = 0.607`, paired `p = 0.695`, `n`-matched `11–25` `p = 0.127`) and was retired without touching `VAULT_FINAL`.
- **Why It Didn't Work Out:**
  - Amplicon architecture catalogs pool *all* SVs reconstructed across an amplicon rather than isolating circularization-closure events, and `AmpliconRepository` calls remain short-read discordant/split reconstruction products where subtle junction-spectrum shifts across amplicon classes are smaller than foldback compositional differences.

### 2.5 Direct Intra-Amplicon Distant Templating (`Option B`) & The Decisive `DEV` Shard Test
- **Methods Used:**
  - First pass (`scripts/optionb_amplicon_mmbir_dev.py`): searched non-local (`tins_local < 1.5`), non-tandem insertions `≥12 bp` against the host `*_graph.txt` sequences (`>100 bp` from breakends, `>10 kb` or inter-chrom for `OB-P2`) vs equal-length non-overlapping shifted real-genome decoys (`5–40 Mb` away).
  - Second pass (`scripts/optionb_shard_test_dev.py`, `DEV` only): tested whether the `103` `DEV` hits were broken amplicon fragments ("genomic shards") or intact copy-and-paste insertions via **(1)** source distance to `SequenceEdge` boundaries and `discordant` SV breakpoints against uniform and `CN × length`-weighted within-amplicon nulls + flanking MH + 2nd-shard search, **(2)** within-tumour companion amplicons matched/exceeding host copy number (`Other CN ≥ 1.0× Host`), **(3)** within-amplicon CN gradient, and **(4)** an exact 28-bit `k = 14` C-bitset scan of all `24` `hg19` chromosomes (`~38s`) checking both `103` hits and all `835` `DEV` inserts `≥18 bp`.
- **What `Option B` Saw Initially:**
  - Confirmed against shifted non-amplified decoys in both `DEV` (`9.40%` [`103/1,096`] vs `1.73%` [`19/1,096`], `5.42×`) and single-shot `VAULT_FINAL` (`6.45%` [`20/310`] vs `1.29%` [`4/310`], `5.00×`, `OB-P1 Holm p = 0.0010`; `OB-P2` `4.52%` [`14/310`] vs `1.29%`, `3.50×`, `Holm p = 0.0025`).
- **What the `DEV` Shard Test Revealed (Why Section 2.5 Was Killed):**
  1. **Most hits (`68.0%`, `70/103`) are breakpoint-proximal genomic shards:**
     - `45/103` (`43.7%`) lie on tiny `≤1 kb` graph segments or within `≤50 bp` of a `SequenceEdge` boundary / `discordant` SV breakpoint (`0.3%` in the uniform within-amplicon null; `0.5%` in the `CN`-weighted null).
     - Another `25/103` (`24.3%`) sit `50–1,000 bp` from a breakpoint (`2.5%` uniform, `4.0%` `CN`-weighted).
     - Median distance to a discordant SV breakend was **`285 bp`** vs **`62,557 bp`** (uniform null, `p = 2.20e-37`) and **`56,796 bp`** (`CN` null, `p = 5.93e-36`); median `SequenceEdge` size was **`6,901 bp`** vs **`230,794 bp`**.
     - Direct inspection of `*_graph.txt` showed literal excised shards such as `HMF001301 amplicon1` (`25 bp` `SequenceEdge` flanked at both ends by `discordant` SVs) and `HMF003795 amplicon1` (`40 bp` segment with `dist_disc = 1 bp`); `11/103` also had a second `≥12 bp` amplicon hit inside the unmatched remainder of the same insertion (classic templated-insertion chain / shard stringing).
  2. **The enrichment is *cis* shattering, not bulk tumour DNA copy number:**
     - Against equally or higher amplified companion amplicons in the *same* patients (`Other CN ≥ 1.0× Host`, `341` junctions across `189` patients, median host CN `5.72` vs other CN `7.17`), host matching stayed ~`4–12×` higher (`9.09%` vs `2.35%` equal-length paired, `p = 0.00050`; `Other vs Decoy` `2.35%` vs `1.17%`, `p = 0.153` NS; `0.0094` vs `0.0008` hits per `CN × strict Mb`).
     - Unbiased 24-chromosome `hg19` scanning across all `835` `DEV` inserts `≥18 bp` found `167` genome-unique `≥20 bp` strict hits: **`67` (`40.1%`, `327.2×` genome share)** landed inside the host amplicon and **`69` (`41.3%`, `7.21×`)** landed elsewhere on the **same chromosome outside the amplicon** (`31` within `≤1 Mb`, `38` `>1 Mb`), vs only **`1` (`0.6%`)** in a separate companion amplicon. Short fragments are captured from the *locally shattering chromosome/amplicon*, not uniformly from high-CN DNA across the nucleus.
  3. **`M50 == 1.0` leaked short-kmer paralogs:**
     - `29/103` `matched_subseq` patterns occurred multiple times genome-wide (`19/103` actually had a *longer* exact match elsewhere in `hg19` outside the host amplicon), including `4` unrelated patients sharing the same `16 bp` sequence (`16` genome copies, `1,747,832 bp` from breakend) that passed 50-mer `M50 == 1.0` uniqueness.
  4. **The true unbroken-interior copy-and-paste residue is too small (`12/103`):**
     - Requiring **both** genome-uniqueness (`n_occ == 1` & host-best) **and** unbroken `>5 kb` interior (`seg_size > 5 kb`, `dist_edge > 5 kb`, `dist_disc > 5 kb`) left **`12 / 103` (`1.09%` of `1,096` tested `DEV` insertions)** (or `17/103` at `dist_disc > 1 kb`), implying only **~2–4** expected events in a ~310-junction holdout cohort — underpowered for a standalone discovery claim.

---

## 3. What Else Could Have Been Done Differently

1. **Prior-art & field-confounder scan before Gate 1 (not at M6):** Earlier literature mapping would have flagged **genomic shards / templated-insertion chains** (`SvABA` Wala et al. 2018, `LINX` Shale et al. 2022, Setton et al. 2023), **`MMBSearch`** (`±100 bp` window, Osia et al. 2021), **templated-insertion HRD signatures** (Carvajal-Garcia et al. 2020; Hwang et al. 2022), **ecDNA repair** (Rose et al. 2025), and **TA-repeat Polθ dependency** (Sfeir lab, *Nature* 2026) before months of pipeline iteration.
2. **Match sequencing modality to biological question upfront:**
   - Active-right-now `Δ_TMEJ` requires assembly-exact deep longitudinal WGS (e.g., pre- vs post-PARPi `GRIDSS2`/`PURPLE`, drafted in [`docs/HARTWIG_DAR_PROPOSAL.md`](docs/HARTWIG_DAR_PROPOSAL.md)), never legacy consensus MAF indels.
   - True copy-and-paste templating vs excised shards requires phased long reads (`ONT`/`PacBio`) capable of reading across both donor-allele haplotype and recipient insertion simultaneously (`>500 bp`–`kb` phased spanning reads) to prove the source allele remains unbroken on the same molecule/haplotype.
3. **Hardest baselines & learned (not hand-set) parameters:** Pre-register `TINS fraction`, `ID6`, and breakpoint-proximal/CN-matched amplicon controls directly in Gate 1 / Option B instead of soft comparators (`≥2 bp exact MH`, non-amplified shifted decoys), and inspect exact match-length genome uniqueness (`k = best_len`), not just `M50 == 1.0`.
4. **Repeat stratification instead of repeat deletion:** Keep RepeatMasker / low-complexity annotations as a separate stratum so real biology anchored in repeats (like TA-repeat ecDNA breaks) isn't conflated with mapping artifacts.

---

## 4. Transferable Engineering & Scientific Lessons + Residual Leads

### Key Takeaways for Future Repos
- **Decoys must match the physical null of the failure mode.** A shifted diploid segment tests base composition, not cis shattering or local fragment excision; always ask *"what known artifact or known phenomenon sits between the decoy and the biological hypothesis?"*
- **50-mer mappability (`M50 == 1.0`) does not guarantee 14–20 bp uniqueness.** Verify genome-wide copy count directly at the matched substring length (`scripts/optionb_shard_test_dev.py` shows a 32 MB exact 28-bit `k = 14` C-bitset scans all `3.1 Gb` of `hg19` across all candidate junctions in ~38 seconds on an 8-core box).
- **Kill fast when core mechanistic premises rely on the wrong data layer.** Keeping `HMF VAULT_FINAL` sealed or running shard/length/prior-art stress tests on `DEV` *before* manuscript drafting saves orders of magnitude more effort than post-hoc manuscript triage.

### Modest Residual Leads (Unclaimed Observations for Future Work Only)
1. **`ART558` vs `POLQ_KO` `TINS` divergence in `svCapture`:** In `Gate 1`, `POLQ_KO` collapsed `TINS` (`0.000` `DEV` `n=7`; `0.0016` `VAULT_FINAL` `n=2`), whereas `ART558`-treated cells (polymerase-domain inhibitor) retained substantial `TINS` (`0.0604` `DEV` `n=4`; `0.0553` `VAULT_FINAL` `n=2`). Small sample size + Wilson et al. 2024 context (unverified here) make this strictly a minor lead, not a claim.
2. **The `12/103` unbroken-interior genome-unique insertions:** Crisp individual events like `HMF000014 amplicon2` (`50/50 bp`, `73.1 kb` from nearest discordant SV, `13.05 Mb` from parent junction) and `HMF003607 amplicon1` `ecDNA` (`47/55 bp`, `22.1 kb` from nearest break, `1.88 Mb` away, `4 bp` right MH) illustrate candidates where a long-read phased check (`ONT`/`PacBio` `ecDNA`) could cleanly resolve cis copy-and-paste vs cryptic complex shard rearrangement.
3. **TA-repeat Polθ ecDNA vulnerability:** Rebuilding a repeat-stratified local-`TINS`/MH caller specifically on long-read `ecDNA` datasets could directly test TA-repeat fragility alongside Sfeir et al. (2026).

---

## 5. Reusable Assets Preserved in Repository
- **Verified coordinate-convention normalizers & unit tests:** [`src/juncmech/coords.py`](src/juncmech/coords.py), [`src/juncmech/gapped_mh.py`](src/juncmech/gapped_mh.py), [`src/juncmech/tins.py`](src/juncmech/tins.py), [`tests/`](tests/)
- **Fast genome-wide 14-mer C bitset scanner + 4-part shard test:** [`scripts/optionb_shard_test_dev.py`](scripts/optionb_shard_test_dev.py)
- **Complete audit & split governance archive:** [`AUDIT_STATE.md`](AUDIT_STATE.md), [`LAB_NOTEBOOK.md`](LAB_NOTEBOOK.md), [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md), [`docs/HARTWIG_DAR_PROPOSAL.md`](docs/HARTWIG_DAR_PROPOSAL.md)
- **Built & audited per-junction `DEV` shard-test ledger:** [`results/optionb_mmbir/OPTIONB_SHARD_TEST_DEV.md`](results/optionb_mmbir/OPTIONB_SHARD_TEST_DEV.md), [`results/optionb_mmbir/optionb_shard_test_dev.json`](results/optionb_mmbir/optionb_shard_test_dev.json)
