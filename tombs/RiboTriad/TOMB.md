# TOMB — `RiboTriad` (`WEFT-Ribo` / `05_weft_ribo` → `v1.0`)

---

## 1. Tombstone Metadata & Provenance

| Field | Value |
|---|---|
| **Repository** | `RiboTriad` (`git@github.com:ojr-projects/RiboTriad.git`, `HEAD` `0daa659e7b677b5977a47485a5184f47e5b61157`, `2026-12-14T23:39:26+00:00`) |
| **Upstream Lineage** | Promoted from `weft-hillclimb/workspaces/05_weft_ribo` (`58bd9a4 -> 350e7b1 -> 9174935 -> 9819ec3`; originally spun out from `weft-ribo`) |
| **Commit / Tag Chain** | `350e7b1` (`v0.6`) -> `d65a565` (`v1.0-prereg`, tag `69ca33d6`) -> `3ca8f00` (`AUDIT 4` handoff) -> `e02a9ad` (`AUDIT 4` log) |
| **Kill / Retirement Date** | `2026-12-14` (`CONFIRMATORY_PARKED` post-`AUDIT 4` claim adjudication: `6 [BLOCKING]`, `5 [WORDING]`) |
| **Vault Status** | `DEV` / `VAL_DEV` / `VAULT_FINAL` **SPENT** across `GSE89704` (`v0.6`), `GSE91064` (5PSeq), `GSE115162` (`3-AT`), and `GSE132007` (human `EIF5A`/`DOHH` KO) |
| **Integrity & Tests** | `verify_ribotriad_integrity.py` `142/142 PASS`; `verify_v10_audit4_parity.py` `101/101 PASS`; `unittest` (`tests/`) `10/10 OK` |
| **Untracked Notes Captured** | `manuscript/RiboTriad_manuscript_notes.md` (`109` lines — external manuscript critique & worklist) |
| **Source Footprint** | `1,541,558,486` bytes (`~1.44 GB`) |
| **Tomb Footprint** | `tombs/RiboTriad/TOMB.md` + `KILL_REPORT.md` |

> **CRITICAL WARNING:** **DO NOT CIRCULATE `manuscript/RiboTriad_manuscript.pdf` OR CLAIM CROSS-KINGDOM TRIPEPTIDE CONSERVATION, HUMAN ORDER-3 CONFIRMATION, OR COMPARATOR SUPERIORITY.**

---

## 2. Scientific Premise, Formal Math & Pre-Registered Gates

### Core Conditional-Binomial Log-Ratio Decomposition (`P-21`)
Between-condition ribosome occupancy counts $(k_{\text{treat}, gs}, k_{\text{ctrl}, gs})$ with $n_{\text{tot}, gs} = k_{\text{treat}, gs} + k_{\text{ctrl}, gs}$ cancel gene expression, ORF length, and library depth cleanly under fixed `(gene_id, guide)` intercepts $\alpha_g$:
$$\log \frac{P(\text{treat} \mid g, s)}{P(\text{ctrl} \mid g, s)} = \alpha_{g,\text{guide}} + x_{\text{pos}}(d_{\text{start}}, d_{\text{stop}})^\top \beta_{\text{pos}} + z(x_{gs})^\top \beta,$$
over a 7-codon PTC-proximal window (`-6..0`, A/P/E + nascent peptide) decomposed into orthogonal nested ridge blocks:
1. **`O1`**: positional 20-AA single-residue indicators (`SparseCodonO1Encoder`).
2. **`Dense21` (`all_pairs`)**: all adjacent/non-adjacent positional AA pairs (`SparseAAPairEncoder`, `v0.6` `lambda=200, min=15`).
3. **`Tri2_min1` (`RiboTriad`)**: contiguous tripeptide residuals across `(-3,-2,-1)` and `(-2,-1,0)` (`SparseAATriadEncoder`, `v0.6` `lambda=50, min=1`).
4. **`v1.0` 5-Term Absolute Position Basis (`make_position_basis`, `ridge_pos = 10.0`):**
   $$\phi_1 = e^{-d_{\text{start}}/15},\ \phi_2 = e^{-d_{\text{start}}/60},\ \phi_3 = \frac{\log(1 + d_{\text{start}})}{\log(501)},\ \phi_4 = e^{-d_{\text{stop}}/15},\ \phi_5 = e^{-d_{\text{stop}}/60}.$$
