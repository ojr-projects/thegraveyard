# `TOMB.md` — `Multicollis-maximalis__cld844_pmhub_plant_metabolome`

> **Lifecycle Status:** `FLAGGED_FOR_DELETION` (Fast-Kill `v0.05` Track Remnant — parent `Multicollis-maximalis` stays active under `exclusions`)
> **Compact MEA of:** `/home/oliver/code/Multicollis-maximalis/workspaces/cld844_pmhub_plant_metabolome`

---

## 1. Tombstone Metadata & Provenance

- **Remnant ID:** `Multicollis-maximalis__cld844_pmhub_plant_metabolome`
- **Parent Repo / Track:** `Multicollis-maximalis` / `workspaces/cld844_pmhub_plant_metabolome` (`P-199/P-92` + `P-162` + `P-198 RRKM`)
- **Parent `HEAD` SHA at Compaction:** `b271c58303a110e2a53792922965dc1dd040108c`
- **Kill Date & Category:** `2026-12-15` | `FAST_KILL_SUBTRACK` (`DROPPED` at Phase 0.3 / `v0.05`)
- **Original Footprint:** `1,366,410` bytes (`~1.30 MB`; `6` Go files `~60 KB`, `10` Python scripts `~96 KB`, `6` split manifests `~1.12 MB`, results/docs `~86 KB`)
- **Vault Status:** `VAL_DEV (128 APG IV families / 14,369 aglycones / 1,110 authentic IK14s) & VAULT_FINAL (135 / 17,130 / 1,171) = 100% SEALED UNTOUCHED`
- **Verbatim Kill Notice:** [`KILL_REPORT.md`](KILL_REPORT.md)

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise:** Improve plant natural-product MS/MS library identification over Modified Cosine (`B0 ModCos`) and raw taxonomic frequency (`B1 LOTUS TaxonFreq`) across matched `(polarity, instrument, ce_type, ce_bin)` strata via three physical/ecological priors:
  1. **`M1` (`P-199` / `P-92` Exposure-Debiased Phylogenetic PU Prior):** Re-weight `LOTUS` `Order`-level occurrence priors by inverse study propensity $1/c(e_f)$ and family literature DOI count (`Gini = 0.849`).
  2. **`M2` (`P-162` Glycoside/Acyl-Conjugate Aglycone Tailoring):** Peel neutral-loss sugars/acyls (`Hex -162.0528`, `Pent -132.0423`, `dHex -146.0579`, `Ac -42.0106`, `Mal`, `Coum`, `Fer`, `HexA`, `Gall`), detect negative-mode `[Y0]-` / `[Y0-H].-` radical aglycone ions, and score conserved aglycone sub-spectra (`NL-DAG`).
  3. **`M3` (`Bundled`):** Combine `M1` + `M2`, benchmarked alongside `P-198` `RRKM` Degrees-of-Freedom energy scaling $\Delta E / (3N-6)^\beta$.
- **Pre-Registered `v0.05` Gate:** Exceed `B1` cleanly on Overall `Top-1 / MRR`, wild low-effort families (`<= 50` DOIs), and **`+4.0%` Top-1/MRR** on the glycosylated/acylated slice under joint `(aglycone_ik14, family_apg4)` holdout.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Quarantined Primary Source (`L03` Trap):** `https://pmhub.org.cn/` failed SSL certificate verification (`expired`), *NAR* carries an Expression of Concern (`PMC10767928`), and `77.0%` (`1,130,197 / 1,467,041`) of spectra are synthetic in-silico `CFM-ID` predictions! `knapsackfamily.com` is HTML-only.
- **Reconstructed Open Authentic Plant Corpus (`5,967` unique authentic plant `IK14`s, `4,816` aglycones, `467` APG IV families, `24,087` deduplicated experimental MS2 spectra, `0` in-silico):**
  - `LOTUS` (`Zenodo 7534071`) + Kew `WCVP` (`62,139` synonym merges) + `MassSpecGym v1.5` (`8,477` `DEV`) + `MassBank 2026.11` (`3,684` `DEV`; `33,437` non-MS2/GC-EI dropped) + `GNPS Gold LQ==1` (`13,338` `LQ!=1` dropped; `13,753` `>25 ppm` dropped).
  - Negative mode `[M-H]-`+ (`1,236` `DEV` queries); multi-CE compound groups (`4,131 >= 2` CEs).
