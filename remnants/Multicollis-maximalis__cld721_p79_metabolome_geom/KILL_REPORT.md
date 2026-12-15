# Kill Report (`cld721_p79_metabolome_geom`)

- **Track:** `cld721_p79_metabolome_geom` (`P-79`: `Crossnobis` + $\alpha$-regularized `Procrustes–Bures` / `netrep`)
- **Datasets:** `muller2022_minttea_gut_metabolome` (`cld721`) + `ccle_reznik_pancancer_tumor_metabolome` (`cld722`)
- **Verdict:** **`DROPPED` — KILLED AT `v0.05` UNDER SHARPENED BINARY-UPSIDE KILL BAR**
- **Harvested Kernel:** [`kernels/go/p79_crossnobis_bures/`](../../kernels/go/p79_crossnobis_bures/) (standalone pure-Go `Crossnobis` + `Procrustes–Bures` package, `4/4` tests PASS)
- **Vault Status:** `VAL_DEV` and `VAULT_FINAL` remain **100% SEALED AND UNTOUCHED** (`0` rows read).
- **Internal Integrity Audit:** Verified clean (`p79_integrity_reviewer`, `4/4` Go unit/oracle tests PASS in `0.093s`; `go_p79` and Python reference match to `~1e-16`; zero subject/patient/cell-line/tuning leaks).

---

## 1. Why `P-79` Was Killed (Hard `DEV` Numbers & 95% CIs)

Under O.J.R.'s sharpened binary-upside kill bar, `P-79` had to either **(a)** beat converged `rCCA` / `PLS` / `MintTea sGCCA` / `vegan::protest` / `MIRTH`-rank AND unbiased `scPerturb` `E-distance` with 95% CIs excluding zero, or **(b)** unlock a clear binary cross-cohort / `CAMP`↔`CCLE` geometric conservation or uneven-$N$ ranking breakthrough rather than marginal single-cohort gains. **Both arms failed the binary bar on real `DEV` data:**

### Arm A — `Procrustes–Bures` ($\alpha \in [0, 1]$) vs Converged Incumbents (FOSCTTM, Lower = Better; 1,000× Cluster Bootstrap 95% CI)
- **Leave-One-Cohort-Out (`muller2022` `7` `DEV` studies, `115` shared CLR genera ↔ `54` shared KEGG/HMDB metabolites):**
  - **`Procrustes–Bures` LOSES decisively to `rCCA` in `7/7` studies:** `ΔFOSCTTM (PB − rCCA) = +0.0532`, **95% CI `[+0.0389, +0.0666]`**; also loses to **`PLS`** (`+0.0348`, 95% CI `[+0.0232, +0.0464]`) and ties/trails `sGCCA` (`+0.0235`) and `MIRTH`-rank (`+0.0166`). (E.g. `FRANZOSA`: `PB=0.270` vs `rCCA=0.219`; `KANG`: `0.365` vs `0.279`; `SINHA`: `0.472` vs `0.406`.)
- **Within-Study Gut Alignment (`muller2022` `8` `DEV` studies, `DEV_TUNE -> DEV_TEST`):**
  - `PB` beats `PLS` (`-0.0314`, CI `[-0.0575, -0.0016]`) and `MintTea sGCCA` (`-0.0438`, CI `[-0.0689, -0.0196]`), **but ties/trails `rCCA`** (`+0.0188`, CI `[-0.0045, +0.0455]`) and **`MIRTH`-rank** (`+0.0187`, CI `[-0.0215, +0.0637]`).
- **`CAMP` Primary Tumors (`9` `DEV` cohorts, raw & TME-residualized):**
  - `PB` beats `PLS`, `sGCCA`, and `vegan::protest` (`-0.0346` raw, `-0.0376` TME-adj), **but does NOT beat `rCCA`** (`camp_raw: -0.0162`, CI `[-0.0379, +0.0014]`; `camp_tme: +0.0134`, CI `[-0.0206, +0.0541]`) or **`MIRTH`-rank** (`-0.0015` / `+0.0112`).
- **`CCLE` Cell Lines (`536` `DEV` lines, raw & media/doubling-time adjusted):**
  - `PB` collapses onto the **`alpha = 0.00`** boundary (ZCA/CCA limit, `0.0706` raw / `0.0675` media-adj), merely tying `MIRTH`-rank (`0.0695` / `0.0686`) and edging `rCCA` (`0.0790` / `0.0759`) with zero interior-$\alpha$ gain.

### Arm B — `Crossnobis` vs `NaiveMahal` & Unbiased `E-distance` + `CAMP`↔`CCLE` Binary Tipping-Point Test
- **Null calibration (`muller2022`):** `Crossnobis` successfully stripped finite-$N$ positive null bias (e.g., `KOSTIC` `n_subj=19`: `NaiveMahal=9.79 [null=8.48]` → `Crossnobis=2.19 [null=0.36]`; `JACOBS`: `null=5.11 → 0.04`), **but `scPerturb`'s unbiased `E-distance` ALSO achieved near-zero null bias** (`ERAWIJANTARI=-0.001`, `FRANZOSA=-0.008`, `WANG_ESRD=-0.004`).
- **Uneven-$N$ Subsampling Failure (`FRANZOSA_IBD_2019` `n_case = 164 -> 10` vs fixed `n_ctrl = 56`):**
  - **`Crossnobis` STILL inflated `3.5×` (`9.09 -> 31.70`)** almost identically to `NaiveMahal` (`9.52 -> 43.60`), while **`EDistance` (`2.272 -> 2.408`) and `EDistanceSq` (`55.98 -> 59.72`) stayed within `~6%` flat!**
  - *Root cause confirmed by internal audit:* IBD cases have genuinely higher within-group variance and shifted covariance (`tr(S_case)/P = 0.975` vs `tr(S_ctrl)/P = 0.778`; `diff^T P_case diff = 8.89` vs `diff^T P_ctrl diff = 40.88`). Subsampling cases shifts the pooled Ledoit–Wolf precision from 75% case (`P_case`) to 85% control (`P_ctrl`) and raises shrinkage (`0.208 -> 0.474`). Using fixed control precision keeps `Crossnobis` flat (`35.57 -> 39.43`), proving **pooled `Crossnobis` is NOT uneven-$N$ invariant under heteroscedastic disease covariance**.
