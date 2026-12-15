# Kill Report (`KILL_REPORT.md`) — `cld844_pmhub_plant_metabolome`

> **Verdict:** **`DROPPED — Clean Fast-Kill at Phase 0 / `v0.05`** (`2026-12-15`, Pure-Go Matched-Stratum Probe `13.05s`)
> **Vault Status:** `VAL_DEV` (`128` APG IV families, `14,369` aglycones, `1,110` authentic plant `InChIKey-14`s) and `VAULT_FINAL` (`135` APG IV families, `17,130` aglycones, `1,171` authentic plant `InChIKey-14`s) remain **`100% SEALED UNTOUCHED`** (OS atomic lockfiles `.val_dev.sealed.lock` and `.vault_final.sealed.lock` intact).

---

## 1. Phase 0.1–0.2 Corpus & `DATA_QC` Summary (What Passed)
1. **Live Source & Synthetic-Stripping Audit:**
   - `https://pmhub.org.cn/` failed SSL certificate verification (`certificate has expired`) and *NAR* carries an Expression of Concern (`PMC10767928`) flagging possible unauthorized third-party scraping alongside `1,130,197 / 1,467,041` (`77.0%`) in-silico `CFM-ID` spectra. Legacy `knapsackfamily.com` remains HTML-only.
   - Cross-walked cleanly to open CC/MIT anchors: **`LOTUS` (Zenodo `7534071`) + Kew `WCVP` + `MassSpecGym v1.5` + `MassBank 2026.11` (`MassBank_NISTformat.msp`) + `GNPS Gold (LIBRARYQUALITY == 1)`**, with **0** `CFM-ID`/in-silico/GC-EI/`LQ!=1` spectra retained (`>25 ppm` precursor errors dropped: `13,753`).
   - **Coverage Gate (`>= 5,000`):** **`5,967` unique authentic plant `InChIKey-14`s** (`4,816` deglycosylated aglycones, `467` WCVP-harmonized APG IV families, `24,087` deduplicated MS2 spectra including `4,041` negative-mode `[M-H]-` spectra and `4,131` multi-CE compound groups `>= 2` CEs; `62,139` WCVP synonym merges).
2. **Leak-Proof `Aglycone × APG IV Family` Blocking & `DEV` `DATA_QC`:**
   - On `DEV` (`13,189` spectra, `3,205` `IK14`s, `2,673` aglycones, `222` active families), `28.2%` (`3,716 / 13,189`) of spectra are glycosylated/acylated, and `193` aglycones spawn `>= 2` `InChIKey-14`s (`3,701` identical-core pairs that naive `InChIKey-14` splits would leak).
   - Negative-mode glycosides (`n = 663`) exhibit `64.1%` `[Y0]-` and `37.1%` `[Y0-H].-` radical-ion coverage.
   - `LOTUS` family literature DOI effort has **Gini `0.849`** (`p50 = 14` vs `Asteraceae = 7,310`, `Fabaceae = 5,398`).

---

## 2. Phase 0.3 `v0.05` Falsifier Results (`DEV` `K=5` Joint `Aglycone × APG IV Family` CV)

Evaluated strictly inside matched `(polarity, instrument, ce_type, ce_bin)` strata (`|ΔCE| <= 12` when numeric) over formula-matched candidate pools (`5 <= |C| <= 256`, `N = 7,961` queries across `1,876` `(aglycone, family)` clusters; post-audit bug-fixed run `engine_sha256: 10b60adb...`, tie-fair exact fractional ranking):

