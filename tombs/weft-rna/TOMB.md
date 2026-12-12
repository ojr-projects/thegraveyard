# TOMB — `weft-rna` (`WEFT-RNA`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-rna` (`git@github.com:ojr-projects/weft-rna.git`) |
| **Local Path** | `/home/oliver/code/weft-rna` |
| **Compacted `HEAD` SHA** | `4c8ffac4a6184f6227de6636bdccc372eade49f1` (`2026-12-02T19:44:46+00:00`) |
| **Park / Consolidation Date** | `2026-12-02` (folded into `weft-audit` Habitats #1 & #6) |
| **Kill Category** | `PARKED_CONSOLIDATED` (Zero `CP0`/`CP1` code executed, `$0` AWS, zero Stage-2 Rust forks) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNOPENED** (`splits/SPLIT_PROTOCOL.md` unfilled `TBD`) |
| **Source Footprint** | `249,562` bytes (~`244 KB` scaffold only) |
| **Tomb Archive Footprint** | `tombs/weft-rna/TOMB.md` + `PARKED.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise (`docs/BLUEPRINT.md`)
Proposed a model-free single-genome RNA covariation, epitranscriptomic structural-exclusion, and small-molecule splicing-drug auditor orthogonal to MSA tools (`R-scape` 2.0, `CaCoFold-R3D`):
- **Signed 9-df RNA Projection Inside IPF:** Decompose zero-marginal $\tilde\theta_{ab}^{(i,j)}$ into:
  1. `WC` (4-cell) & `WC + GU` (6-cell) signed stem score (`+` = targeting, `-` = exclusion).
  2. **`GU - AC` 1-df Strandedness Proof:** True ssRNA helices obey `G·U`/`U·G > 0` while DNA complements `A·C`/`C·A < 0`; DNA palindromes / paralogs react symmetrically.
  3. **Orthogonal Non-`WC/GU` Residual:** Sheared `G·A`, Hoogsteen, U-turns, drug contacts.
- **Anti-Diagonal `--stem-scan` & `L <= 256 bp`:** Stratified Westfall–Young pooling along helical runs (`±1-nt` bulge), `mmseqs2` 80% cluster deduplication, `{5'UTR, CDS_f0/1/2, 3'UTR, intron} × GC × EJC` stratification.

### Pre-Registered Kill Criteria (`docs/BLUEPRINT.md` §5)
- **K1:** FWER `> 0.05` on CDS-frame/homology-dedup human mRNA nulls (`N = 100..5000`).
- **K2:** Fail `WC+GU` on TRUB1 $\Psi$, NSUN6 $\text{m}^5\text{C}$, or Drosha pri-miRNA (`FWER < 0.01`).
- **K3 (`RNAfold` Triviality):** Zero `WEFT`-specific hits beyond `RNAfold p_unpaired + 5-mer PWM`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Hairpin Oracles:** Kim 2021 Drosha pri-miRNA (`1,881`), BID-seq/PRAISE TRUB1 $\Psi$, UBS-seq NSUN6 $\text{m}^5\text{C}$.
- **Epitranscriptomics & DRS:** GLORI vs eTAM-seq v1/v2 `m6A` (`METTL3-KO`), Dorado `RNA004` native vs IVT, `REDIportal v3.0` (`NONREP` vs `ALU`).
- **Flagship Drug Benchmark:** **Ishigami, Kinney & Krainer 2024** (*Nat Commun*) risdiplam vs branaplam 5'SS MPSA (`N = 32,768`, 0 jitter).
- **Structure Auditing:** `Ribonanza` (`>2M` DMS & 2A3 SHAPE) vs `RNAfold`, `RibonanzaNet`, `RiNALMo`.

---

## 4. Decompression Blueprint & Empirical Pre-Undermining

Scaffold only (`0` code run in `weft-rna`):
`weft-microbe` (`2026-12-02`) empirically undercut three of four pillars before `CP0`:
1. Fixed-offset `4^2` hairpins failed on *E. coli* `Rend-seq` terminators (`N = 1,348`, `p_adj = 0.0859`), whereas TRUB1/NSUN6/Drosha have *even smaller* `DEV` `N ~ 150–600`.
2. `RNAfold` MFE residual auditing scored negative held-out `ΔR² = -0.01508` on bacterial terminators (`3C`).
3. Dorado RNA/DNA basecaller residuals (`1B`) were dominated by log-additive G-content composition drift (`R² = 0.457`).
*(Note: Even when `07_weft_radon` later softened the fixed-offset geometry via `LOO-Radon`, `RNAfold` + 6-mer regex still matched/beat every `RNAfold`-blind target, confirming K3!)*

---

## 5. Verified Quantitative Results & Audit Ledger

- **Execution Record:** `0` `CP0`/`CP1` scripts written or executed; `0` held-out splits materialized.
- **Migrated Benchmarks (`PARKED.md`):**
  - **Ishigami/Kinney 2024 risdiplam vs branaplam (`N = 32,768`)** + Wong 2018 5'SS folded into **`weft-audit` / `weft-scalefree`** (`F3` passed `VAL_DEV` & `VAULT_FINAL` on calibration).
  - **`RNAfold` vs `RibonanzaNet`/`RiNALMo`** folded into **`weft-audit` Habitat #6**.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Cause:** Non-homologous endogenous RNA hairpins either jitter beyond `0-bp` offset (`L04`), starve at small `N`, or are already saturated by `RNAfold` + short k-mers (K3 triggered conceptually by `weft-microbe` + later empirically by `07_weft_radon`).
- **Salvage:** Signed orthogonal `9-df` projection (`WC+GU`, `GU-vs-AC`, `Non-WC/GU`) + `mmseqs2` `80%` paralog clustering + `{5'UTR, CDS_f0/1/2, 3'UTR, intron}` stratification + **synthetic MPRA splicing-modifier `dd`** (zero-jitter, zero-paralogy).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen for generic fixed-offset endogenous RNA hairpin scans or `Dorado` homopolymer quirks. Reopen **only** for (a) synthetic `N >= 10k` zero-jitter splicing-drug MPRAs (risdiplam vs branaplam `dd` once differential floor nulls from `07_twinpeaks` are included), or (b) non-canonical / tertiary RNA covariation paired with `S05` purity stratification and `K3` (`RNAfold + k-mer`) residual gating.