- **`v1.0` Pre-Registered Confirmatory Gates (`splits/V10_EXTERNAL_PREREGISTRATION.md`):**
  - `H_novel_primary`: yeast `eIF5Ad` vs human `EIF5A-/-` & `DOHH-/-` conserved motif Spearman $\rho_S > 0.15$, `p_perm < 0.005` under both unconstrained AND residue-margin-preserving (`10,000` perms), exceeding both `NT_g1 vs NT_g2` and yeast `3-AT` (`2,000`-rep motif bootstrap `CI_lo > 0`).
  - `H_novel_dohh`: human `EIF5A` vs `DOHH` $\rho_S > 0.30$ (`p_perm < 0.001`) beating `NT_g1 vs NT_g2`.
  - Sparsity fallback (`GSE132007`): switch primary human confirmatory model to `all_pairs` (`Order-2`) automatically if `< 500` triads survive `min_tri2_count = 15` OR inner-CV `dLL(ribotriad - all_pairs) <= 0`.

---

## 3. Datasets, Accessions & Split/Vault Protocol

All `4` cohorts had `DEV` / `VAL_DEV` / `VAULT_FINAL` unsealed (`< 50` / `50..74` / `75..99` deterministic SHA256 split by paralog family):
1. **`GSE89704` (Schuller et al. 2017 *Mol Cell*, Yeast Acute `eIF5Ad` vs `WT` Ribo-seq, `n=2/arm`):** Salt `weft_ribo_v01` (`splits/yeast_paralog_clusters.json`, `vault_final_paralog_purge.json`). `v0.6` trained on `DEV + VAL_DEV` (`4,221` SacCer3 ORFs) and tested on paralog-purged `VAULT_FINAL` (`1,264` primary across `934` genes / `931` families; `1,234` AA-7mer-purged; `1,356` full). *(Designated technical/DEV illustration in `v1.0` because `VAULT_FINAL` was already spent in `v0.6`.)*
2. **`GSE91064` (Pelechano & Alepuz 2017 *NAR*, Yeast 5PSeq, `BY4741 n=2`, `hyp2-1 n=3`, `hyp2-3 n=3`):** Same `weft_ribo_v01` split; all 8 strains grown at `25°C -> 37°C 4h` (`BY4741` S288C vs `tif51A` W303 background disclosed).
3. **`GSE132010` / `GSE132007` (Manjunath et al. 2019 *Cell Rep*, Human HCT116 `NT`, `EIF5A-/-`, `DOHH-/-`, `n=2` sgRNAs `g1/g2`):** Sequence-only GENCODE v47 (`GRCh38.p14`) via `v10_build_human_paralogs.py`: `19,456` canonical nuclear ORFs -> `15,892` paralog families (`Rule A`: `>=5` 28-bp CDS k-mers + `Rule B`: `>=0.20` AA 7-mers), hashed with `"ribotriad_hs_v10"` -> `DEV = 9,778` (`50.26%`), `VAL_DEV = 4,932` (`25.35%`), `VAULT_FINAL = 4,746` (`24.39%`), `0` cross-split family/edge leaks.
4. **`GSE115162` (`GSE115161` `CHX+TIG` primary `WT n=3, 3AT n=2`; `GSE115160` `CHX` secondary, Wu et al. 2019 *Mol Cell*):** Order-1 His A-site specificity control (`CAT/CAC`).

---

## 4. Decompression Blueprint (Architecture, Core Kernels & Non-Obvious Traps)

- **Core Python Package (`src/ribotriad/`):**
  - `encoding.py` (`248L`): `ribo_gene_split`, `SparseCodonO1Encoder`, `SparseAAPairEncoder`, `SparseAATriadEncoder`.
  - `model.py` (`1,050L`): `RiboTriadConfig`, `RiboTriadModel` (`fit_cond_binomial_lbfgs`, `estimate_qb_weights`, `eval_heldout_qll`, `make_position_basis`, `bootstrap_family_contrasts`).
  - `cli.py` (`160L`) + `53` scripts in `scripts/` (incl. `v10_fastq_*.py` UMI/adapter extraction `CACTC_UMI_4_6`/`CLASSIC_CTGT` & 5PSeq `-u 8`, `v10_build_human_paralogs.py`, `verify_ribotriad_integrity.py`, `verify_v10_audit4_parity.py`) + `tests/test_ribotriad.py` (`10/10` OK).