- **Split & Vault Protocol (`splits/SPLIT_PROTOCOL.md`, Salt `"cld844_pmhub_plant_metabolome_v1"`):**
  - **Unit:** Joint **`aglycone_ik14 × family_apg4`** (prevents `193` `DEV` aglycones = **`3,701` identical-aglycone `IK14` pairs** from leaking across naive `InChIKey-14` splits!). `66,230` clade-restricted + `8,439` cosmopolitan aglycones (`split(family) == split(aglycone)`).
  - Counts: `DEV` (`249` fam / `43,170` agly / `3,373` `IK14`, `13,189` spectra, `7,961` evaluated queries across `1,876` clusters), `VAL_DEV` (`128` / `14,369` / `1,110`, **SEALED**), `VAULT_FINAL` (`135` / `17,130` / `1,171`, **SEALED**); OS atomic `.sealed.lock` files intact; `MDE_80% = 0.0244`.

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Python Corpus Builder & Chemical Deglycosylation (`scripts/`):**
  - `deglycosylate.py` (`_classify_sugar_component`, `_find_sugar_rings`, `_fragment_keeping_core`, `deglycosylate_and_deacylate`) + `build_phase0_corpus.py` (`load_wcvp`, `load_lotus`, `worker_degly`, `is_synthetic_entry`).
  - `build_vault_splits.py` + `data_qc.py` (`Gini = 0.849` DOI skew: `Asteraceae = 7,310`, `Fabaceae = 5,398` vs `p50 = 14`).
- **Pure-Go Evaluator (`go_probe/`, `13.05 s`, `engine_sha256: 10b60adb...`):**
  - `methods.go` (`modifiedCosine`, `aglyconeSubSpectrumCosine`, `ScoreB1Taxon`, `ScoreM1PhylogeneticPU`, `ScoreP162TailoringAndCore`, `y0AdductOffset`) & `eval_harness.go` (`EvaluateFoldedV005`, `RunRRKMDiagnostic`, `AssignDevJointFolds`).

**Non-Obvious Traps Exposed:**
1. **`InChIKey-14` Sugar/Acyl Core Leakage:** Without stripping sugar/acyl groups to `aglycone_ik14` before splitting, `3,701` glycoside derivatives share identical core fragments across splits!
2. **Inverse-Propensity Noise (`P-199`) Under Joint Holdout:** Re-weighting `Order` taxon priors by $1/c(e_f)$ amplifies noise from `<= 50`-DOI families (`-0.44%` Top-1) and penalizes ubiquitous plant scaffolds (`Flavonols`, `Triterpenoids`).
3. **`73%` Unglycosylated Pool Dilution:** `5,812 / 7,961` (`73.0%`) authentic plant queries lack sugar/acyl conjugates, giving `P-162` zero leverage on the pooled headline!

---

## 5. Verified Quantitative Results & Audit Ledger

### Phase 0.3 `v0.05` `DEV` Matched-Stratum CV (`7,961` Queries / `1,876` Clusters, `|ΔCE| <= 12`, `5 <= |C| <= 256`)

