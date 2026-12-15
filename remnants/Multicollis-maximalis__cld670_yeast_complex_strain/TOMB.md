# TOMB — `Multicollis-maximalis` / `cld670_yeast_complex_strain` (`P-23` × `1,011 Yeast Proteomes`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `d6df403e20e2ae6d40f4399815ccde374fb1dbe2`) |
| **Source Subpath** | `workspaces/cld670_yeast_complex_strain/` (`Phase 0`, literature & feasibility audit only) |
| **Kill Date** | `2026-12-14` (`PHASE0_SCOOP_REPORT.md` + two isolated spinoff scoop/feasibility audits) |
| **Kill Category** | `PRE_EXEC_KILL` (`DROPPED — Phase 0 Scoop & Feasibility Kill`, `NARROW_GAP`) |
| **Vault / Split Status** | **100% VIRGIN / ZERO DATA DOWNLOADED** (`0` Zenodo `10567083`, Mendeley `w8jtmnszd9`, or Zenodo `14933903` matrices downloaded or modeled) |
| **Source Footprint** | `27,291` bytes (`~27 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld670_yeast_complex_strain/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Original `cld670` Premise (`P-23` Trans-Chromosomal Aitchison & Tobit Complex-Stoichiometry Buffering):** Apply Aitchison log-ratio geometry + two-sided Tobit censoring (`P-23`) across 942 wild yeast proteomes (`Teyssonnière et al.` *PNAS* 2024) + Messner 5K knockouts to detect aneuploidy dosage compensation & variant-MNAR dropout.
- **Evaluated Spinoff Formulations (before Phase 1):**
  1. **`P-167` (`UT-IGSP`) + `P-166` (`ICP`)**: Causal DAG discovery on Messner `5K KO` validated against Jakobson (*Science* 2025) `trans-pQTN`s.
  2. **`P-99` (`cML-MA`/`CAUSE`) + `P-28` + `P-166` (`ICP`)**: Multi-pQTL Mendelian randomization from Jakobson 2025 into `5K KO` / stress fitness.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Evaluated Yeast Proteome Triad (all `DEV`/`VAL_DEV`/`VAULT_FINAL` remain 100% uncreated/unexposed):**
  - `Teyssonnière et al. 2024` (*PNAS* `e2319211121`, Zenodo `10567083`): only `630` proteins (`283` with `<= 2` peptides), already `CommonPeptide_Approach` filtered (peptides shared in `>=80%` isolates) and `impute.knn`-imputed (`<4%` missingness).
  - `Muenzner et al. 2024` (*Nature* 630:149–157, `MSV000090435` / `PXD044526` / `PXD048219`): deeper `1,576` proteins × `796` isolates + synthetic disomes + `>100` aneuploid 5K KO strains.
  - `Messner et al. 2023` 5K KO proteome (Mendeley `w8jtmnszd9`, Cloudflare JS-gated, bundled inside Jakobson's `7.84 GB` Zenodo `14933903` archive): `4,699` KO strains × `1,850` proteins (`n_0 = 388` clonal WT controls); `yeast5k_growthrates_byORF.csv` covers only `1/12` stresses (`min glc_2%`).
  - `Jakobson et al. 2025` (*Science* `10.1126/science.adu3198`, `science.adu3198_data_s4.csv`): `851` `RM11 × YJM975` segregants × `1,225` proteins (`6,476` pQTLs across `923` proteins).
  - `Yeast Phenome` (`10.5281/zenodo.7714354`, `yp_haphom_20221025.tar.gz`, `637 MB`): 12-stress KO fitness truth.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

*(No solver code written; analytical Phase 0 feasibility proofs only.)*
- **Four Structural & Mathematical Obstacles Verified Pre-Download:**
  1. **`UT-IGSP` Undefined at $n_k = 1$:** In Messner 5K KO, **`4,554 / 4,699`** KOs have **$n_k = 1$** replicate (`141` $n_k=2$, `4` $n_k=3$), while `388` WT controls have `>50%` technical MS variance (`CV 8.1%` pooled vs `11.3%` WT) at $n_0 = 388 \ll p = 1,850$, breaking both two-sample conditional invariance and WT observational CI tests.
  2. **Sparse `20%` KO∩Protein Overlap:** Only **`960 / 4,699`** (`~874` verified reduced) KOs delete a protein measured in Messner's proteome, omitting TFs/kinases/essential genes and Jakobson hubs (`IRA1/2`, `PDE2`, `FRE1`, `PHO2`, `FUR4`, `RIM15`, `PRP2`).
  3. **`77.7%` Trans-Hotspot Collapse Destroys `cML-MA` Plurality:** Verified live on `science.adu3198_data_s4.csv`: of `6,476` pQTLs (`126` cis `<=1 kb`), **`5,030 / 6,476` (`77.7%`)** fall inside `86` 50-kb trans-hotspots (`92.0%` in `150` `>=10`-target bins). Only **`32 / 657` (`4.9%`)** of `>=3`-IV proteins keep `>50%` non-hotspot IVs (`0 / 657` outside `>=10`-target bins), while Ras/PKA pleiotropy (`Orr p < 10^-250`) locks `cML-MA` onto hotspot slopes!
  4. **Weak-IV Limit:** Median per-pQTL `varExp = 0.0102` ($F \approx 8.8$ at $N=851$); ~400–600 F6 LD blocks under-identify `CAUSE`.

---

## 5. Verified Quantitative Results & Audit Ledger (`Phase 0` Literature & Metadata Checks)

- **Direct Primary Scoop (`cld670`):**
  - `Muenzner et al. 2024` already proved **`70.5%`** of aneuploid chromosome proteins (`44%` complex subunits, `63%` non-complex) undergo `~25%` UPS/proteasome attenuation on a `2.5×` deeper cohort (`1,576 × 796`) of the exact same `1,011` yeast collection.
  - `Teyssonnière 2024` left `<4%` missingness (`impute.knn`), starving `P-23` two-sided Tobit (`D4` non-exercise risk).
  - `Van Dyke et al.` (*bioRxiv* May 2026) showed mRNA–protein genetic effects are largely concordant once noise is controlled; `Besse et al.` (*Nat. Genet.* 2026) already mapped `piQTLs` across `61` yeast complexes via PCA.
- **Spinoff Audits:** Both `UT-IGSP + ICP` (vs `inspre` 2025, `IBCD` 2026) and `cML-MA + MVMR` (vs `Renganaath & Albert` *Cell Genomics* June 2025 on `46` stress traits) rated **`NARROW_GAP` — DO NOT PROMOTE**.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Three Clear Feasibility Lessons Before Downloading Proteomics/QTL Matrices:**
  1. Never pair `P-23` Tobit with pre-imputed (`<4%` NA), common-peptide-filtered proteomics (`Teyssonnière 2024`).
  2. Never propose two-sample interventional DAG discovery (`UT-IGSP`) without verifying $n_k \ge 2$ replicates per intervention (`4,554 / 4,699` at $n_k=1$ kills invariance testing) and perturbation–readout node overlap (`20%`).
  3. Always run the live **Trans-Hotspot Plurality Check** on yeast pQTLs/eQTLs before pitching `cML-MA` (`77.7%` hotspot dominance violates MR plurality).
- **Split Purity:** Zero `DEV` exposure across Zenodo `10567083`, `14933903`, and Mendeley `w8jtmnszd9`.

---

## 7. Resurrection Conditions & First Steps

Only revisit under two tightly scoped designs:
1. **`n_k = 1`-Native Unknown-Intervention Confounded SEM** ($R = (D_{\text{KO}} + C_{\text{aneu}} + S_{\text{off-target}} + L Z)(I - B)^{-1} + E$), OR shift to multi-cell KO atlases (e.g., 3,500-KO single-cell yeast atlas, *Nat. Commun.* 2025 `10.1038/s41467-025-57600-4`).
2. **Hotspot-PC-Adjusted Two-Sample Weak-IV MVMR (`P-28`):** Cross Jakobson `851` haploid proteome with `Yeast Phenome` (`zenodo.7714354`) 12-stress KO fitness, gated strictly on `>= 150` proteins retaining conditional $F_{\text{cond}} \ge 10$ after projecting out top hotspot PCs.
