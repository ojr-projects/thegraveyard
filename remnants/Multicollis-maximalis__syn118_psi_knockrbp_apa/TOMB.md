# TOMB — `Multicollis-maximalis` / `syn118_psi_knockrbp_apa` (`Ψ` × `KnockRBP` APA/AS)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `c0efe4c3e29175120b83a67aa73bfce273237d78`) |
| **Source Subpath** | `workspaces/syn118_psi_knockrbp_apa/` (`Phase 0`, Post-Harvest Field Sense-Check & Non-Outcome Schema Audit) |
| **Kill Date** | `2026-12-15` (O.J.R. approved Option A Fast-Kill) |
| **Kill Category** | `PRE_EXEC_KILL` (`DROPPED` at Phase 0) |
| **Vault / Split Status** | **100% VIRGIN / `0` OUTCOMES TOUCHED / `0` VAULT SPLITS CREATED** (`PRIMITIVES_REGISTRY` unchanged) |
| **Source Footprint** | `25,884` bytes (`~25 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__syn118_psi_knockrbp_apa/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise (`syn118_psi_knockrbp_apa`):** Test interventional pseudouridine ($\Psi$)-gated alternative polyadenylation (`APA`, DaPars v2.1 `dPDUI`) and splicing (`AS`, SplAdder v3.1.0 `dPSI`) across `KnockRBP` (*NAR* 2026), `psi_atlas_bidseq_praise_2025` (`BID-seq`, `PRAISE`, `DRS_DIRECTRMDB`), and `PolyASite 2.0`.
- **Phase-0 Audit Gate:** Halt prior to `SPLIT_PROTOCOL.md`, `DATA_QC`, or coding if literature checks or non-outcome cached schema/coordinate concordance audits invalidate the design.

---

## 3. Datasets, Accessions & Split/Vault Protocol

*(Zero outcome columns read; zero vault splits instantiated; all cached tables remain virgin for unrelated tracks:)*
- **`KnockRBP` Human APA/AS (`Yang et al.` *NAR* 2026, `PMC12807609`; `1,453` entries, `1,310` human; `knockrbp_human_apa.tsv.gz` `1,257,122` rows):**
  - Aligned to `GENCODE v47`, spanning 5 schema column widths (`19`: `71,314`, `21`: `741,851`, `22`: `351,224`, `24`: `92,704`, `25`: `29`). **`19`/`21`-col schemas are `N = 1` unreplicated without `P`/`p.adj`**.
  - Pre-filtered exclusively to differential hits (`|Δ| > 0.1`, `padj < 0.05` where replicated), omitting the non-differential background denominator.
  - Replicated (`22/24/25`-col) APA datasets by cell line: `K562 = 369`, `HepG2 = 340`, `HeLa = 248`, `HEK293 = 13`, `HEK293T = 8`, `A549 = 9`.
- **`BIDSEQ_QUANT` (`psi_human_quant.tsv`, `2,173` rows / `1,580` unique sites):** `A549 = 922` (`289` 3'-UTR), `HeLa_WT = 575` (`212` 3'-UTR) + `HeLa_shCtrl = 133` (`48` 3'-UTR), `HEK293T = 543` (`214` 3'-UTR). **`0` sites in `K562`, `0` in `HepG2`.**
- **`DRS_DIRECTRMDB` (`134,834` calls):** `A549 = 67,358`, `HEK293 = 37,209`, `HEK293T = 17,061`, `HepG2 = 9,828`, `K562 = 6,479`.
- **`PRAISE` GEO Accs:** `GSE201841` cited in brief is *Arabidopsis thaliana* (`at_col0`), NOT human! True human `PRAISE` (`GSE212210`, `HEK293T` `WT/PUS1KO/PUS7KO/TRUB1KO`) hosts `2.37 GB` raw/`bw` only (processed TSV paywalled in *Nat Chem Biol* 2023). *(Tavakoli 2023 `PMC9852470` HeLa DRS tables cached.)*

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

*(No code built; 4 non-outcome schema & concordance traps discovered at Phase 0:)*
1. **Severe Cell-Line Disjointness Across `PUS` KDs vs `BIDSEQ_QUANT`:**
   - `HEK293` `PUS7` (`DataSet_464`) has **`0` APA rows** (`28` AS); `HEK293` `TRUB1` (`DataSet_473/474`) has **`33` APA rows**; `HeLa` has **`0`** `PUS`/`DKC1`/`TRUB`/`RPUSD` KDs!
   - All well-powered `PUS` KDs sit in `K562` (`PUS1 1,021`, `DKC1 786`, `RPUSD2 377` APA rows) and `HepG2` (`PUS1 620`, `DKC1 566`, `RPUSD2 559` APA rows) — where **`BIDSEQ_QUANT` has `0` sites**.
2. **`DRS_DIRECTRMDB` (`Homo_sapiens_DRS.download.txt`) = `POISONED_TRAP`:** Against matched `BIDSEQ_QUANT`, `DRS_DIRECTRMDB` matches only **`5 / 922` (`0.5%`, `10` at `0/+1 nt`)** in `A549` and **`36 / 543` (`6.6%`, `68` at `0/+1 nt`)** in `HEK293/T` (`66` exact / `+50` at `+1` pooled). Using `K562`/`HepG2` `DRS_DIRECTRMDB` injects `>93%` noise + `0/+1 nt` offset shift!
3. **`KnockRBP` Missing Background Denominator:** Only differential events (`|Δ| > 0.1`) were exported; testing non-differential vs differential requires reconstructing the expressed-gene background from `GENCODE`/`PolyASite`.
4. **Underpowered `HeLa` Matched Arm:** `HeLa` `248` replicated RBPs × `212` WT (`+48` shCtrl) `3'`-UTR `BID-seq` sites leaves only `~53` sites in a `25%` `VAULT_FINAL`.

---

## 5. Verified Quantitative Results & Audit Ledger (`Phase 0` Literature & Schema Audit)

- **Scooped Direct `PUS`-KD Arm (`D1`):** `Martinez et al.` (*Mol Cell* 2022, `PMC8859966`) already established co-transcriptional pre-mRNA $\Psi$ in `HepG2` `3'` UTRs and splice sites, `PUS1`/`PUS7`/`RPUSD4`-dependent `AS` and `APA` (`SRSF6`), and ENCODE `eCLIP` overlap; `Rodell, Martínez et al.` (*Cell Genomics* 2026, `PMC13689517`) mapped `PUS7` motif/structure/cell-type specificity.
- Exact `KnockRBP` × `BIDSEQ_QUANT` × `DRS_DIRECTRMDB` counts logged in §3–§4 above.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **On `Ψ × KnockRBP`:** `NO_VIABLE_SPINOFF` without high-depth quantitative `K562`/`HepG2` $\Psi$ stoichiometry. `DRS_DIRECTRMDB` permanently flagged as **`POISONED_TRAP`** (`0.5%`/`6.6%` exact concordance vs `BIDSEQ_QUANT`).
- **On `KnockRBP` (`RICH_RESIDUAL`, `0%` vault exposure):** `709` replicated ENCODE `K562`/`HepG2` (`369` + `340`) and `248` replicated `HeLa` RBP KDs (`22/24/25`-col schemas with `p.adj`) remain clean for future non-`Ψ` tracks.

---

## 7. Resurrection Conditions & First Steps

Reopen `KnockRBP` only via one of two redesigned tracks (preserving `0%` prior exposure):
1. **Cross-Line (`K562 ↔ HepG2`) Direct vs Indirect `RBP`-Driven APA/AS:** Pair the `369` `K562` + `340` `HepG2` replicated `KnockRBP` KDs with ENCODE `eCLIP` binding peaks and `PolyASite 2.0` + `GENCODE` expressed-gene background reconstruction.
2. **Quantitative `m6A` (`GLORI`/`eTAM-seq`) × Replicated `KnockRBP`:** Replace sparse `BID-seq` $\Psi$ (`1.6k` sites) with `10×–50×` denser quantitative `m6A` stoichiometry in matched `HEK293T`/`HeLa`/`HepG2`/`K562` lines.
