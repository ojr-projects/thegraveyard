# TOMB — `weft-hillclimb` / `09_weft_snapback` (`WEFT-Snapback`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `weft-hillclimb` (`git@github.com:ojr-projects/weft-hillclimb.git`, `HEAD` `a886e646ad5eb59778b1853a74384a9b490afa80`) |
| **Source Subpath** | `workspaces/tier2_lab/09_weft_snapback/` + `tracks/09_weft_snapback.md` |
| **Kill / Drop Date** | `2026-12-05` (Pre-Execution Hard Drop following independent review `b2ccc402`) |
| **Kill Category** | `PRE_EXEC_KILL` (Climbability `2.5 / 10`, Standalone Upside `2.0 / 10`; `0` lines of track code executed) |
| **Vault / Split Status** | `eccdna_investigation` & `weft-phase` vaults completely untouched |
| **Source Footprint** | `1,800` bytes (`DROPPED.md`) + `tracks/09_weft_snapback.md` |
| **Remnant Footprint** | `remnants/weft-hillclimb__09_weft_snapback/TOMB.md` + `DROPPED.md` (~6 KB) |

---

## 2. Scientific Premise & Formal Math

Proposed applying `07_weft_radon`'s ssDNA-adapted LOO-Boltzmann anti-diagonal Radon-Amari (`C_WC_INV` + `C_GU_AC_PURE` on `G·T` vs `A·C`) to anchored DNA breakend flanks (`±100 bp`) to detect imperfect, bulged, or short-`INSSEQ` Polθ snap-back fold-back hairpins invisible to exact/1-mm `TINS` substring search (`eccdna_investigation`).

---

## 3. Datasets & Vault Scope

Intended for `DEV`-only `svCapture` (`POLQ`-WT vs `POLQ`-KO) and `PCAWG` `SBS2 vs SBS13` ssDNA hairpins (`0` data touched).

---

## 4. Decompression Blueprint & Mathematical Catch-22

Three fatal algebraic/SNR barriers proved pre-execution that the design is unviable as a 2D Radon track:
1. **`markov_buf = 3` Blinds Polθ Stems (`2–6 bp`):** Real Polθ snap-back priming stems are `m = 2–4 bp` (at most `5–6 bp`). With `markov_buf = 3`, mean helper rungs equal **`0.00`** for `m <= 3` and **`0.50`** for `m = 4`. At `p = 2–5%` residual prevalence across `±60 bp` ($K_c = 60–120$ anti-diagonals), LOO-Radon yields `Z = 0.00–0.34` (`Z <= 0.15` for `6 bp + 2 mm + bulge` even at `N = 20,000/arm`), while random `100 bp` flanks already contain `66.8` exact `3-bp`, `16.0` exact `4-bp`, and `140.7` `6-bp <= 2-mm` hairpins!
2. **`DNAfold` Owns Long Stems (`>= 8 bp`):** `RNAfold --paramFile=dna_mathews2004.par` dominates any stem long enough to survive `markov_buf = 3`.
3. **Wrong Geometry:** Polθ snap-back priming is **1D-anchored at the 3'-OH (`j ∈ [-3, 0]`)**, not an unanchored 2D search; upstream APOBEC3A hairpins already cancel in `SBS2 vs SBS13` (`G² = 8` in `03_weft_repair`).

---

## 5. Verified Quantitative Results & Audit Ledger

- Independent review `b2ccc402` computed the exact helper-rung and random-flank collision math above; `0` scripts executed; `0` vault access.

---

## 6. Post-Mortem & Salvage Routing

- **Salvage 1 (Polθ imperfect `TINS`):** Route to **1D `j ≈ 0` SD-MMEJ + banded Smith–Waterman** of `INSSEQ` vs `±100 bp` flank (not 2D Radon).
- **Salvage 2 (APOBEC3A `s=3,4` loop closure):** Route to a pinned `c ∈ {-2, -3}` diagnostic on `SBS2+13 vs matched TCW`.

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen as a 2D unanchored Radon scan. Only revive the **1D 3'-OH-anchored banded Smith–Waterman kernel** inside long-read/assembly-exact `POLQ` repair callers (`S02`).