| Slice (`N_queries` / `N_clusters`) | `B0 ModCos` Top-1 / MRR | `B1 LOTUS TaxonFreq` Top-1 / MRR | `M1 (P-199/P-92)` Top-1 / MRR | `M2 (P-162)` Top-1 / MRR | `M3 (Bundled)` Top-1 / MRR | `M3 - B1` ΔTop-1 (95% CI) | `M3 - B1` ΔMRR (95% CI) |
|---|---:|---:|---:|---:|---:|---|---|
| **Overall** (`7,961` / `1,876`) | `0.1643` / `0.3089` | **`0.1752`** / `0.3210` | `0.1700` / `0.3163` | **`0.1753`** / **`0.3235`** | `0.1709` / `0.3195` | **`-0.0043`** (`[-0.0108, +0.0016]`) | **`-0.0015`** (`[-0.0062, +0.0033]`) |
| **Glycosylated / Acylated** (`2,149` / `349`) | `0.1547` / `0.3073` | `0.1570` / `0.3122` | `0.1616` / `0.3157` | `0.1734` / `0.3350` | **`0.1795`** / **`0.3402`** | **`+0.0224`** (`[+0.0100, +0.0353]`) | **`+0.0280`** (`[+0.0171, +0.0396]`) |
| **Wild Bottom-50% (`<= 708` DOIs)** (`4,049` / `856`) | `0.1792` / `0.3237` | `0.1910` / `0.3378` | `0.1891` / `0.3352` | **`0.1917`** / **`0.3408`** | `0.1914` / `0.3397` | `+0.0005` (`[-0.0064, +0.0071]`) | `+0.0019` (`[-0.0041, +0.0077]`) |
| **Wild Low-Effort (`<= 50` DOIs)** (`908` / `130`) | `0.2237` / `0.3547` | `0.2451` / `0.3802` | `0.2407` / `0.3786` | **`0.2473`** / **`0.3852`** | `0.2440` / `0.3834` | `-0.0011` (`[-0.0131, +0.0118]`) | `+0.0031` (`[-0.0062, +0.0133]`) |
| **Negative Mode `[M-H]-`+** (`1,236` / `513`) | `0.1887` / `0.3416` | `0.2006` / `0.3593` | `0.1980` / `0.3578` | `0.2064` / `0.3652` | **`0.2092`** / **`0.3662`** | `+0.0087` (`[-0.0042, +0.0220]`) | `+0.0069` (`[-0.0024, +0.0166]`) |
| **Shuffled Null** (`7,961` / `1,876`) | `0.0563` / `0.1728` | `0.0674` / `0.1933` | `0.0675` / `0.1919` | `0.0666` / `0.1926` | `0.0656` / `0.1906` | `-0.0018` (`[-0.0061, +0.0022]`) | `-0.0027` (`[-0.0058, +0.0005]`) |

- **`Aglycone-Core Top-1` on Glycosylated / Acylated Slice (`N = 2,149`):** `B1 = 0.2764` → `M2 = 0.3125` (`+0.0362`, 95% CI `[+0.0191, +0.0547]`) → `M3 = 0.3168` (**`+0.0404`**, 95% CI `[+0.0229, +0.0592]`).
- **`RRKM` (`P-198`) Multi-CE Diagnostic (`2,118` within-compound eV pairs):** Heavy molecules (`>500 Da`) retain higher cross-CE cosine (`0.5163` vs `0.3465` for `<= 300 Da`), and normalizing $\Delta E$ by $(3N-6)^{0.50}$ increases cross-CE spectral decay $R^2$ from `0.0476` ($\beta=0$) to `0.0702` ($\beta=0.50$).

---

## 3. Anatomy of the Kill (Why the Track Failed Pre-Registered `v0.05` Bars)
1. **Why `P-199 / P-92` (`M1`) lost to `B1` (`-0.52%` Top-1 overall, `-0.44%` on wild `<= 50 DOIs`):**
   - Under realistic out-of-family, out-of-aglycone evaluation (both `aglycone_ik14` and `family_apg4` held out), raw `LOTUS` `Order`-level `NPClass` + `aglycone` frequency (`B1`) already jumps `+1.09%` overall (`+2.14%` on `<= 50`-DOI families) over pure MS2 (`B0`).
   - Re-weighting observed family occurrences by `1 / c(e_f)` adds inverse-propensity noise from sparse `<= 50`-DOI families without recovering missing clade chemistry—and subtracting global class log-odds (`lorCls`) slightly penalizes ubiquitous plant classes (`Flavonols`, `Triterpenoids`) that dominate held-out spectra.