- **Non-Obvious Traps Exposed in `AUDIT 4` (`docs/audit/AUDIT_LOG_RIBOTRIAD_V10.md`) & Untracked `manuscript/RiboTriad_manuscript_notes.md`:**
  1. **`A4-S1` Subset-Restricted 20-AA Bijection Bug:** Relabeled only `6–7%` of motifs appearing in the observed overlap and uniformly shuffled the remaining `93%` (`p = 9.999e-5` vs true global-alphabet permutation `p ~ 0.004 / 0.009`, failing `< 0.005` on `DOHH`).
  2. **`A4-S2` Overlapping-Window Residualization Leakage:** Residualizing shared `slot × residue` across overlapping windows `(-2,-1,0)` and `(-3,-2,-1)` leaked real position specificity (`0.365/0.336` -> `0.230/0.115` under `window × slot × residue` -> **`+0.06 / -0.06`** once `window × pair` is also stripped; true shared signal is Order-1/2 in `(-3,-2,-1)` & `(-2,-1)` E–P pair, not tripeptides!).
  3. **`A4-S4` Shared-Control Denominator Correlation Inflation:** Dividing both `EIF5A_KO` and `DOHH_KO` by the *same* `NT` denominator fabricated `rho = 0.9331`; disjoint `NT` control libraries dropped it to `0.47–0.67` (same-gene replicate ceiling `0.47–0.48`).
  4. **`A4-S5` Intra-Guide Variance & Replicate Drift:** Human `NT_g1 vs NT_g2` gave `O1 +2,668.48, O2 +179.62, O3 +7.66`, `EIF5A_g1 vs g2` gave `O3 = +97.55 > KO +54.94`, and `3-AT WT_CHX_1 vs 2` gave `O1 = +8,812.82`. Meanwhile `< 0.05` `o3/o1` ratio failed to discriminate (`GSE89704=0.040`, `EIF5A=0.012`).
  5. **`A4-S6` Comparator Asymmetry:** `RiboTriad` used 16–48-pt inner CV + `100%` train refit vs untuned single-config `80%`-train baselines; GBDT lacked gene intercepts; PyTorch `Riboformer` was unverified.
  6. **Untracked `RiboTriad_manuscript_notes.md` (10 Dec 2026 Draft Critique):** Flagged that "tripeptides exist" repeats Schuller/Pelechano 2017; RPM-recovered counts erase fragment-length shifts; upstream stacking (`~10` codons) and 5'-polarity gradients exceed a 7-codon window; `λ=200` vs `50` tunes Order-2/3 mass attribution (`PPP`/`KKK` negative residuals); and audit jargon ("vault", "Goodharting", "unqualified") alienates biologists.

---

## 5. Verified Quantitative Results & Audit Ledger

- **Frozen `v0.6` `GSE89704` (`VAULT_FINAL`, `30/30` primary claims PASS — remains verified):**
  - `v0.6_Primary - Dense21`: Pooled **`+1,429.47 [+1,266.26, +1,607.11]`** (`17.2` Order-3 nats/1k sites), `B1->B2 +907.92`, `B2->B1 +676.66`; beats `DenseTriEPA15` (`+288.59`); clears `S2` controls (`-701.16` `WT1_vs_WT2`, `-362.97` `d1_vs_d2`, `-494.01` `Swapped`); `S1` Pearson `0.4465–0.6518` vs `0.2009–0.2674` max null.
  - **Pre-existing qualifiers (`T05-S27/S33/S34`):** Trails `MLP_3seed` Pooled by **`-500.97 [-703.41, -312.76]`** (`aa7mer -473.89`; `VAL_DEV` parity gate demoted pre-unseal `S23`); non-treatment Order-2 persists (`6.5%` `d1_vs_d2`, `16.7%` `Swapped`, Spearman `0.3613 < 0.3708`).
