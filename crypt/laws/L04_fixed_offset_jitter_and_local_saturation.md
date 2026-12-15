# Law L04 — Fixed-Offset Jitter, Markov-Buffer Blindness & Local Saturation

> **Statement:** Biological motifs with `>= 1 bp` positional jitter defeat fixed-grid sequence statistics (`WEFT` fixed-offset), yet naively softening them via `LOO-Boltzmann` anti-diagonal alignment either (a) **self-blinds** short motifs (`2–6 bp`) when `markov_buf = 3`, or (b) merely rediscovers canonical structures **already saturated** by textbook thermodynamics (`RNAfold`, `DNAfold`) and pretrained deep models (`Puffin`, `ProCapNet`, `MoCHI`, `Pangolin`, `Jenga_AnisoGP`).

---

## 1. The Three-Way Squeeze (`[VERIFIED]`)

```
Fixed-offset WEFT        (0 bp tolerance)  ──▶ Shattered by ±1–3 bp jitter (Rend-seq, SNOWMAN, Delly)
Too-wide LOO buffer      (markov_buf = 3)  ──▶ Self-blinds 2–6 bp biology (Polθ snap-back helpers = 0.00!)
Large/clean stems        (>= 7–8 bp)       ──▶ Already owned by RNAfold / DNAfold / Puffin / MoCHI / GP
```

---

## 2. Verified Evidence Across the Graveyard (`[VERIFIED]`)

### A. Jitter Destroys Fixed-Offset Operators
- **[`weft-microbe`](../interactions/weft-microbe.md) (`3A`, *E. coli* `Rend-seq`):** Fixed-offset terminator hairpin operator scored `T_comp p_adj = 0.0859` (vs `3-mer+GC AUC = 0.7173`) due to `±1–3 nt` cleavage/terminator register jitter relative to transcript 3' ends. Meanwhile `weft-hillclimb triage` (`05_weft_ribo`) had to abandon downstream `+12..+36 nt` mRNA scanning because ribosome footprint jitter smears phases.
- **[`chromatin-repair`](../interactions/chromatin-repair.md):** `SNOWMAN` BEDPE breakpoints carried **`±1–3 bp` alignment uncertainty** across repeat/MH junctions.
- **[`syn115_119_psi_recoding_adar`](../interactions/Multicollis-maximalis__syn115_119_psi_recoding_adar.md):** Bisulfite-based `PRAISE` (`GSE212210`) poly-U deletion calling exhibits **`±1 nt` alignment jitter** relative to single-base chemical `BACS`: `PRAISE ∩ BACS` `DEV` concordance jumps from `239` (`r_s = 0.642, r_p = 0.868`) at exact `0 nt` to **`358` (`r_s = 0.699, r_p = 0.905`)** at `±1 nt` (`52.5%` recall vs `34.8%`). `[CONFIRMED]`

### B. `markov_buf = 3` Self-Blinds Short Stems (`2–6 bp`)
- **[`09_weft_snapback`](../interactions/weft-hillclimb__09_weft_snapback.md):** Real Polθ snap-back fold-back primers are `m = 2–4 bp` (at most `5–6 bp`). With `markov_buf = 3` excluding nearby helper rungs from biasing alignment, expected helper rungs = **`0.00`** for `m <= 3` and **`0.50`** for `m = 4`. Across `±60 bp` ($K_c = 60\text{–}120$ registers), `LOO-Radon` delivers `Z = 0.00–0.34` (`<= 0.15` even for `6 bp + 2 mm + bulge` at `N = 20,000/arm`), swamped by `66.8` exact `3-bp`, `16.0` exact `4-bp`, and `140.7` `6-bp <= 2-mm` random hairpins per `100 bp` flank! Meanwhile, `DNAfold` owns any stem `>= 8 bp`.

