# Synthesis S02 — Bitset-Unique + Repeat-Stratified Long-Read `POLQ` & Fold-Back Caller (`[SYNTHESIS — UNTESTED]`)

> **Status:** `[SYNTHESIS — UNTESTED]` — Recombines verified kernels from `eccdna_investigation`, `weft-chimera`, `weft-hillclimb__09_weft_snapback`, `weft-audit`, and `weft-hillclimb__triage_graveyard`.

---

## 1. Why Every Single Parent Track Hit a Wall (`[VERIFIED]`)

| Parent Corpse | Verified Failure Mode | Verified Salvage Contributed to `S02` |
|---|---|---|
| [`eccdna_investigation`](../interactions/eccdna_investigation.md) | `68.0%` (`70/103`) `Option B` fold-backs were short-read `cis`-shattering shards (`med 285 bp`); `29/103` `M50==1.0` hits failed uniqueness at `14–20 bp`; `pi_bio_TMEJ` stayed `0.593–0.73` in `POLQ_KO`; `RepeatMasker` dropped Sfeir TA-repeats | **`PRIM-10`**: `28-bit k=14` C-bitset (`32 MB`, `38s`); **`PRIM-11`**: `4`-part `cis`-shard filter; **`TINS`** (`POLQ_KO = 0.000–0.0016`, `ART558 = 0.055–0.060`) |
| [`weft-chimera`](../interactions/weft-chimera.md) | Short-read `S1-END-seq` & unmasked `Nanopore` saturated on `RepeatMasker` / low-3mer polymer tracts (`37–83%`, `distinct-3mer AUROC = 0.71–0.97`) | Separate `RepeatMasker` & `distinct-3mer` **strata** instead of blind filtering |
| [`09_weft_snapback`](../interactions/weft-hillclimb__09_weft_snapback.md) | `2D` unanchored `LOO-Radon` with `markov_buf=3` self-blinds `2–4 bp` `POLQ` snap-back primers (`0.00–0.50` helper rungs) | **`PRIM-09`**: `1D j ≈ 0` `3'-OH`-anchored banded Smith–Waterman of `INSSEQ` vs `±100 bp` flank |
| [`weft-audit`](../interactions/weft-audit.md) | Unprojected local composition contexts leak into breakpoint motif scores | **`PRIM-01`**: `Floor 1A` QR + `[order1, C_12df]` block-centered projector |
| [`weft-hillclimb triage`](../interactions/weft-hillclimb__triage_graveyard.md) | Short-read Illumina `gnomAD` non-B indels are polymerase-stalling artifacts surviving `M50 == 1.0` | Restrict exclusively to **long-read HiFi/ONT** + `POLQ_KO`/`ART558` somatic perturbation |

---

## 2. Recombined Pipeline Architecture (`[SYNTHESIS — UNTESTED]`)

1. **Input Modality (Long-Read Single-Molecule Span):** Use HiFi/ONT single reads spanning full rearrangement + `>= 500 bp` flanking template (killing the short-read `285 bp` `cis`-shard ambiguity of `eccdna_investigation` and Illumina polymerase artifacts of `weft-chimera`).
2. **Fast `k=14` Bitset Uniqueness + Tandem-Repeat *Stratification* (Not Deletion):**
   - Pass every candidate junction & `±50 bp` breakend through the `32 MB` `hg19/GRCh38` `k=14` C-bitset (`PRIM-10`).
   - Route `RepeatMasker` / low `distinct-3mer` loci (such as Sfeir *Nature* 2026 AT/TA cruciform repeats) into an explicit **Tandem-Repeat Stratum** alongside `Unique Non-Repeat` (`Option B`) rather than discarding them into `Artifact`.
3. **Two Orthogonal Repair Signatures Within Each Stratum:**
   - **Imperfect `POLQ` SD-MMEJ (`PRIM-09`):** `1D` `3'-OH`-anchored (`j ∈ [-3, 0]`) banded Smith–Waterman aligning `INSSEQ` (`>= 2 bp`) to sense/antisense `±100 bp` flank (capturing `1–2` mismatch snap-backs missed by exact `TINS`), gated strictly on **`POLQ_KO` / `ART558` abolition**!
   - **Sequence-Context Control (`PRIM-01`):** Evaluate any non-B / fold-back enrichment orthogonalized against `Floor 1A` `[order1, C_12df]` block-centered contexts (`weft-audit`).

---

## 3. Falsification Gate (`[SYNTHESIS — UNTESTED]`)

- **Control 1 (`POLQ` Specificity):** Candidate imperfect snap-back rate must drop **`>= 5×`** in `POLQ_KO` or `ART558` (matching exact `TINS`, unlike `pi_bio_TMEJ` which lingered at `0.593–0.73`).
- **Control 2 (`cis`-Shard Rejection):** Long-read spanning template must verify true head-to-head inverted duplication (`> 2 kb` contiguous span) rather than short `< 1 kb` `cis`-shards.
- **Control 3 (`Floor 1A` Residual):** Fold-back / cruciform enrichment inside the Unique and TA-Repeat strata must remain significant after `C_12df` QR projection and `±1–3 bp` `SNOWMAN`/`Delly` jitter tolerance.
