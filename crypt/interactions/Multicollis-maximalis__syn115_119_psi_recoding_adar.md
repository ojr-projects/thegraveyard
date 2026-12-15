# Corpse Interaction Profile — `Multicollis-maximalis__syn115_119_psi_recoding_adar` (`TransCODE` + `REDIportal v3` × `Ψ`)

- **Source Remnant:** [`remnants/Multicollis-maximalis__syn115_119_psi_recoding_adar/TOMB.md`](../../remnants/Multicollis-maximalis__syn115_119_psi_recoding_adar/TOMB.md)
- **Parent Status:** `FLAGGED_FOR_DELETION` (`1.89 MB` track dir / `HEAD 33b29a6`, `FAST_KILL_SUBTRACK` at `v0.05`)

---

## 1. Verified Graveyard Record (`[VERIFIED]`)

- **Core Failure Laws Proved / Sharpened:** [`L03`](../laws/L03_physical_null_decoy_and_mappability_trap.md), [`L04`](../laws/L04_fixed_offset_jitter_and_local_saturation.md), [`L05`](../laws/L05_power_and_effective_n_collapse.md).
- **Exact Findings (`DEV` `2,934` `GENCODE v45` clusters / `72,467` `Ψ` loci; `VAL_DEV`/`VAULT_FINAL` 100% sealed):**
  - **Chemistry Concordance & `DRS_DIRECTRMDB` Collapse (`L03`/`L04`):** Quantitatively audited on `DEV` (`BIDSEQ=845`, `PRAISE=1,088`, `BACS=687`), `DRS_DIRECTRMDB` (`134,834` calls) recovered only **`4.85%` / `5.24%` / `9.75%`** at `0 nt` (`7.34%–10.48%` at `±1 nt` — `POISONED_TRAP`). Valid assays correlated cleanly, with `PRAISE ∩ BACS` jumping from `239` (`r_p=0.868`) at `0 nt` to **`358` (`r_s=0.699, r_p=0.905`)** at `±1 nt`, proving bisulfite poly-U deletion jitter (`L04`).
  - **Arm A (`syn115` Stop/ncORF `Ψ`) Collapse (`L05`):** Only **`1–4` canonical stops**, **`2–3` comprehensive ncORF stops**, and **`0` primary ncORF stops/starts** carry quantitative `Ψ` per chemistry in `DEV`; **`0 / 30` conditioned MH endpoints** (`5-mer + compartment + dist_3p`) pass `FDR <= 0.10` (`FDR = 1.000`). Sole OLS hit (`BIDSEQ is_uorf n=10, FDR=0.045`) fails `PRAISE`/`BACS` (`0.165`/`0.790`), collapses inside `5UTR` (`p=0.152–0.461`) & `CDS` (`0.160–0.704`), and lacks shadow-vault power (`~5` in `VAULT_FINAL`).
  - **Arm B (`syn119` `REDIportal v3` + `RNAfold` `A:Ψ`) Alu-Margin Artifact (`L03`):** Direct duplex `(i:j)` `A:Ψ vs A:U` (`boot_p=0.230–0.571`), `B1`, `B2`, dose `B3`, and `BACS HeLa` same-library `A-to-I` overlap (`0` sites within `±250 nt`) are all null once `TRUB1 GUΨCN <-> 5'-GA` triplet context (`ADAR 16×` slower) is conditioned. The lone `FWER <= 0.05` signal (`BACS B2_pm15 FWER=0.0210`) is an **Alu-edge short-read unique-kmer artifact**: `NON_ALU` density is flat (`1.43–2.67` sites/nt), while `ALU` editing density rises **`10×`** outward into unmappable Alu cores (`0.20 -> 2.08`, `med |d|=141.5 nt`).

---

## 2. Pairwise Interactions & Recombination (`[VERIFIED]` + `[SYNTHESIS — UNTESTED]`)

| Partner Corpse | Shared Mechanism / Complementary Antidote | Tag |
|---|---|---|
| [`syn118_psi_knockrbp_apa`](Multicollis-maximalis__syn118_psi_knockrbp_apa.md) | Twin `Ψ` fast-kill closing the short-read + `DRS_DIRECTRMDB` loop: confirms `DRS_DIRECTRMDB` fails across both Phase-0 (`0.5%`/`6.6%`) and full `DEV` (`4.85%–9.75%`), and reproduces the `GSE201841` -> `GSE212210` `PRAISE` fix. | `[VERIFIED]` |
| [`eccdna_investigation`](eccdna_investigation.md) & [`weft-chimera`](weft-chimera.md) | `syn119`'s short-read unique-kmer Alu-margin gradient mirrors `L03`'s `M50 == 1.0` & Illumina RepeatMasker blind spots: short-read callers pin edges near repetitive dsRNA interiors, fabricating artificial radial anti-correlations unless long reads (`ONT RNA004`) span the repeat core. | `[VERIFIED]` |
| [`weft-microbe`](weft-microbe.md) & [`RiboTriad`](RiboTriad.md) | Salvaged **`433–705` `DEV` `CDS` `Ψ` sites/chemistry** cannot establish ribosome dwelling from static `TransCODE` boundaries alone, but mirror `RiboTriad`'s paired acute-KO Ribo-seq design (`TRUB1`/`PUS7`/`DKC1` KO + `-6..0` conditional binomial `PRIM-20`). | `[SYNTHESIS — UNTESTED]` |
