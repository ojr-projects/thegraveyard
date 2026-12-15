# Corpse Interaction Profile — `Multicollis-maximalis__syn120_mirna_chromatin_processing` (`miRNATissueAtlas 2027` × `ChIP-Atlas BED05`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__syn120_mirna_chromatin_processing/TOMB.md`](../../remnants/Multicollis-maximalis__syn120_mirna_chromatin_processing/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`6.16 MB` track dir / `HEAD 33b29a6`, `FAST_KILL_SUBTRACK` at `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L02`](../laws/L02_alignment_and_mixture_confounding.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md), [`L08`](../MEDITATIONS.md).
- **Exact Findings (`miRNATissueAtlas DEV` `24,401` rows + `ChIP-Atlas BED05` `hg38=478` / `mm10=226` SRXs; `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **7.6% Chromatin Ceiling Prevents Residual Processing Inference (`L02`):** Intronic Host-Gene TSS chromatin genuinely predicts mature `miRNA` within-locus cross-organ variation (`hsa` `724` loci / `347` clusters / `22` organs: `r=0.2764`, `R²_within=0.0763`, `R²_dc=0.0633`, `p=0.0010`; `mmu` `707` loci / `27` organs: `r=0.2685`, `R²=0.0720`, `R²_dc=0.0819`), beating hairpin-only (`R²=0.0152`, `5×–7.4×`) and `+50 kb` decoy (`0.0011`, `~70×`), with strong ortholog residual conservation (`r=0.4610`, `Illumina 0.3444`). Yet subtracting `~7.6%` variance leaves **`~90–92%` unsubtracted mixture/enhancer/depth noise in $R = Y - \hat{f}(X)$**, and organoid `ΔŶ_chrom` explained **`<= 0%`** (`r=-0.0664` brain, `-0.0622` heart) of conserved organoid `ΔY` (`r=0.3895`, `0.6342`).
  - **`tRF` Zero-Inflation & Paralog Collapse (`L05`):** `hsa tRF` failed organ-block permutation (`320` loci / `19` `AA-Anticodon` clusters / `10` organs: `R²_within=-0.0178`, `R²_dc=-0.3458`, `p_perm=0.3936`; `94.90%` sample zeros; `72.97%` multi-copy paralogs), while `mmu tRF` had only `70` `DEV` rows (`2` shared organs → `0` pairs).
  - **Algebraic `5p/3p` Cancellation Discovery (`Test 2`):** Across `218` matched `5p/3p` hairpins (`4,796` obs), promoter chromatin drove **`10.62%`** (`r=0.3261`, `p=0.0020`) of `TotalHairpin 0.5*(5p+3p)` vs **`0.0%`** (`R²_within=-0.0011`, `r=0.0168`, `p=0.2695`) of `ArmSelectionRatio (5p-3p)` — seeding an algebraic spinoff adding untouched **`Macaca mulatta` (`49` tissues, `715` samples)**.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`cld66_scp_mnar_factors`](Multicollis-maximalis__cld66_scp_mnar_factors.md) (`P-190` CAFT / Tobit) | Tested `LeftCensoredAFT` (`P-190`-inspired) against `94.9%` tRF / `69.7%` miRNA LOD zero spikes (`r_drive = 0.2057 / 0.2254`): confirms censored compositional regression handles depth-coupled zeros (`r=-0.662`), though `19` tRF clusters & `10` organs still fail permutation (`L05`). | `[VERIFIED]` |
| [`RiboTriad`](RiboTriad.md) (`A4-S4` shared denominator) & [`06_msms_phys`](Multicollis-maximalis__06_msms_phys.md) (`log(y/b)`) | `Test 2`'s `5p - 3p` within-hairpin ratio cancels both transcriptional promoter drive (`0.0%`) and library-composition simplex closure identically to `06_msms_phys`'s same-bond `log(y1+/b1+)` ratio—avoiding [`RiboTriad`](RiboTriad.md) `A4-S4` external-denominator distortion because `-5p` and `-3p` share one precursor and library. | `[SYNTHESIS — UNTESTED]` |
| [`MonoPep`](MonoPep.md) (`Theorem G7b`) & [`weft-qec`](weft-qec.md) | `syn120` extends `MonoPep`'s residualization warning into observational multi-omics: regressing out an unpaired weak covariate (`R² = 7.6%`) leaves `92%` of the confounder inside residual `R`, proving two-stage residualization fails whenever the nuisance proxy lacks high $R^2$ (`L02`). | `[VERIFIED]` |
