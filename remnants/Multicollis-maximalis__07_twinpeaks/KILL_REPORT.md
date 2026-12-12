# Kill Report (`KILL_REPORT.md`) — `07_twinpeaks` (`ABSORPTION_TWINPEAKS`)

> **Verdict:** **`DROPPED` (Post-`AUDIT 1` Clean Fast-Kill — Falsified on `Pool A DEV` Across Both Single-Trait Interpolation/Demixing & Multi-Env/Extrapolation Follow-Ups)**
> **Date:** `2026-12-10`
> **Held-Out Vault Status:** **`100% SEALED UNTOUCHED`** (Pool B `VAL_DEV` [`CR6261`, `FAS` exon 6, *Azoarcus*] and `VAULT_FINAL` [`GRB2-SH3`, `PSD95-PDZ3`, `GB1`, `TrpB`, *Yeast tRNA*] were never downloaded, parsed, or inspected; `src/twinpeaks/eval_harness.py` remains SHA256-locked at `441687e99dc12406785d9cfca3ce1bb3ced31237e65e9b3931f7896bfdf581c2` and `EVAL_HARNESS.sha256` verifies `OK`).
> **Internal & External Audit Status:** External Claude Fable `AUDIT 1` Pass 1 (`a63a247`: `7 [BLOCKING]`, `4 [WORDING]`, not cleared); follow-up pure-Go dual-falsification probe (`351c01c`, `16.21 min`) audited clean by independent reviewer `ca577b75` (gradients `<= 7.1e-9` FD parity, `0` Pool B reads, `0` leaks).

---

## 1. Summary of Arc (`v0.1` -> `AUDIT 1` -> Pure-Go Dual Probe)

1. **`v0.1`–`v0.3` (`38c61e8`, `9ce9e92`, `832b813`):** Built C-kernel Tobit Rank-2 models (`MonoRank2-MLP-HardOrtho`, `MonoRank2-Sill-HardOrtho`, `Rank2-BoltzmannLSE-Gauge`) plugging the Jordan $S_1 S_2 S_3$ decomposition loophole, calibrated against replicate noise, cleared `18/18` Rank-2 wins over Rank-1, and passed `73/75 (97.3%)` internal shadow-vault checks inside Pool A `DEV`.
2. **`AUDIT 1` External Reality Check (`a63a247`, `docs/audit/AUDIT_LOG.md`):**
   - **`[T07-S1]`/`[T07-S2]`:** On real proteins (`CH65_MA90`, `CR9114_h1`), 1D baselines (`MoCHI-2S`, `Rank1-MLP`) and unconstrained 2D incumbents (`LANTERN-RBF`, `Rank2-MLP-Gauge`) already passed the exact same 3D crystal contact enrichment (`p = 1e-15..2.5e-22`, same `68–96` hit counts) and shrank `[VH65, VH82, VH83]` more than `HardOrtho`.
   - **`[T07-S3]`:** Blind demixing `R^2 = 0.95` on `CR9114` was against `MoCHI-3S` latents fitted to the *same* `H1` phenotype; against *measured* `CR9114_exp`, all Rank-2 models scored `R^2 = 0.11–0.12`.
   - **`[T07-S7]`:** `LANTERN-RBF` beat `MonoRank2-HardOrtho` on `10/10` `CH65_MA90` and `9/10` `CR9114_h1` shadow folds, leaving no real-data utility gap over published incumbents.
3. **Pure-Go Dual-Falsification Probe (`go_probe/`, `results/go_dual_probe.json`, `351c01c`):** Rather than patching a low-upside single-assay story, tested the two strongest non-mutual competitor blindspots in pure Go (`16.21 min` total leg):
   - **Candidate 1 (`Epistasis-dd` + Grassmannian Intersection) — `FAIL`:** On `Omicron_exp`, single-trait `S309` Rank-2 (`0.3743`) beat `Grassmann_Shared1D` (`0.0191`) and `JointMultiEnv_Full3D` (`0.0842`); on `CH65 (MA90+SI06 -> G189E)`, plain `Source_Linear2D` (`0.327–0.368`) beat `Grassmann`/`MoCHI3S`/`JointMultiEnv`; and on the asymmetric-floor null (`CR9114 H1` 2.6% vs 89%-censored `H1`), `Epistasis_dd_JointG7b` still triggered **`51` BH false positives** (`17` on matched uncensored rows) because real non-Rank-2 couplings attenuate inside Tobit score residuals and alter curved fits.
   - **Candidate 2 (`GSL-Manifold` $d \le 3 \to d \ge 5$ & `sparse N = 500` Extrapolation) — `FAIL`:** Won only **`1 / 7`** $d \le 3 \to d \ge 5$ tasks (`CR9114_h1_from0`: `0.7545` vs `LANTERN_LinearMean 0.7028`), losing/tying `6 / 7` against `Jenga_AnisoGP` / `VCRegression_GP` / `LinearTobit` / `LANTERN_LinearMean`; on `sparse N = 500`, site-anisotropic **`Jenga_AnisoGP` swept `5 / 5`** (`R^2 = 0.8604–0.9814` across `7,692–65,030` unseen variants).

---

## 2. Root-Cause Scientific & Governance Takeaways

1. **Biological/Modeling Ceiling in Combinatorial DMS Landscapes:** Between Lehner's `MoCHI` (multi-assay thermodynamics + sparse `k=2`), McCandlish/Zhou/Petti's `VCRegression` & anisotropic product GPs (`Jenga`), and Tonner's `LANTERN`, interpolation, `N=500` sparse reconstruction, $d \le 3 \to d \ge 5$ extrapolation, and 3D contact localization are already saturated on Pool A `DEV`. Furthermore, real proteins contain $m \approx 70 \gg r = 2$ compact 3D motifs, so low-rank manifolds cannot erase all real contacts via Jordan parity absorption the way they erase 1 isolated triad in synthetic Oracle 4.
2. **Banked Artifacts:**
   - **Primitive `P-01`** remains logged in [`docs/triage/PRIMITIVES_REGISTRY.md`](../../docs/triage/PRIMITIVES_REGISTRY.md) (`1/5`), with the formal multi-triad parity-absorption capacity bound earmarked for packaging alongside `17_weft_mirages` (`Theorem G7b`) as a methods note rather than a Tier-1A slot.
3. **Go-First Governance Breakthrough (`v2.2`):** Writing the `go_probe` leg natively in pure Go (`go1.24.3`, zero external dependencies) ran `15+` aligned datasets, `8` model families, exact Cholesky GPs, and `2,000` PDB site-label permutations in **`16.21 min` total** (`399.9 s` binary compute) vs. `137–264 min` in `v0.1–v0.3` Python/C legs (`8.5×–16.3×` speedup), directly motivating the repo-wide **Governance v2.2 Go-First Native Velocity Rule**.
