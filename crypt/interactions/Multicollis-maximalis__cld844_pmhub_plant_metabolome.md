# Corpse Interaction Profile — `Multicollis-maximalis__cld844_pmhub_plant_metabolome` (`LOTUS` + `MS/MS` Plant Taxon)

- **Source Remnant:** [`remnants/Multicollis-maximalis__cld844_pmhub_plant_metabolome/TOMB.md`](../../remnants/Multicollis-maximalis__cld844_pmhub_plant_metabolome/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`1.30 MB` track dir / `HEAD b271c58`, `FAST_KILL_SUBTRACK` at `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md).
- **Exact Findings (`13.05 s` pure-Go `go_probe/`, `7,961` `DEV` queries / `1,876` `(aglycone, family)` clusters; `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Upstream Quarantine & Deglycosylated Vault Integrity (`L03`):** Quarantined `pmhub.org.cn` (expired SSL, *NAR* EoC `PMC10767928`, `77.0%` `CFM-ID` synthetic spectra), curating an authentic open plant corpus (`5,967` `IK14`s, `467` APG IV families, `24,087` MS2 spectra from `LOTUS + WCVP + MassSpecGym1.5 + MassBank 2026.11 + GNPS Gold LQ=1`). Blocking jointly by `aglycone_ik14 × family_apg4` prevented **`3,701` identical-aglycone `InChIKey-14` core leaks** (`28.2%` glycosylated).
  - **PU Exposure Debiasing Falsified; Narrow Glycoside Niche Lives (`L04`):** `P-199/P-92` inverse-propensity taxonomic reweighting (`M1 = 0.1700`) lost to raw `LOTUS TaxonFreq` (`B1 = 0.1752`; `M3 - B1 = -0.0043` overall), and `73.0%` unglycosylated cores diluted `M3` below `+4.0%`. On `2,149` glycosylated/acylated queries, **`P-162` (`NL-DAG` + `[Y0]-/[Y0-H].-`) lifted `Aglycone-Core Top-1` by `+4.04%` (`[+2.29%, +5.92%]`)**, and `RRKM (3N-6)^0.50` raised cross-CE `R²` from `0.0476 -> 0.0702`.

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`syn115_119`](Multicollis-maximalis__syn115_119_psi_recoding_adar.md) & [`syn118`](Multicollis-maximalis__syn118_psi_knockrbp_apa.md) | Upstream dataset-poison quarantine ([`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md)): stripping `77.0%` `CFM-ID` + expired `PMhub` mirrors `DRS_DIRECTRMDB` exclusion, while `aglycone_ik14` blocking matches paralog-family splitting (`RiboTriad` `AA7`, `syn120` `AA-Anticodon`). | `[VERIFIED]` |
| [`06_msms_phys`](Multicollis-maximalis__06_msms_phys.md) | Complementary MS/MS physics boundaries: peptide `HCD/CID` (`06_msms_phys`) obeys discrete `20×20` bond lock-and-key rules, whereas small-molecule multi-CE plant glycosides (`cld844`) follow `RRKM (3N-6)^0.50` energy scaling + conserved `NL-DAG` aglycone sub-spectra (`[Y0-H].-`). | `[VERIFIED]` |
| *Glycoside-Only Spinoff* | Filtering strictly to `n_sugars + n_acyls >= 1` (`0` unglycosylated core dilution, `0` `-0.52%` `P-199` drag) + matching peeled pseudo-MS3 sub-spectra directly against *aglycone standards* + **`P-200 Tree-CRC`** vs `SIRIUS`/`MIST`/`MassSpecGym` on fresh splits. | `[SYNTHESIS — UNTESTED]` |
