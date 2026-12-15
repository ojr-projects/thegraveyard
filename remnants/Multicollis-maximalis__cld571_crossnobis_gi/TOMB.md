# TOMB — `Multicollis-maximalis` / `cld571_crossnobis_gi` (`P-79` × `Replogle/Norman` Perturb-seq)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Parent Repository** | `Multicollis-maximalis` (`git@github.com:ojr-projects/Multicollis-maximalis.git`, `HEAD` `d6df403e20e2ae6d40f4399815ccde374fb1dbe2`) |
| **Source Subpath** | `workspaces/cld571_crossnobis_gi/` (`Phase 0`, scoop & algebraic feasibility check) |
| **Kill Date** | `2026-12-13` (confirmed by O.J.R. at Phase 0) |
| **Kill Category** | `PRE_EXEC_KILL` (`DROPPED — Phase 0 Scoop Check Kill`) |
| **Vault / Split Status** | **100% VIRGIN / `0 GB` DOWNLOADED** (killed cleanly prior to touching `.h5ad` files) |
| **Source Footprint** | `17,430` bytes (`~17 KB`) |
| **Remnant Footprint** | `remnants/Multicollis-maximalis__cld571_crossnobis_gi/TOMB.md` + `KILL_REPORT.md` |

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

- **Premise (`P-79` `Crossnobis` + `Procrustes–Bures` on Perturb-seq):** Test noise-normalized `Crossnobis` distance on `CORUM` complex recovery and `Procrustes–Bures` cross-cell-line alignment (`K562 ↔ RPE1`) across genome-scale Perturb-seq (`Replogle 2022`) and combinatorial GI (`Norman 2019`).
- **Phase 0 Gate:** Unbranded 2023–2026 scoop audit + algebraic design check prior to `.h5ad` download.

---

## 3. Datasets, Accessions & Split/Vault Protocol

- **Target Cohorts (`0 GB` downloaded, splits never initiated):**
  - `replogle_norman_gwps_gi_perturb`: Replogle `K562_essential`, `K562_gwps`, `RPE1`, and `Norman 2019`.
  - **Live Footprints Verified (for Atlas provenance):** Figshare+ `20022944` (manifests `<1 MB`), Figshare+ `20029387` (`8.70–65.83 GB` dense `.h5ad`), and Zenodo `13350497` (`scPerturb` sparse `.h5ad`, `HTTP 206`, total `3.483 GB`: `K562_essential 1.547 GB`, `rpe1 1.237 GB`, `Norman 0.699 GB`, preserving `guide_id` & `batch`).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

*(No code executed; pre-download algebraic & experimental-design diagnosis:)*
1. **Null-vs-Null Distance Inversion for `CORUM`:** Raw `Crossnobis` assigns expected distance `0` to pairs of weak/no-effect perturbations (`b_u ≈ b_v ≈ 0`), whereas true `CORUM` complexes with unequal knockdown strengths (`2μ` vs `μ`) have `||μ||²_{Σ⁻¹} > 0`, misranking null pairs *ahead* of real protein complexes!
2. **Disjoint-Cell Independence Eliminates `Crossnobis` Bias Fix:** Perturbations `i != j` sit in disjoint single cells ($E[\varepsilon_i^\top \varepsilon_j] = 0$), so cross-partitioning `Crossnobis` inner products does *not* remove $2\operatorname{tr}(\Sigma)$ variance bias over `EFAAR`'s in-sample cosine—leaving only analytic Ledoit–Wolf vs `EFAAR` `+0.5 I` and lane drift; debiased cosine normalization also explodes in low-SNR genes (`~65%` of perturbations per `Wang et al. 2026`).
3. **1-Construct-Per-Gene Design (`n = 104`):** Replogle `K562_essential` and `RPE1` mostly use a single dual-sgRNA construct per gene (`Raju 2026` notes only `n = 104` genes have `> 1` independent guide), blocking genome-wide cross-guide partitioning (`Huang Oct 2026`, `arXiv:2610.32962`) and limiting splits to 10x lanes (`gem_group`).
4. **Shared `K562 ↔ RPE1` Gene Coordinates (`Q = I`):** Identical named gene axes give `Q = I` / ridge identity as a trivial baseline against `Procrustes–Bures`.

---

## 5. Verified Quantitative Results & Audit Ledger (`Phase 0` Scoop Check)

- **Saturated 2024–2026 Literature:**
  - **`EFAAR` (Celik et al. *PLOS Comput. Biol.* 2024):** Already applies control `PCA-TVN` + per-batch regularized `CORAL` whitening (`+ 0.5 I`) + cosine similarity to Replogle `K562_gwps` and benchmarks **`CORUM`** complex recall.
  - **`OCCAM` (Bendidi et al. Nov 2026, `arXiv:2611.21959`):** Runs the same `EFAAR` pipeline on **`RPE1`**, where simple `PCA+TVN` already hits **`44.67%`** gene-relationship recall vs **`46.15%`** for 90M-param `OCCAM` (`10.31%` random — **`~1.5`-pt ceiling gap**!).
  - **`scPerturb` (Peidli et al. *Nat. Methods* 2024):** Already computed `E-distance` on `K562_essential`, `K562_gwps`, `RPE1`, and `Norman 2019`.
  - **`Shesha` (Raju Apr 2026, `arXiv:2604.16642`):** Already benchmarked unary coherence $S_p$ & Mahalanobis magnitude $M_p$ on both screens.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

- **Post-Kill Spinoff Screening:**
  - `P-49` (`ROF-TLS`) errors-in-variables GI fit on `Norman 2019`: addresses real `(Δ̂_A, Δ̂_B)` attenuation, but `Norman 2019` has only `~131` double perturbations (`thin standalone N`).
  - `P-29` (`Lee` trimming bounds) on Replogle essential-gene capture dropout: partial-identification intervals only.
- **Verdict:** `NO_HIGH_PRIORITY_SPINOFF`. `P-79` should target non-aligned coordinates with true replicates (`cld721` tested that separately and later also fell to `rCCA` / `E-distance`).

---

## 7. Resurrection Conditions & First Steps

Do **not** reopen `P-79` on `Replogle` or `Norman 2019` Perturb-seq (`1.5`-pt headroom + 1-construct limit). Only revisit combinatorial Perturb-seq GI errors-in-variables (`P-49 ROF-TLS`) or survivorship trimming (`P-29`) if pooling multiple newer multi-guide combinatorial Perturb-seq datasets (`>> 131` double perturbations).