- **`v1.0` External Cohorts (Post-`AUDIT 4`):**
  - **`GSE115162` Yeast `3-AT`:** Clean Order-1 His-site control (`CHX+TIG`: `o1 = +8,972.54 [7,553.57, 10,469.32]`, `(0):CAT 15.6233x`, `(0):CAC 8.6449x`, `AUROC = 1.0`, `o3/o1 = 0.00355`).
  - **`GSE91064` Yeast 5PSeq:** Weak positive cross-assay check (`d* = 17 nt`; `hyp2-3 o2 = +69.34`, `o3 = +19.19 [10.88, 27.31]` = `1.07` nats/1k; `hyp2-1` balanced O3 null `+1.06`, `cross_replicate_transfer` null).
  - **`GSE132007` Human `EIF5A`/`DOHH` KO:** `EIF5A_KO` `o2 = +638.04`, `o3 = +54.94 [25.73, 84.11]` (`0.84` nats/1k); `DOHH_KO` `o2 = +624.15`, `o3 = +26.86 [-4.17, 58.18]` (`0.45` nats/1k). **Order-3 DISSOLVED** (~20× drop vs acute yeast, below intra-guide `+97.55` & 3-AT `1.39`); only **Order-2** (`9.8 vs 3.6` nats/1k in `NT`) holds.
  - **Cross-Kingdom `H_novel`:** Apparent tripeptide `rho = 0.3646 / 0.3357` **DISSOLVED** to `+0.06 / -0.06` under `A4-S2`; `EIF5A vs DOHH rho = 0.9331` **DISSOLVED** to `0.47–0.67` under `A4-S4`.

---

## 6. Post-Mortem, Anti-Patterns & Reusable Salvage

1. **Biological Ceiling (`20×` Acute Degron vs Chronic KO Cliff):** Acute auxin degron (`GSE89704`, hours) preserves `17.2` nats/1k Order-3 tripeptide specificity, whereas 7-day CRISPR KO (`GSE132007`) triggers translational adaptation collapsing Order-3 ~20× (`0.84`/`0.45` nats/1k) below intra-guide variance.
2. **Audit Methodological Laws Exported to `Multicollis-maximalis` (`META_REVIEW_LESSONS.md`):** Disjoint control denominators (`A4-S4`), `(window × lower-order margin)` conditioning (`A4-S2`), global-alphabet bijection permutation before subsetting (`A4-S1`), and symmetric comparator tuning (`A4-S6`).
3. **Sibling Track Shopping Rejection (2026-12-14):** Audited `cambray2018` (`cld726 ALREADY_SOLVED`), `transcode`/`tmodbase` (`ASSUMPTION_MISMATCH`), `castillohair2024`/`rnadecaycafe` (already shortlisted under `P-181 PhysSIM`), and bacterial $\Delta efp$ (`TASEP` vs local RiboTriad mismatch); no pivot rescued `RiboTriad` above modest-venue polish.
4. **Salvaged Code Assets:** `src/ribotriad/` conditional-binomial log-ratio engine (`P-21`), `19,456 -> 15,892` GENCODE v47 sequence-only paralog clustering (`scripts/v10_build_human_paralogs.py`), `Swapped_d1WT2_vs_WT1d2` pairing controls, and FASTQ→P-site/5PSeq pipeline (`scripts/v10_fastq_*.py`).

---

## 7. Resurrection Conditions & First Steps

Reopen **only if**:
1. **Lean Methodological / Negative-Transfer Paper:** Fix all `11` `AUDIT 4` steers (`A4-S1`–`A4-S11`) directly—global 20-AA bijection, `window × slot × residue` + `(-2,-1)` E–P transfer reporting, human claims capped at Order-2 with disjoint `NT` controls, missing orthogonal human control disclosed, and symmetrically tuned `Ribo-DT`/`Riboformer`/`GBDT` (with gene intercepts) for a specialized bioinformatics/RNA venue; **OR**
2. **Acute Human Degron Ribo-seq Cohort:** High-depth human **acute** `eIF5A`/`DOHH` degron depletion (matching yeast timescale) with `n >= 3` guides/replicates and an orthogonal human translation perturbation control.
