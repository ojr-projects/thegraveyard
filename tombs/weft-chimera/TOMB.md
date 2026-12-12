# TOMB — `weft-chimera` (`WEFT-Chimera`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-chimera` (`WEFT-Chimera`) |
| **GitHub Remote** | `git@github.com:ojr-projects/weft-chimera.git` |
| **Compacted `HEAD` SHA** | `f80dc4b79b5e628d47f66e1a5eb60b906027b453` (`2026-12-04T09:16:53+00:00`) |
| **Upstream Lineage** | Built on frozen `WEFT v1.0.0` (`/home/oliver/code/WEFT/rust/target/release/weft`, `0` Rust forks) |
| **Kill Date** | `2026-12-01` (final commit `f80dc4b`, `CP1` audited at `7888654` Pass 4) |
| **Kill Category** | `FAST_KILL_CP1` (Stage-1 zero-Rust kill at `CP1`; runner-up pivot `Intasome-WEFT` declined; `$0.00` AWS spend) |
| **Vault / Split Status** | **`VAL_DEV` (`chr11,13,15,17,19,21` + 35% ICGC) & `VAULT_FINAL` (`11` even autosomes + `822` TCGA donors + `100%` Mouse CircleBase V2 + held-out `GSE292750` / `NanoCircle`) = 100% SEALED & UNTOUCHED** (`splits/SHA256SUMS.txt` 5/5 OK) |
| **Open Audit Steers** | Steers `19–24` transparently archived `OPEN` upon kill (`AUDIT_STATE.md`) |
| **Local Source Footprint** | `206,807,641` bytes (~197.2 MB / 199M `du -sh`) |
| **Tomb Archive Footprint** | `tombs/weft-chimera/TOMB.md` + `KILL_REPORT.md` (~18 KB; ~11,500× compression) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Test whether frozen `WEFT v1.0.0` (`discrete` / `factorial` modes) applied across chimeric two-locus breakend/inverted-repeat looms (`L || R`, `L = 24` or `64` bp) recovers:
1. **Non-B DNA geometric signatures (`Gate 1`):** Anti-diagonal Watson–Crick (`E_WC`: `AT, TA, CG, GC`) enrichment in cruciform inverted repeats (`S1-END-seq`) and mirror-symmetric homopurine/homopyrimidine (`E_mirror` / `U_RY_MIRROR`) enrichment in H-DNA triplexes.
2. **Trans-junction HRD repair signatures (`Gate 2A`):** Differential (`dd`) gapped `1–6 bp` interrupted microhomology or `cis` snap-back in `PCAWG` HRD vs. HRP tumors.
3. **eccDNA biogenesis signatures (`Gate 2B`):** Within-study tumor-vs-normal `dd` in short-read eccDNA (`CircleBase V2` / `GSE292750`) replicating across long-read Nanopore (`NanoCircle` / `CReSIL`).

### Formal Math (`pilot/nonb_projector.py`, `WEFT v1.0.0`)
- Double-centers `4×4` log-odds interaction matrix $\Theta$ (`lor_16` from `WEFT v1.0.0`) and decomposes orthogonal Walsh–Hadamard Frobenius energy across `E_RR` (purine/pyrimidine), `E_SS` (strong/weak), `E_KK` (keto/amino), symmetric cross-terms (`E_RS_SYM, E_RK_SYM, E_SK_SYM`), and antisymmetric cross-terms (`E_RS_ANTI, E_RK_ANTI, E_SK_ANTI`).
- Computes signed Non-B template cosines: `U_WC` (`AT, TA, CG, GC`), `U_ID` (`AA, CC, GG, TT` mirror), `U_RY_MIRROR` (`E_RR`), `U_Z_ALT` (`GC, CG, GT, TG, AC, CA`), `U_G4_HOM` (`GG, CC`).
- **Pre-Registered `CP1` Gates:**
  - `Gate 1` (`S1-END-seq`): Recover `E_WC`-dominant cruciform & `E_mirror`-dominant H-DNA anti-diagonals (`FWER < 0.01`), with `RNAfold` blind on mirror subset.
  - `Gate 2A` (`PCAWG` HRD vs HRP): `FWER < 0.01` `trans-(L,R)` gapped `1–6 bp` interrupted MH or `cis` snap-back surviving RepeatMasker + MH-trim + `m`-stratification.
  - `Gate 2B` (`eccDNA`): Within-study tumor-vs-normal `dd` + `>= 50%` sign concordance & `r > 0.70` in long-read `CReSIL`/`NanoCircle`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

