# TOMB — `weft-ribo` (`WEFT-Ribo`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `weft-ribo` (`git@github.com:ojr-projects/weft-ribo.git`) |
| **Local Path** | `/home/oliver/code/weft-ribo` |
| **Compacted `HEAD` SHA** | `310ede800043a081ae3284d608af9e8e9e8b800f` (`2026-12-02T19:44:48+00:00`) |
| **Park / Consolidation Date** | `2026-12-02` (folded into `weft-audit` Habitat #6; superseded operationally by `weft-hillclimb/05_weft_ribo` → `RiboTriad`) |
| **Kill Category** | `PARKED_CONSOLIDATED` (Zero `CP0`/`CP1` code executed, `$0` AWS, zero Stage-2 Rust forks) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED UNOPENED** (`splits/SPLIT_PROTOCOL.md` unfilled `TBD`) |
| **Source Footprint** | `250,091` bytes (~`244 KB` scaffold only) |
| **Tomb Archive Footprint** | `tombs/weft-ribo/TOMB.md` + `PARKED.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise (`docs/BLUEPRINT.md`)
Designed a multi-compartment ribosome stalling & disome-collision engine anchored at the A-site codon (`[-12..0]` upstream exit-tunnel codons + `[+4..+36 nt]` downstream mRNA entry-helicase):
- **Mixed-Radix Alphabet Packing:**
  - `Track U1` (6 physicochemical classes: `{P, G, +, -, S, H}`): `36` cells (`25 df`, $k=2$) / `216` cells (`125 df`, $k=3$).
  - `Track U2` (exact 20-AA): `400` cells ($k=2$ only).
  - `Track U3` (**Orthogonal Amari AA-vs-Synonymous Split**):
    $$\operatorname{KL}_{\text{codon}}(c_1, c_2) = \operatorname{KL}_{\text{AA}}(c_1, c_2) + \operatorname{KL}_{\text{syn}\mid\text{AA}}(c_1, c_2)$$
  - `Cross-Domain Bridge`: `6 × 16 = 96` cells (`45 df`) coupling upstream peptide class to downstream RNA base pairs.
- **Artifact Guillotine & Null:** Stratify by footprint length (`27–30 nt`, `21 vs 28 nt`) to flag read-end ligation artifacts shifting by $\Delta L$, plus circular-shift / block permutations within `(A-site × expression_bin)` to suppress 10-codon disome queueing ACF.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Drug/KO `dd` Oracles:** *E. coli* Cam/Lzd (`GSE86536`), Ery/Tel (`GSE61619`), $\Delta efp$ (`GSE64488`); *S. cerevisiae* flash-frozen no-CHX (`GSE75897`), eIF5A-KO (`GSE89704`), 21-vs-28 nt (`GSE115162`); yeast/human disomes (`GSE145723`, `GSE158572`, `GSE141918/9`); Mikl 2020 PRF MPRA (`GSE145684`); PF-06446846 boundary (`GSE94454`).
- **Planned Splits:** Single-axis paralog-clustered (`>= 70%` AA identity grouped) `40% DEV / 30% VAL_DEV / 30% VAULT_FINAL`.

---

## 4. Decompression Blueprint & Failure Diagnosis

Scaffold only (zero code executed in `weft-ribo`):
1. **Why Parked (`PARKED.md`, `2026-12-02`):** Following `weft-microbe` (`3A/3B`):
   - Downstream entry-helicase hairpins (`+12..+35 nt`) carry `±2–5 nt` distance jitter (`weft-microbe` Gate `3A` fixed-offset failure).
   - Within-transcript ribosome queueing ACF triggers the exact spatial effective-$N$ collapse seen in `weft-microbe` `3B` (`N_dev = 201`).
   - High overlap with `choros` (2024 NB GLM), `iXnos`, `RiboMIMO`, and `Riboformer` (*Nat Commun* 2024).

---

## 5. Verified Quantitative Results & Lineage Resolution

- **Execution Record in `weft-ribo`:** `0` scripts run; `0` vaults opened.
- **Downstream Lineage (`weft-hillclimb/05_weft_ribo` → `RiboTriad`):** The viable upstream exit-tunnel/PTC core *was* actually built and promoted into active repo `/home/oliver/code/RiboTriad` (`AUDIT 3` passed `30/30` primary on `VAULT_FINAL` using `Dense21 + Tri2_min1` at codons `-6..0`, explicitly abandoning `+12..+36 nt` downstream scanning per `weft-hillclimb/TRIAGE.md`!).
- Meanwhile, `choros` / `iXnos` / `Riboformer` residual auditing was routed into `weft-audit` Habitat #6 (`tombs/weft-audit`).

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Confirmed Lesson:** Downstream `+12..+36 nt` entry-helicase hairpin scanning was dead on arrival due to `L04` jitter + `RNAfold` saturation, whereas anchoring strictly to the rigid PTC/exit tunnel (`-6..0` codons) succeeded in `RiboTriad`.
- **Salvage:** Mixed-radix `6`-class vs `20`-AA `Track U3` Amari Pythagorean decomposition ($\operatorname{KL}_{\text{AA}} + \operatorname{KL}_{\text{syn}\mid\text{AA}}$) and the `27/28/29/30 nt` read-length-shift **Artifact Guillotine** remain cleanly preserved designs.

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen `/home/oliver/code/weft-ribo`; active ribosome work lives in `RiboTriad` (and `weft-audit` tombs cover neural residual auditing). Only revisit the mixed-radix **Antibiotic `dd` Atlas** (`GSE86536` / `GSE61619` / `GSE64488` / `GSE89704`) inside `RiboTriad` or a targeted antibiotic-mechanism module using `>= 70%` paralog-clustered splits and `21-vs-28 nt` read-length controls.
