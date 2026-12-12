# TOMB — `weft-hillclimb` / `07_weft_radon` (`WEFT-Radon`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `weft-hillclimb` (`git@github.com:ojr-projects/weft-hillclimb.git`, `HEAD` `a886e646ad5eb59778b1853a74384a9b490afa80`) |
| **Source Subpath** | `workspaces/07_weft_radon/` (`v0.3`, audited at frozen `d6e856b`) |
| **Kill / Drop Date** | `2026-12-05` (following Claude Fable `AUDIT 1` Pass 1 `NO-GO`, steers `T07-S1..S14`) |
| **Kill Category** | `FAST_KILL_SUBTRACK` (`RNAfold`-blind Go/No-Go falsified on `DEV`) |
| **Vault / Split Status** | **`VAL_DEV` & `VAULT_FINAL` = 100% SEALED** across all 4 pillars (zero holdout spent; aligned with `weft-microbe` *B. subtilis* `mod 5 ∈ {3,4}` and *C. vibrioides*/*V. natriegens* seals) |
| **Source Footprint** | `640,102` bytes (~625 KB) |
| **Remnant Footprint** | `remnants/weft-hillclimb__07_weft_radon/TOMB.md` + `KILL_REPORT.md` (~16 KB) |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Premise
Rescue variable-register RNA secondary/tertiary contacts (`weft-microbe` Gate 3A hairpins, `ΔnusA`, viral PRF pseudoknots, Drosha hairpins) via **Centered Leave-One-Rung-Out (LOO) Boltzmann Radon-Amari** (`markov_buf = 3`, bulge blur $\Delta c \in \{-1, 0, +1\}$) combined with `WEFT-Skeleton` (`01_weft_skeleton`) $4^3$ Pythagorean CMI triads — **strictly requiring** at least one `RNAfold`-blind biological signal (`tracks/07_weft_radon.md` §3).

### Formal Mathematical Operators (`radon_v01_gate.py`, `radon_v03_engine.py`)
1. **Exact GC- & Palindrome-Invariant $H_2$ Contrasts ($4 \times 4$):**
   - `C_WC_INV`: `CG=+1, GC=+1, CC=-1, GG=-1, AU=+1, UA=+1, AA=-1, UU=-1` (zero mean for ANY GC fraction $g$).
   - `C_GU_AC_PURE`: `GU=+1, UG=+1, AC=-1, CA=-1` (`E = 0` for any GC AND `0` identically on symmetric dsDNA palindromes).
   - `C_GA_CU`: `GA=+1, AG=+1, CU=-1, UC=-1` (sheared non-canonical `G·A`; zero under RC symmetry).
   - `C_CG_ORIENT`: `CG=+1, GC=-1` (oriented apical closure).
2. **LOO-Boltzmann Anti-Diagonal Alignment:** Scores anti-diagonal registers $c = i + j$ across stem separations $s = j - i$, excluding all rungs within `±markov_buf` (`=3` nt) of target $(i, j)$ so target pair does not bias its own alignment weight, with bulge blur $\Delta c \in \{-1, 0, +1\}$.
3. **Cohort Amari $H_2$ Influence Function (`score_cohort_amari_contrast_pair`):**
   $$\nabla = C_4 - \frac{C_4 c}{T} - \frac{r C_4}{T} + \frac{r^\top C_4 c}{T^2}, \qquad \text{IF}_n = (P_n - M) \cdot \nabla$$
4. **Contiguous 3'-Suffix Poly-U Mask (`mask_polyu_3prime_suffix`):** Walks inward from 3' end while cohort U-fraction `> 0.45` (`max_gap = 1`) instead of clipping at an isolated interior U.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Pillar A (`Rend-seq`, `GEO GSE95211`):** `DEV` = *E. coli* `GSM2500131` (`N = 1,348`); `VAL_DEV` = *B. subtilis* `GSM2500127` (`mod 5 ∈ {0,1,2}`); `VAULT_FINAL` = *C. vibrioides* / *V. natriegens* (sealed). *(Note `T07-S7`: zero *E. coli* `VAL_DEV` existed, and Pillar A `VAL_DEV` overlapped Pillar B `DEV`.)*
- **Pillar B (`WT vs ΔnusA`, `GSE67058`/`GSE154522`):** *B. subtilis* `100-kb` blocks + `5-kb` buffers (`mod 5 ∈ {0,1}` `DEV` `N=546`, `{2}` `VAL_DEV`, `{3,4}` `VAULT_FINAL`).
- **Pillar C (`Mikl 2020` PRF, `GSE145684`):** Hash by viral/cellular locus `cluster_id` (`h < 50` `DEV`).
- **Pillar D (`miRBase v22`):** Hash by miRNA gene-family root (`h < 50` `DEV`).

---

## 4. Decompression Blueprint & Critical Non-Obvious Traps

1. **TRAP 1 — Partial-Alignment Mixture Mirage (`T07-S1`, `T07-S3`):** When an aligner aligns only `45–51%` of sequences (vs `37.5%` chance), the resulting cohort contingency table is a **mixture of a registered stem and a misregistered background**. A mixture of two *pairwise-only* laws is **not** pairwise log-linear ($D_3 > 0$), producing **`12–73%` (`5–29/40`) false rejections** in `D_3` + `WEFT-Secant` IUT! Independent positional loop biases (`L1` 45% G, `L4` 45% A) create a fake $H_2$ residual $\pi(1-\pi)(g-u)(a-u)^\top \neq 0$ (`s=3 ga_cell mean z = +2.33`, `31/40 > 1.645`).
2. **TRAP 2 — Base-Sharing Softmax-Normalizer Offset (`T07-S6`):** Competitor rungs on other anti-diagonals `c'` inside the softmax denominator $Z$ can share base `i` or `j` with the target rung `(i, j)`, inducing a $\sqrt{N}$ negative bias on `z_wc` (`-0.41` at `N=1,348`, `-1.06` at `N=6,400`, `-1.40` on `N3`). Two-sided tests must exclude base-sharing rungs from the denominator as well as the numerator.
3. **TRAP 3 — `GU-vs-AC` Antisense Identity (`T07-S8`):** The antisense sign flip (`-2.64`) is an algebraic identity of reverse-complementing `C_WC_INV`, not an independent control.

---

## 5. Verified Quantitative Results & Audit Ledger

- **Conservative WC Hairpin Rescue (Works, NOT `RNAfold`-Blind):** `LOO-Radon` rescued *E. coli* `Rend-seq` (`z_wc = +18.95`, `p = 2.32e-80`; `z_wcgu = +18.95+` vs linear Op A `4.45`) and *B. subtilis* (`z_wc = +16.24`, `p = 1.38e-59`), with `BG ≈ 0`.
- **Falsification of Every `RNAfold`-Blind Target:**
  1. *E. coli* `cUUCGg` / `s=3` tetraloops: 6-mer regex `CU[ACGU]CGG` gets `FG 91/1,348 vs BG 28/1,348` (`p = 2.7e-9`, `High-TE 59/529 vs Low-TE 20/580`, `p = 5.5e-7`); 10-line perfect stem (`G²_D3 = 47.7–82.7`) and `RNAfold`-MFE (`50.2–66.4`) match/beat `LOO-Radon` (`46.56–75.86`).
  2. *B. subtilis* `GU-vs-AC` strandedness: `z = +2.64 (p=0.00412)` at `s=4..24` collapsed to **`+0.95 (p=0.172)`** at `s=3..19` (*E. coli* `+0.45 / +0.87`).
  3. `Mikl 2020` PRF pseudoknots: `N_eff ≈ 1` per viral backbone; Pass-2 `S2_energy` `ΔR²` positive on `3/8` backbones, negative on `5/8` (`-0.0265` to `+0.0538`).
  4. *B. subtilis* `WT vs ΔnusA` `dd`: `LOO-Radon` added **`ΔR² = -0.0113`** (`0.0618 -> 0.0505`) below `RNAfold MFE + U-tract`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Root Cause:** Canonical hairpins and `cUUCGg` tetraloops are already saturated by `RNAfold` + 6-mer regexes, while variable-register `Mikl` PRF and `ΔnusA` lacked power/signal.
- **High-Value Salvage:** `T07-S1/S3` **Partial-Alignment Mixture Mirage** proof + `T07-S6` base-sharing normalizer fix + `mask_polyu_3prime_suffix` + exact Amari $H_2$ influence function (`radon_v03_engine.py`).

---

## 7. Resurrection Conditions & First Steps

Reopen **only if** testing `RNAfold`-blind **non-canonical / tertiary RNA motifs** in large unaligned/high-$N$ cohorts with **purity-matched stratification** (`weft-qec` fixed-width bins applied to alignment confidence $p_{\text{aln}}$, neutralizing `T07-S1/S3`) AND denominator exclusion of base-sharing rungs (`T07-S6`). See [`crypt/syntheses/S05_purity_stratified_radon_rna_contacts.md`](../../crypt/syntheses/S05_purity_stratified_radon_rna_contacts.md).