### C. Local & Canonical Saturation by Existing SOTA
| Corpse | Target & Model Tested | Exact Incumbent Saturation Result |
|---|---|---|
| **[`07_weft_radon`](../interactions/weft-hillclimb__07_weft_radon.md)** | *E. coli* `cUUCGg` tetraloops (`Rend-seq`), *B. subtilis* `ΔnusA`, `Mikl` PRF | 6-mer regex `CU[ACGU]CGG` (`FG 91/1348 vs BG 28/1348`, `p=2.7e-9`), 10-line perfect stem (`G²_D3 = 47.7–82.7`), and `RNAfold`-MFE (`50.2–66.4`) beat/matched `LOO-Radon` (`46.56–75.86`); `ΔnusA` `LOO-Radon` added **`ΔR² = -0.0113`**; `B. subtilis GU-vs-AC` collapsed (`+2.64 → +0.95, p=0.172`). |
| **[`weft-microbe`](../interactions/weft-microbe.md)** | *B. subtilis* `3C` `RNAfold` residual | `dR2 = -0.01508` below `RNAfold`. |
| **[`weft-audit`](../interactions/weft-audit.md)** | `Pangolin` GTEx SpliceMap; `Baymer` `1000G chr22 v2`; `HARPE` interior vs `Puffin` | `Pangolin` locally saturated (`Booster dR2 = 0.00000 / -0.00005` on `±20 bp`, `-0.00028 / -0.00016` on `±100 bp`); `Baymer` `+0.000557 < 0.002` bits/site (`Floor1_share = 0.2077`); `HARPE` `96%+` shared with `Puffin`/`ProCapNet` (`r=0.9588`). |
| **[`07_twinpeaks`](../interactions/Multicollis-maximalis__07_twinpeaks.md)** | Combinatorial DMS `d<=3 → d>=5` & sparse `N=500` & 3D contacts | `1D MoCHI-2S`/`LANTERN-RBF` matched 3D contacts (`p=1e-15..2.5e-22`), `LANTERN` beat `MonoRank2` `10/10` (`CH65`) & `9/10` (`CR9114`), `Jenga_AnisoGP` swept **`5/5`** `N=500` (`R² = 0.8604–0.9814`) and won/tied `6/7` extrapolation tasks. |
| **[`weft-scalefree`](../interactions/weft-scalefree.md)** | `CR9114 H3` (`SIM-k2` vs `MoCHI-3S Joint`) | `SIM-k2 OOF R² = 0.97482` beat `MoCHI-2S` (`+0.00982`) & `vcregression` (`+0.02791`), **but tied converged 2-trait `MoCHI-3S Joint` (`0.97500`, `Δ = -0.00018`, `2/5+` folds)** across `DEV`, `VAL_DEV`, and `VAULT_FINAL`. *(Also `[CONFIRMED]` pre-execution parking of [`weft-ribo`](../interactions/weft-ribo.md) `+12..+35 nt` & [`weft-rna`](../interactions/weft-rna.md)!) | `[CONFIRMED]` |
| **[`09_scalefree_me`](../interactions/Multicollis-maximalis__09_scalefree_me.md)** & **[`10_scalefree_sga`](../interactions/Multicollis-maximalis__10_scalefree_sga.md)** | `Bloom 2015` QTL (`20` traits) & `Costanzo 2016/2021` yeast SGA (`ExE`/`ExN`/`NxN`, `14` stresses) | Clean yeast genetics lacks Regime-4 floors (`0/20` Bloom flags; `π_floor <= 0.0001` SGA). `Rank-INT` left only `1.6%` (`1/64`) mirage over `ScaleFree-InvTrans` (`negative OOF Δρ`); Costanzo `f_i f_j` captured `99.4%` (`M1a +0.58%` RMSE, `AUPRC 0.1866 vs 0.1845`). | `[CONFIRMED]` |
| **[`cld108_dms_floor_epistasis`](../interactions/Multicollis-maximalis__cld108_dms_floor_epistasis.md)** | `MaveDB` multi-mutant (`5` screens) & `ClinVar` (`10` `<= 30%`-disjoint clusters) | 2018 `Unwt-ForwardSIM` already captured **`97.7%–99.99%`** of fixed-$\eta$ RMSE gain (`WLS`/`Tobit` `<2.33%` delta); within-assay `Box-Cox` (`AUROC 0.7402`, floored `AUPRC 0.6987`) beat all `P-02` models on `ClinVar`. | `[CONFIRMED]` |
| **[`cld319_bridge_rna_epistasis`](../interactions/Multicollis-maximalis__cld319_bridge_rna_epistasis.md)** | `IS621` bridge RNA (`MOESM3` Target `9,016` / Donor `10,603`) | Mononucleotide `B3_AdditiveSIM` captured `R²_all = 0.5987` Target (`P04 ΔR² = +0.0002`), saturating pairwise epistasis while leaving `~45–50%` 1D biophysical variance (`mm=0/1`) spun off to `11_bridge_rna_biophysics`. | `[CONFIRMED]` |
| **[`cld66_scp_mnar_factors`](../interactions/Multicollis-maximalis__cld66_scp_mnar_factors.md)** | `nPOP` (`pSCoPE -> plexDIA`, `1,970×363` WM989) | Volume/concentration-normalized `SoftImpute` (`ExtMelR = 0.9293`), `Mean-SVD` (`CDC_rho = 0.5881`), `CC-PCA` (`PxProjR = 0.4084`), & `HKNN-10` saturated `C2_AUC = 1.0000` ahead of `P-65` IPW. | `[CONFIRMED]` |
| **[`12_ecdna_coset`](../interactions/Multicollis-maximalis__12_ecdna_coset.md)** | `AmpliconRepository` FISH (`N=59`/`41`) & `CoRAL` (`N=60`/`115`) | `AC 2.0.1` native `signed cc_margin` (`0.0618 / 0.0467`) & `median_feature_CN` (`0.8056`) beat `Coset gap` (`0.1299 / 0.0959`) once `1.0` constant-confidence bug was fixed. | `[CONFIRMED]` |
| **[`cld721_p79_metabolome_geom`](../interactions/Multicollis-maximalis__cld721_p79_metabolome_geom.md)** | `muller2022` `7` LOCO studies, `CAMP`, & `CCLE` | Ridge `rCCA` beat `Procrustes–Bures` **`7/7` LOCO** (`ΔFOSCTTM = +0.0532 [+0.0389, +0.0666]`), and `scPerturb E-distance` matched null debiasing while resisting `3.5×` uneven-$N$ drift. | `[CONFIRMED]` |
| **[`cld571_crossnobis_gi`](../interactions/Multicollis-maximalis__cld571_crossnobis_gi.md)** | Replogle `RPE1` / `K562` & `Norman 2019` | `OCCAM` (Nov 2026) showed simple `PCA+TVN` (`44.67%`) already sits within **`~1.5` points** of 90M-param deep baselines (`46.15%`), alongside `EFAAR` & `scPerturb`. | `[CONFIRMED]` |
| **[`06_msms_phys`](../interactions/Multicollis-maximalis__06_msms_phys.md)** | `ProteomeTools` HCD/CID (`3.14M` `DEV` spectra) | `Prosit 2020` (`SA ~ 0.90–0.92`) & `FastSpel` (2025) saturate canonical MS/MS intensity (`Tier2d` `0.584–0.631`); paired `HCD vs CID` (`> 0.35 m/z`) is **`97.3%` (`0.491 / 0.505`)** 1D/local (`Distal 20x20` `+0.00969`). | `[CONFIRMED]` |
| **[`idv2_01_hdx_ex2`](../interactions/Multicollis-maximalis__idv2_01_hdx_ex2.md)** | `Start2Fold`, `HDX-NMR` (`16` anchors), & peptide HDX-MS | `LMEFold (2026)` reached `Start2Fold` AUC **`0.831`** (vs our `0.751`), `Kan et al. (*bioRxiv* Dec 2, 2026)` hit `r=0.437` + targeted EX2 deconvolution next, alongside `HXEnsemble` (`M14+PF_DH+3ALA`), `PFNet`, `AIMS-Fold`, and `MInt-HDX`. | `[CONFIRMED]` |
| **[`05_del_synergy`](../interactions/Multicollis-maximalis__05_del_synergy.md)** & **[`cld858`](../interactions/Multicollis-maximalis__cld858_cfdna_nuclease_coupling.md)** | `KinDEL` barcode synergy & cfDNA nuclease end-coupling | `deldenoiser` (2020), `DELi` (2026), & `DEL-Compose`/`KinDEL` (`ρ=0.766/0.509`) saturate synthon debiasing; `Jiang 2026` (*Cell Genomics* `4-end`) & `JEEPERS` (*Nat. Methods* `JCR`) already occupy cfDNA co-cleavage/repair. | `[CONFIRMED]` |
| **[`cld823_comp_susie_panel`](../interactions/Multicollis-maximalis__cld823_comp_susie_panel.md)** & **[`cld844`](../interactions/Multicollis-maximalis__cld844_pmhub_plant_metabolome.md)** | `MAGE`/`Tahoe` compositional fine-mapping & `LOTUS` plant MS2 priors | `crumblr-SuSiE` (2025) beats `Comp-SuSiE` (`+2.348 vs +1.676` `MAGE`; `+8564 vs +8002` & `2.2% vs 96.1%` ghosts in `Tahoe`); raw `LOTUS TaxonFreq` (`B1 = 0.1752`) beats `P-199` (`0.1700`) and `73%` non-glycosides dilute `P-162`. | `[CONFIRMED]` |
| **[`cld874_rlbase_rloop_deconv`](../interactions/Multicollis-maximalis__cld874_rlbase_rloop_deconv.md)** | `RLBase` non-`QmRLFS` low-GC-skew R-loop & `sBLISS` DSBs | `B0_SeqExprChrom` (`ATAC+RNA+GC`: `0.8770 / 0.1901` HEK293 `2HBD`, `0.7517 / 0.1250` `K562 sBLISS`) & `B3_NaiveConsensus` (`0.9216 / 0.3073` `DRIPc`) beat `P50/P60/P197/P26` alongside `R-loopBase v2.0` (*NAR* 2026). | `[CONFIRMED]` |

---

## 3. Escape Routes (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

1. **`[VERIFIED]` Where Geometry Is Anchored (`1D`, not `2D`):** Anchor `j ≈ 0` at `3'-OH` (`09_weft_snapback` → `1D` banded SW) or pin `c ∈ {-2, -3}` for `APOBEC3A` `s=3,4` loops (`S02`).
2. **`[VERIFIED]` Rigid vs. Non-Canonical Boundary (`08_weft_spacer`):** Type I RM spacers are fixed per `HsdS` allele (`0-bp` jitter → rigid `WEFT` wins), whereas canonical hairpins (`0 bp` or `±1 bp`) belong to `RNAfold`.
3. **`[SYNTHESIS — UNTESTED]`:** Reserve softened `2D` `LOO-Radon` **strictly** for `RNAfold`-blind **non-canonical / tertiary** base-pairings (`G·A` sheared, pseudoknot long-range interactions) under purity stratification (`S05`).