### Double-Disjoint 3-Way Split (`splits/SPLIT_PROTOCOL.md`, `SEED = "WEFT-Chimera-CP0-20261201"`)
- **`DEV` (OPEN):** `5` odd autosomes (`chr1, chr3, chr5, chr7, chr9`, ~926 Mb / `32.2%`) × `65%` ICGC-PCAWG donors (`1,185` donors / `1,265` aliquots). Both anchors (`chrom_L`, `chrom_R`) must lie in `DEV`.
- **`VAL_DEV` (OPEN CP1+):** `6` odd autosomes (`chr11, chr13, chr15, chr17, chr19, chr21`, ~540 Mb / `18.8%`) × `35%` ICGC donors (`622` donors / `661` aliquots).
- **`VAULT_FINAL` (SEALED):** `11` even autosomes (`chr2..chr22`, ~1,409 Mb / `49.0%`) × `100%` TCGA-PCAWG donors (`822` donors) + `100%` Mouse `CircleBase V2` (`assign_junction_split` enforces mouse = `VAULT_FINAL` regardless of chrom) + held-out `GSE292750` / `NanoCircle`.
- **SHA256 Manifests (`5/5` intact):** `dev_manifest.json` (`bcc8ae5d...`), `val_dev_manifest.json` (`7cd9c53c...`), `vault_final_manifest.json` (`c42857a4...`), `gse204808_filelist.json` (`8a7cafd5...`), `eccdna_manifest.json` (`f64bf674...`).

### Datasets & Substitutions
- **Gate 1 (`S1-END-seq`, `GSE204808`, `hg19`):** `GM15850` (MSI, ±`(TA)_n`), `KM12` (MSI, ±`(TA)_n`), `GM15851` (non-MSI).
- **Gate 2A (`PCAWG` ICGC):** `final_consensus_passonly.snv_mnv_indel.icgc.public.maf.gz` + `final_consensus_sv_bedpe_passonly.icgc.public.tgz` (`noDRANGER`).
- **Gate 2B (Substituted):** `CircleBase V2` (`circlebasev2.beyondthe.top:580`) throttled `< 8 KB/s`, so `CP1` substituted `GSE292750` (`37` short-read Circle-seq samples: `PCa` vs unrelated male `NC`, `hg38`) + `NanoCircle` sperm (`N = 1,358`).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

### Module Map (`pilot/`)
- `chimera_utils.py` (23 KB): `RepeatMaskerIndex` (UCSC `rmsk.txt.gz` `O(log N)` lookup), `canonicalize_breakpoint_pair`, `map_bedpe_to_oriented_pair`, `assign_junction_split`, `dedup_junctions` (`±32 bp` keyed by `donor_unique_id`), `WEFT v1.0.0` subprocess wrappers.
- `nonb_projector.py` (9.5 KB): `parse_lor16`, `project_theta` (Walsh–Hadamard + Non-B cosines).
- `build_cp0_splits.py`, `run_cp0_null_oracle.py`, `test_cp0_controls.py`, `run_cp1_gate{1_s1endseq,2a_pcawg,2b_eccdna}.py`.