- **`CAMP` ↔ `CCLE` 8-Lineage Binary Tipping-Point Test:**
  - `CAMP` vs `CCLE` 8-lineage RDM Spearman correlation is **null/negative across all metrics** (`Crossnobis`: `-0.090` unadjusted, `-0.124` TME+Media adjusted, `-0.013` vs full 225 `CCLE` metabolites; `EDistL2`: `-0.412` / `-0.448`; even complete-case 6-lineage raw `log2`: `-0.25`).
  - *Root cause:* Each `CAMP` lineage is measured in a separate cohort/platform with incompatible log2 offsets (`OV` centered at `-0.09` with `206` zeros vs `COAD` at `4.4` vs `RC18` at `20.73`), so cross-cohort lineage centroids confound tumor lineage with MS study batch, and `DualBures` at $\alpha=0$ on $K=8$ centroids with $P \ge 7$ degenerates to `1.000` (`7×7` orthogonal subspace saturation).

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

*Prompt (`AGENTS.md` §3.4): "Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?"*

Yes — strict `DEV` observations, `DATA_QC`, and kill anatomy expose three concrete residual scientific leads (with `VAL_DEV` and `VAULT_FINAL` 100% sealed, though any spinoff touching `DEV` must plan fresh vault splits or external confirmation cohorts):

1. **Control-Precision (`Ref-Crossnobis`) vs Pooled `Crossnobis` in Heteroscedastic Disease Cohorts (`muller2022` & `CAMP` Paired Tumor–Normal):**
   - *Observation:* Pooled `Crossnobis` failed uneven-$N$ invariance in `FRANZOSA_IBD_2019` (`9.09 -> 31.70`) because disease dispersion exceeds healthy-control dispersion (`tr(S_case)/P = 0.975` vs `0.778`), whereas anchoring precision strictly on the **healthy/normal reference group** (`Fixed_Ctrl_Prec`) held the contrast flat (`35.57 -> 39.43` across $n_{\text{case}}=10..164$). Similarly, within `CAMP` cohorts that have matched Normal controls (`BRCA_Terunuma`, `COAD`, `PRAD`, `RC18`), **within-cohort Tumor–Normal `Ref-Crossnobis`** avoids the cross-cohort MS scale trap entirely.
   - *Potential spinoff?* Moderate (`THEORY / METHODOLOGICAL NOTE`, not high-upside alone unless paired with a clear clinical/biomarker endpoint).

2. **Direct Quantification of TME-Driven vs Cell-Intrinsic Transcript–Metabolite Coupling (`CAMP` vs `CCLE`):**
   - *Observation:* Stripping just `<= 3` `DEV_TUNE` TME immune-signature PCs consistently *degraded* within-cohort RNA↔metabolome alignment across `CAMP` primary tumors (`BRCA_Terunuma: 0.171 -> 0.272`, `COAD: 0.258 -> 0.320`, `CPTAC_GBM: 0.179 -> 0.279`, `PDAC: 0.139 -> 0.306`, `RC18: 0.116 -> 0.183`), whereas stripping `Media + Doubling Time` in pure `CCLE` cell lines slightly *improved* alignment (`0.071 -> 0.067`).
   - *Angle:* Rather than trying to align bulk `CAMP` metabolomes to `CCLE` across incompatible MS platforms (`8`-lineage `RDM ~ 0`), **compare the gene-to-metabolite structural transferability (`RNA -> Metabolite` out-of-cohort prediction or pathway-level covariation) after TME-peeling in `CAMP` vs media-peeling in `CCLE`**. However, note that `Benedetti et al. 2023` (`CAMP`) and `Xie et al. 2025` (`UnitedMet`) already analyzed immune/TME GMIs and RNA→metabolite imputation heavily, so any spinoff here would need a sharp, unscooped mechanistic target (e.g., predicting `CAMP` normal-adjacent vs tumor cell-intrinsic metabolic rewiring via matched `COAD`/`PRAD` patient pairs).

3. **Unaligned Gut Platform Integration (`WANG_ESRD_2020` `0.4%–5.4%` Jaccard Trap):**
   - *Observation:* `WANG_ESRD_2020` has strong within-study disease signal (`Crossnobis = 47.44`, `PB_fosc = 0.170`) yet shares only `2–19` KEGG/HMDB IDs with sibling `DEV` studies (`JACOBS` shares `20–36`), and `rCCA` outperformed `Procrustes–Bures` on shared-KEGG LOCO (`7/7` studies). Any future cross-study meta-analysis on `muller2022` must either bridge via **reaction/pathway-aggregated metabolic modules** or **taxa-projected metabolite transfer** rather than geometric Procrustes alignment on sparse KEGG overlaps.

*Recommendation:* Keep both dataset cards upgraded (`L2_PROBED`, `RICH_RESIDUAL` for within-cohort `CAMP` paired Tumor–Normal / `CCLE` media-stripped biology and `muller2022` control-precision contrasts), **archive `cld721_p79_metabolome_geom` as `DROPPED`**, and do **not** spin off a hasty incremental `Ref-Crossnobis` follow-up unless paired with a stronger clinical contrast.