| Slice (`N` / Clusters) | `B0 ModCos` Top-1 / MRR | `B1 TaxonFreq` Top-1 / MRR | `M1 (P-199)` Top-1 / MRR | `M2 (P-162)` Top-1 / MRR | `M3 (Bundled)` Top-1 / MRR | `M3 - B1` ΔTop-1 `[95% CI]` |
|---|---:|---:|---:|---:|---:|---|
| **Overall** (`7,961` / `1,876`) | `0.1643 / 0.3089` | **`0.1752 / 0.3210`** | `0.1700 / 0.3163` | **`0.1753 / 0.3235`** | `0.1709 / 0.3195` | **`-0.0043`** `[-0.0108, +0.0016]` |
| **Glycosylated / Acylated** (`2,149` / `349`) | `0.1547 / 0.3073` | `0.1570 / 0.3122` | `0.1616 / 0.3157` | `0.1734 / 0.3350` | **`0.1795 / 0.3402`** | **`+0.0224`** `[+0.0100, +0.0353]` (`MRR +0.0280`) |
| **Wild `<= 50` DOIs** (`908` / `130`) | `0.2237 / 0.3547` | `0.2451 / 0.3802` | `0.2407 / 0.3786` | **`0.2473 / 0.3852`** | `0.2440 / 0.3834` | `-0.0011` `[-0.0131, +0.0118]` |
| **Negative `[M-H]-`+** (`1,236` / `513`) | `0.1887 / 0.3416` | `0.2006 / 0.3593` | `0.1980 / 0.3578` | `0.2064 / 0.3652` | **`0.2092 / 0.3662`** | `+0.0087` `[-0.0042, +0.0220]` |
| **Shuffled Null** (`7,961` / `1,876`) | `0.0563 / 0.1728` | `0.0674 / 0.1933` | `0.0675 / 0.1919` | `0.0666 / 0.1926` | `0.0656 / 0.1906` | `-0.0018` |

- **`Aglycone-Core Top-1` on Glycosylated/Acylated (`N = 2,149`):** `B1 = 0.2764` -> `M2 = 0.3125` (`+0.0362`, `[+0.0191, +0.0547]`) -> `M3 = 0.3168` (**`+0.0404`**, `[+0.0229, +0.0592]`).
- **Negative-Mode Glycosides (`n = 663`):** `64.1%` (`425`) `[Y0]-`, `37.1%` (`246`) `[Y0-H].-`.
- **`P-198 RRKM` Multi-CE Diagnostic (`2,118` pairs):** Heavy (`>500 Da`) cross-CE cos `0.5163` vs `0.3465` (`<=300 Da`); $(3N-6)^{0.50}$ raised decay $R^2$ from `0.0476` to `0.0702`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Mortem:** `P-199 / P-92` exposure-debiased PU priors are strictly falsified (`-0.52%` drag), while `P-162` aglycone sub-spectrum matching was diluted by pooling `73%` unglycosylated cores and dragging `-0.52%` `M1` noise.
- **Quarantine `PMhub`:** Leave `pmhub.org.cn` quarantined (`expired SSL` + *NAR* EoC `PMC10767928` + `77%` `CFM-ID`). Preserve the clean open `5,967`-compound **`LOTUS + WCVP + MassSpecGym1.5 + MassBank 2026.11 + GNPS Gold`** atlas (`RICH_RESIDUAL`).
- **Positive Surviving Niche (`P-162` Glycoside/Acyl Aglycone Retrieval + `P-200 Tree-CRC`):** Narrowing strictly to `n_sugars + n_acyls >= 1` (`+4.04% Aglycone-Core Top-1`), adding pseudo-MS3 retrieval against *unmodified aglycone standards* + negative `[Y0-H].-/Y0-` regioisomer features on fresh splits.

---

## 7. Resurrection Conditions & First Steps

Resurrect **not** as `P-199`, but as a **glycoside/acyl-conjugate-only** spinoff:
1. Lock fresh `aglycone_ik14` splits from the untouched `VAL_DEV` (`1,110`) / `VAULT_FINAL` (`1,171`) pool (or external MassBank/GNPS negative-mode flavonoid/triterpene glycoside standards) without touching `DEV` (`3,373`) tuning.
2. Benchmark **pseudo-MS3 `P-162` + `[Y0-H].-/Y0-` + `Tree-CRC`** directly against **`SIRIUS/CSI:FingerID` or `MIST`/`MassSpecGym` pretrained models** (not only `B0 ModCos`).