### Critical Non-Obvious Traps (Documented in `AUDIT_STATE.md` & `KILL_REPORT.md`)
1. **BEDPE Orientation & Canonical End-Ordering (`map_bedpe_to_oriented_pair`, Steers 3 & 18):**
   - `DEL=(+,-)`, `DUP=(-,+)`, `h2hINV=(+,+)`, `t2tINV=(-,-)`.
   - Must sort `(chrom, pos, strand)` lexicographically first so swapping end 1 and end 2 gives identical `64-mer` output; for `DUP (-, +)` place downstream `+` as `L` and upstream `-` as `R` (forward head-to-tail join); for other orientations `strand_l = s1`, `strand_r = '-' if s2 == '+' else '+'`.
   - `canonicalize_breakpoint_pair` must explore unrestricted `(k_l, k_r)` up to `max_mh + 1` (rejecting `mh > max_mh` so long homology isn't capped as `m=50`), enforce `require_disjoint_anchors=True` for `L || R` looms, and never apply greedy MH-maximizing shifts on blunt junctions (Steer 22).
2. **`assign_junction_split()` Silent Default Bug (Steer 16):** Must require `dataset` & `donor_id` explicitly; omitting `donor_id` previously defaulted TCGA/mouse junctions to `DEV`! Also check `SPLIT` **before** parsing coordinates (Steer 24) and dedup by `donor_unique_id` (31 donors had aliquots in both `DEV` and `VAL_DEV`, Steer 5).
3. **RepeatMasker & Mappability Absent in Backgrounds (Steers 19–20):** `S1-END-seq` foreground windows overlapped RepeatMasker simple repeats `37–83%` vs `2.3%` in random GC-matched `hg19` — a 1-line distinct-3-mer count gave `AUROC = 0.71–0.97`! And `eccDNA` vs-background lacked `umap k50 == 1.0`.
4. **Saturated Contrast Pass-Gate Illusion (Steer 19):** `GM15850` no-`(TA)_n` flagged `2,016/2,016` pairs, so anti-diagonal pairs had `1.00 vs 1.00` (`0` geometric enrichment over off-anti-diagonal!), `WC_CRUCIFORM` was `6/1,381` (`0.4%`), and Order-1 was significant (`10–49/64` sites).

---

## 5. Verified Quantitative Results & Audit Ledger

- **`CP0` Cleared:** `f7f1a1a` (Pass 3).
- **`CP1` Audited (`7888654`, Pass 4 — Steers 19–24 opened → KILLED):**

| Gate (`DEV` Only) | Measured Outcome | Verdict |
|---|---|---|
| **Gate 1 (`S1-END-seq`, `GSE204808`)** | Saturated (`2,016/2,016`, `1,811/2,016`, `1,381/2,016` pairs); anti-diag vs off-anti-diag: `1.00 vs 1.00`, `0.91 vs 0.90`, `0.59 vs 0.70`; `37–83%` vs `2.3%` RepeatMasker (`distinct-3mer AUROC = 0.71–0.97`); `WC_CRUCIFORM = 6/1,381 (0.4%)`; `GM15851` `24` calls (`0` anti-diag) | **FAIL** (Geometry bar failed, Steer 19) |
| **Gate 2A (`PCAWG` HRD vs HRP)** | Arm 1 (`MAF DEL >= 32 bp`, `L=64`, `630 vs 590`, `113` HRD): `min p_adj = 0.070`, `dd p = 0.67`; Arm 2 (`SV BEDPE noDRANGER`, `426 vs 1,250`, `129` HRD): `min p_adj = 0.299`; Arm 3 (`MAF DEL >= 12 bp`, uncal `L=24`, `2,614 vs 3,137`): `min p_adj = 0.308`. (1D MH length shifted cleanly: `2.10 vs 1.50`, `2.21 vs 1.53`) | **FAIL** (`0` FWER `< 0.01` calls across 13 contrasts) |
| **Gate 2B (`GSE292750` + `NanoCircle`)** | Within-study `PCa vs NC` (`14,196 vs 7,500`): **`0` FWER `< 0.01` calls (`p = 0.90`)**; short-read vs-bg (`31` calls, unmasked `umap`) had **`0/31` pairs `p <= 0.05` in Nanopore** (`r = 0.286`, `24/31` sign over `54%` baseline) | **FAIL** (Steers 20–21) |

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Six Systemic Lessons (Already Fed into Sibling Tracks):** (1) Stage `umap k50 == 1.0` + repeat-matched backgrounds in `CP0`, never `CP1`; (2) always test 1-line `k`-mer complexity baselines before claiming order-2 structure; (3) never write pass gates satisfied vacuously by saturated contrasts (`on-structure vs off-structure` required); (4) compute post-filter `DEV N` & `MDE_80%` in `CP0` (`309k` PCAWG SVs shrank `~100×` to `N = 426–630` after double-disjoint splits + RepeatMasker + dedup); (5) never rescue a null within-study `dd` with vs-background hits; (6) commit every generator script (`eccdna_manifest.json` lacked one, Steer 23).
- **Reusable Assets:** `canonicalize_breakpoint_pair` & `map_bedpe_to_oriented_pair` (`pilot/chimera_utils.py`, later evolved into `eccdna_investigation/src/juncmech/`); `nonb_projector.py` Walsh–Hadamard `4×4` Non-B projection utilities.

---

## 7. Resurrection Conditions & First Steps

### Resurrection Conditions
Reopen **only if** targeting a high-`N` (`>10,000` post-filter `DEV` junctions) assembly-exact WGS SV/indel dataset (e.g., Hartwig `GRIDSS2` instead of PCAWG `BEDPE`/`MAF` or `S1-END-seq` simple repeats) **with** a Non-B/repeat-stratified design that isolates `on-structure vs off-structure` enrichment after `umap k50 == 1.0` + `RepeatMasker` + `3-mer` complexity matching.

### First Steps to Reconstruct
1. Use `eccdna_investigation/src/juncmech/{coords,gapped_mh}.py` (newer, unit-tested successor to `chimera_utils.py`) rather than legacy `BEDPE` parsing.
2. Compute exact `CP0` post-filter `DEV N` and `MDE_80%` before running `WEFT v1.0.0`.
3. Enforce `VAULT_FINAL` seals in `splits/SPLIT_PROTOCOL.md` (currently 100% intact).