2. **Why `M3` missed the overall & slice Top-1/MRR gates:**
   - `73.0%` (`5,812 / 7,961`) of authentic plant MS2 queries are **unglycosylated/unacylated cores**, where `P-162` has zero leverage (`M2 - B1` overall `+0.01%` Top-1).
   - Even on the `27.0%` (`2,149`) glycosylated/acylated slice, `M3` achieved `+2.24%` Top-1 and `+2.80%` MRR (missing the pre-registered `+4.0%` Top-1/MRR gate, though reaching `+4.04%` on `Aglycone-Core Top-1`).

---

## 4. Post-Kill Dataset Salvage & Spinoff Reflection (Mandatory)

> **Question:** *Does what we learned imply anything else about how the dataset(s) could meaningfully be analysed beyond what was already done?*

Yes—strictly grounded in `DEV` observations (`DATA_QC.md` + `v0.05`), **the dataset cleanly separates into one dead arm and one genuinely positive, narrower mechanistic residual**:

1. **Dead Arm (Do Not Re-Pitch):** Exposure-debiased `Order`-level PU occupancy (`P-199`/`P-92`) on static `LOTUS` occurrence tables does **not** beat `Order`-pooled raw `LOTUS` taxonomic frequency (`B1`) for MS/MS candidate re-ranking (`-0.52%` overall, `-0.44%` on `<= 50`-DOI families).
2. **Surviving Positive Niche (`P-162` Glycoside / Acyl-Conjugate Aglycone Deconvolution):**
   - Across `2,149` `DEV` glycosylated/acylated queries (`349` aglycone×family clusters), `P-162` (`NL-DAG + Y0/[Y0-H].- + conserved aglycone sub-spectrum matching`) improved **exact isomer MRR by `+0.0228`–`+0.0280`** (`95% CI > 0`) and **`Aglycone-Core Top-1` by `+3.62%`–`+4.04%`** (`95% CI [+2.29%, +5.92%]`)—and in `v0.05` `P-162` didn't even include dedicated **aglycone-library retrieval** (matching a glycoside's peeled pseudo-MS3 sub-spectrum against *unmodified aglycone standards* rather than only top-25 full-spectrum `ModCos` neighbors, nor `[Y0-H].- / Y0-` radical-ion regioisomer linkage features on the `663` negative-mode glycosides!).
   - **Recommended Spinoff Option (Strictly Contingent on Fresh Splits / External Cohort):**
     - *Target:* **Glycosylated & Acylated Plant Natural Products Only** (filtering directly to `precursor_mz` candidates with `n_sugars + n_acyls >= 1`, targeting **Aglycone-Core Top-1** + **`P-200` `Tree-CRC` FDR-calibrated aglycone + tailoring-multiset calls** where flat conformal prediction collapses to `~80%` of candidates).
     - *Why the kill does not defeat it:* `cld844` was killed by pooling `73%` unglycosylated cores with `27%` glycosides AND bundling a net-negative `P-199` PU prior (`-0.52%` drag on `M3`).
     - *Cheapest `v0.05` test & split hygiene:* Because `DEV` (`3,373` compounds) was inspected here, any spinoff MUST lock fresh splits from the untouched `VAL_DEV` (`1,110`) / `VAULT_FINAL` (`1,171`) glycoside subset (re-partitioned cleanly by `aglycone_ik14` if starting a new standalone track without reusing `DEV` tuning, or tested on external **MassBank + GNPS negative-mode flavonoid/triterpene glycoside standards**), comparing **P-162 pseudo-MS3 aglycone-core retrieval + `[Y0-H].-/Y0-` + `Tree-CRC`** directly against **`SIRIUS/CSI:FingerID` or `MIST`/`MassSpecGym` pretrained retrieval** (not just `ModCos`).
     - *Note on `PMhub 1.0`:* Leave `pmhub.org.cn` permanently quarantined due to expired SSL and *NAR* Expression of Concern (`PMC10767928`). The clean open **`LOTUS + WCVP + MassSpecGym1.5 + MassBank 2026.11 + GNPS Gold`** corpus (`5,967` authentic plant compounds) is preserved in `docs/datasets/cards/pmhub_knapsack_plant_specialized_metabolome.md` as `RICH_RESIDUAL` for glycoside/multi-CE physics (`4,131` multi-CE groups).
