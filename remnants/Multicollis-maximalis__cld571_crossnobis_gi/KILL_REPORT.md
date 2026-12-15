# Kill Report (`cld571_crossnobis_gi`)

- **Track ID:** `cld571_crossnobis_gi`
- **Title:** Unbiased Noise-Normalized Perturbation Geometry (`Crossnobis` + `Procrustes–Bures`) for Perturb-seq Complexes & Genetic Interactions
- **Primitive & Dataset:** `P-79` × `replogle_norman_gwps_gi_perturb`
- **Status:** `DROPPED` (Phase 0 Scoop Check Kill — confirmed by O.J.R. on `2026-12-13`)
- **Raw Perturb-seq Data Downloaded:** `0 GB` (killed cleanly before downloading `.h5ad` files)

---

## 1. Kill Anatomy (Why Killed at Phase 0)

1. **Direct Dataset Saturation by Published 2024–2026 Incumbents:**
   - **Celik et al. (*PLOS Comput. Biol.* 2024, `10.1371/journal.pcbi.1012463`, `EFAAR`)** already applies control-cell `PCA-TVN` + per-batch regularized `CORAL` whitening (`+ 0.5 I`) + cosine similarity directly to **Replogle `K562_gwps`** and benchmarks **`CORUM`** complex recall.
   - **Bendidi et al. (`OCCAM`, Nov 2026, `arXiv:2611.21959`)** runs the same `EFAAR` `PCA-TVN` + `CORAL` + cosine pipeline directly on **Replogle `RPE1`**, where simple `PCA+TVN` already achieves **`44.67%`** gene-relationship recall vs **`46.15%`** for 90M-parameter `OCCAM` (`10.31%` random)—leaving only a ~1.5-point ceiling gap.
   - **Peidli et al. (*Nat. Methods* 2024, `10.1038/s41592-023-02144-y`, `scPerturb`)** already applied `E-distance` to Replogle `K562_essential`, `K562_gwps`, `RPE1`, and `Norman 2019` (and explicitly documented V-statistic inflation at small `n`), while **Raju (Apr 2026, `arXiv:2604.16642`, `Shesha`)** benchmarked unary coherence `S_p` and Mahalanobis magnitude `M_p` across both screens.
2. **Pre-Download Algebraic & Experimental-Design Headwinds:**
   - **Null-vs-null distance inversion for `CORUM`:** Raw `Crossnobis` distance assigns expected distance `0` to pairs of weak/no-effect perturbations (`b_u ≈ b_v ≈ 0`), whereas true `CORUM` subunits with uneven knockdown strengths (`2μ` vs `μ`) have `||μ||²_{Σ⁻¹} > 0`, misranking null pairs ahead of real complexes.
   - **Disjoint-cell independence:** Perturbations `i != j` occupy disjoint single cells (`E[ε_i^T ε_j] = 0`), so cross-partitioning `Crossnobis` inner products does not remove `2 tr(Σ)` sampling bias over `EFAAR` in-sample cosine—leaving only analytic Ledoit–Wolf vs `EFAAR` `+0.5 I` and cross-lane batch drift. Meanwhile, debiased cosine normalization blows up in low-SNR regimes (`~65%` of perturbations per `Wang et al. 2026`).
   - **1-construct-per-gene Replogle design:** Replogle `K562_essential` and `RPE1` largely use a single dual-sgRNA construct per gene (`Raju 2026` confirms only `n = 104` genes have `>1` independent guide), preventing genome-wide cross-guide splitting (`Huang Oct 2026`, `arXiv:2610.32962`), so splits can only cross 10x lanes (`gem_group`).
   - **Shared coordinate identity (`K562 ↔ RPE1`):** Unlike neuroimaging (where subjects lack neuron-to-neuron correspondence), `K562` and `RPE1` share identical named gene coordinates, creating a strong `Q = I` / ridge identity comparator against `Procrustes–Bures`.
3. **Verified Live Data Footprint (Logged for Atlas Provenance):**
   - Figshare+ `20022944` holds SRA/GEO manifests only (`< 1 MB`); dense single-cell `.h5ad` files live on Figshare+ `20029387` (`8.70–65.83 GB`); sparse `scPerturb` `.h5ad` files on Zenodo `13350497` (`K562_essential` `1.547 GB`, `rpe1` `1.237 GB`, `Norman` `0.699 GB`, total `3.483 GB`) are live (`HTTP 206`) and preserve `guide_id` & `batch`.

---

## 2. Post-Kill Dataset Salvage & Spinoff Reflection

- **Untried `PRIMITIVES_INDEX.tsv` angles checked (pure Phase 0 audit; zero raw/vault files touched):**
  1. **`P-49` (`ROF-TLS` — Regularized Total-Least-Squares Optimal Fingerprinting) on `Norman 2019` GI:** Norman's additive genetic-interaction fit (`Δ_AB = c_1 Δ_A + c_2 Δ_B`) regresses on noisy single-perturbation estimates `(Δ̂_A, Δ̂_B)`, exposing it to errors-in-variables attenuation bias at small `n` that can manufacture spurious buffering/synergy. Control-whitened `ROF-TLS` addresses this directly, though `Norman 2019` has only `~131` double perturbations (thin standalone sample size unless pooled with newer combinatorial Perturb-seq screens).
  2. **`P-29` (`Lee` Principal-Stratum Selection-Trimming Bounds) on Replogle essential-gene survivorship:** Essential knockdowns lose cells prior to Day 6/8 capture, enriching surviving cells for low-knockdown escapers; pairing Replogle fitness dropout (`γ`) with `Lee` trimming bounds offers partial-identification intervals rather than sharp point estimates.
- **Verdict:** `NO_HIGH_PRIORITY_SPINOFF — Replogle/Norman are heavily saturated for geometric/representation methods (~1.5-point gap from PCA+TVN to 90M-param models); P-79 is far better re-deployed onto an uncrowded Atlas dataset with non-aligned coordinates and true independent replicates.`
