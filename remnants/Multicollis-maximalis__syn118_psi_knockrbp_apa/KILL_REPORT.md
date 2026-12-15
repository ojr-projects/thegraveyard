# Kill Report (`syn118_psi_knockrbp_apa`)

- **Track:** `syn118_psi_knockrbp_apa` — Interventional Pseudouridine ($\Psi$)-Gated Alternative Polyadenylation & Splicing Across `KnockRBP` and `PolyASite 2.0`
- **Lead Brief:** [`docs/triage/avsb_bb_wave3/syn118_psi_knockrbp_apa.md`](../../docs/triage/avsb_bb_wave3/syn118_psi_knockrbp_apa.md)
- **Final Status:** **`DROPPED` (Phase 0 Post-Harvest Field Sense-Check Fast-Kill)**
- **Kill Date:** `2026-12-15` (O.J.R. approved)
- **Vault & Outcome Exposure:** **`0` outcomes touched; `0` vault splits created (`DEV` / `VAL_DEV` / `VAULT_FINAL` never instantiated)**
- **Primitives Built / Counter:** `0` (`NOVEL_METHOD_COUNTER` unchanged)

---

## 1. Kill Anatomy (Why Fast-Killed at Phase 0)

1. **Direct `PUS`-KD Arm Partially Scooped (`D1`) & Cell-Line Disjoint:**
   - **Martinez et al. (*Mol Cell* 2022, `PMC8859966`)** already proved co-transcriptional pre-mRNA $\Psi$ deposition in `3'` UTRs and near splice sites in `HepG2`, `PUS1`/`PUS7`/`RPUSD4`-dependent `AS` and `APA` (e.g., `SRSF6`), and extensive ENCODE `eCLIP` overlap. **Rodell, Martínez et al. (*Cell Genomics* 2026, `PMC13689517`)** mapped `PUS7` motif/structure/cell-type specificity.
   - In cached `psi_human_quant.tsv`, quantitative **`BIDSEQ_QUANT` (`1,580` unique sites)** covers only `A549` (`922`), `HeLa` (`575` WT + `133` shCtrl), and `HEK293T` (`543`) — **`0` sites in `K562` and `0` in `HepG2`**.
   - Conversely, in `KnockRBP`, `HEK293` `PUS7` (`DataSet_464`) has **`0` APA rows** (`28` AS), `HEK293` `TRUB1` (`DataSet_473`/`474`) has **`33` APA rows** (`76` AS), `HeLa` has **`0` `PUS`/`DKC1`/`TRUB`/`RPUSD` KDs**, and all well-powered `PUS` KDs (`PUS1`, `DKC1`, `RPUSD2`: `377`–`1,021` APA rows) are ENCODE **`K562`/`HepG2`** lines lacking `BIDSEQ_QUANT` coverage.
2. **`DRS_DIRECTRMDB` (`directRMDB`) Severe Concordance Collapse (`POISONED_TRAP` Sub-Tier):**
   - Against matched-cell `BIDSEQ_QUANT`, `DRS_DIRECTRMDB` (`134,834` calls) matches only **`5 / 922` (`0.5%`, `10` at `0/+1 nt`)** in `A549` and **`36 / 543` (`6.6%`, `68` at `0/+1 nt`)** in `HEK293/T` (`66` exact / `+50` at `+1` pooled). Using `K562`/`HepG2` `DRS_DIRECTRMDB` (`6,479`/`9,828` calls) injects overwhelming false-positive noise and coordinate shift.
3. **`KnockRBP` Pre-Filtering, Replicate Schemas & Tight `HeLa` Sample Size:**
   - `Yang et al. (*NAR* 2026, PMC12807609)` confirms `KnockRBP` aligned to `GENCODE v47` and exported pre-filtered differential hits only (`|Δ| > 0.1`, `padj < 0.05` where replicated; `19/21`-col schemas are `N=1` unreplicated without `p.adj`), without the non-differential background denominator.
   - The cleanly matched unscooped quantitative arm (`HeLa` `248` replicated RBP KDs × `BIDSEQ_QUANT`) has **`212` WT (`+48` shCtrl) `3'`-UTR sites** (`~53` in a `25%` `VAULT_FINAL`), leaving thin power under `AUDIT 1` Matched-$N$ gates.
4. **`PRAISE` Accession Check:**
   - `GSE201841` cited in the brief is *Arabidopsis* (`at_col0`), not human `PRAISE`; `GSE212210` (`HEK293T`) GEO FTP hosts `2.37 GB` of `.bw` tracks without processed site TSVs, and cannot rescue `0`/`33` APA rows in `KnockRBP` `HEK293` `PUS7`/`TRUB1`.

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Vault Hygiene Disclosure:** **`0%` `DEV` exposure.** No outcome values (`dPDUI`, `dPSI`, `padj`) were analyzed, and no `DEV`/`VAL_DEV`/`VAULT_FINAL` split was instantiated; all cached tables remain unconsumed for any independent future track.
- **On `Ψ × KnockRBP` (`psi_atlas_bidseq_praise_2025` `DRS_DIRECTRMDB`):** `NO_VIABLE_SPINOFF` on `Ψ × KnockRBP` without an independent high-depth quantitative `K562`/`HepG2` $\Psi$ map. The `DRS_DIRECTRMDB` (`Homo_sapiens_DRS.download.txt`) sub-tier in `psi_atlas_bidseq_praise_2025` is flagged as a **`POISONED_TRAP`** (`0.5%`/`6.6%` exact concordance vs `BIDSEQ_QUANT` + `0/+1 nt` shift).
- **On `KnockRBP` (`knockrbp_polyasite2_encode_apa_2025` — `RICH_RESIDUAL`):** `KnockRBP`'s **`709` replicated ENCODE `K562`/`HepG2`** (`369` K562 + `340` HepG2) + **`248` replicated `HeLa`** RBP KDs (`22`/`24`/`25`-col schemas with `p.adj`) remain a clean, high-density interventional APA/AS matrix. Two concrete non-`Ψ` or higher-density spinoff angles (recorded for potential future triage, not auto-launched) are:
  1. **Cross-Cell-Line (`K562 ↔ HepG2`) Direct vs. Indirect `RBP`-Driven APA/AS Conservation:** Pair the `369` `K562` and `340` `HepG2` replicated `KnockRBP` KDs with ENCODE `eCLIP` binding peaks and `PolyASite 2.0` + `GENCODE` expressed-gene background reconstruction to separate direct *cis*-bound cleavage/splicing regulators from indirect transcriptional/stability cascades.
  2. **High-Density Quantitative `m6A` (`GLORI`/`eTAM-seq`) × Replicated `KnockRBP` `K562`/`HepG2`/`HeLa`:** Swap sparse `BID-seq` $\Psi$ (`~1.6k` sites) for `10×`–`50×` denser base-resolution quantitative `m6A` stoichiometry in matched `HEK293T`/`HeLa`/`HepG2`/`K562` lines to test reader/writer-gated PAS and splice-site sensitivity with full Matched-$N$ power.
