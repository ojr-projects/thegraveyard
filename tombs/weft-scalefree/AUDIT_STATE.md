# Audit State & Mode Ledger (`AUDIT_STATE.md`) — `weft-scalefree`

> **Governance Mode:** Two-Speed `SANDBOX` → Builder-Submitted `CONFIRMATORY` (`AGENTS.md` §3 — Zero Mechanical `500-LOC` `AUDIT_DEBT` Halts).
> **Last Updated:** 2026-12-08 (**`PARKED / ARCHIVED AT v0.8`** — Confirmatory record closed & verified at `b831fb5`: `VAL_DEV 5/7`, `VAULT_FINAL 3/5`, `all_primary_pass = False`; Pre-`M1` Exploratory Audit cleared `CONDITIONAL GO` `5210533`; `U-S32`–`U-S39` remediated at `0edd535`; complete absorption handoff written in [`docs/NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md`](docs/NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md))

---

## Current Status
- **Project:** `weft-scalefree` — Unified Scale-Free, Calibrated Higher-Order Sequence Epistasis & Causal Interaction Graphs (`WEFT v1` core + `04_weft_scalefree` + `01_weft_skeleton` + `06_weft_protdd`)
- **Active Governance Mode:** **`PARKED / ARCHIVED AT v0.8 (READ-ONLY REFERENCE FOR NEXT HILLCLIMB TRACK)`** *(Confirmatory funnel closed at `b831fb5`: `3/7` families passed both `VAL_DEV` & `VAULT_FINAL` [`F3, F6` calibration; `F5` detection]; all post-`AUDIT 3` analyses strictly tagged `[EXPLORATORY — POST-AUDIT-3, NON-CONFIRMATORY]` per `U-S28.4`. Manuscript `M1`–`M7` deferred in favor of absorbing lessons into a new Rank-1/Rank-2 global-manifold epistasis track per [`docs/NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md`](docs/NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md).)*
- **Current Version:** `v0.8` Parked (`0edd535` + Handoff) — **READ-ONLY**
- **Held-Out Vaults:** **`VAL_DEV` = CONSUMED (`VAL_DEV_OPENED.lock` + `VAL_DEV_RESUME_F5_F7_OPENED.lock`)** | **`VAULT_FINAL` = CONSUMED (`splits/VAULT_FINAL_OPENED.lock` `396854f9…` + `splits/VAULT_FINAL_F1_RERUN_OPENED.lock` `828c8458…`)**
- **Compute Target:** Local WSL2 (`<= 12T × 1h`, `< 10 GB` VRAM, `< 12 GB` RAM, `< 15 GB` raw scratch); AWS EC2 Spot (`~/.ssh/motif-claude.pem`, untracked) only if needed.
- **Open Unified Claude Fable Steers:** **`U-S28` `[BLOCKING]` (manuscript claims)**, **`U-S40` `[BLOCKING]` (`outline.md` & `FIGURE_SPEC.md` §1)**; `U-S29`–`U-S39` remediated in repo & binding on `Mode C` drafting.

---

## O.J.R. Authorizations (`U-S3`, `U-S15(d)`, & `U-S24.6`)
- **`[ACKNOWLEDGED — O.J.R.]` (`U-S3`, `2026-12-06 19:40 UTC`):** Clean-context review subagent `4e726146` ran `sha256sum -c splits/SHA256SUMS` on `2026-12-06T15:18:13Z–15:18:21Z`, byte-hashing `/home/oliver/data/weft_shared/pcawg/cohorts/validation/SBS2.tsv.gz` (`atime = 15:18:21 UTC`) without decompressing or parsing any row (`4e726146` `transcript.jsonl` step 37). Explicitly reviewed and signed off by O.J.R. (`2026-12-06 19:40 UTC`: *"yes that's not an issue - ACKNOWLEDGED !"*).
- **`[AUTHORIZED — O.J.R.]` (`U-S15(d)`, `2026-12-06 21:00 UTC`):** Following `fit_mochi_3state_joint` hitting `nit=4000/4000` inside `F5_cr9114` (`VAL_DEV` run on `9275aab`, preserved untouched in `d615743`), O.J.R. gave written authorization (`2026-12-06 21:00 UTC`: *"yes I approve it"*) to preserve `F1..F4` verbatim (`F1`: PASS, `F2`: PASS, `F3`: PASS, `F4`: FAIL `E4.2`) and submit [`scripts/run_val_dev_resume_f5_f7.py`](scripts/run_val_dev_resume_f5_f7.py) (`max_iter` 4000 -> 15000 only, `DEV`-50% verified `max 5,533 << 15,000`) to Claude Fable for pre-run diff review before resuming `F5..F7`.
- **`[AUTHORIZED — O.J.R.]` (`U-S24.6`, `2026-12-08 09:29 UTC`):** During the one-shot `VAULT_FINAL` confirmatory run (`eab413f`), `F1_arm1b` (`BCWGA`) raised `ValueError: not enough values to unpack (expected 2, got 1)` at `src/weft_scalefree/incumbents.py:50` (`N, L = X.shape`) inside `ws.run_weft_anova` strictly before any statistic ran (`N=0` because `BCWGA_dorado_6mA.bed` uses RefSeq `NZ_CP034551.1` [`GCF_006094295.1`, `5,416,249 bp`] rather than older `NC_004722.1` [`GCF_000007825.1`]), while `F2, F3, F5, F6` completed cleanly. O.J.R. kept `U-S24.6` pre-run (`"no this is a good exception, let's keep it"`) and gave written authorization (`2026-12-08 09:29 UTC`: *"Yes option A is obvious I think - we're recording what happened so its honest"*) to stage NCBI `GCF_006094295.1` (`NZ_CP034551.1`) and submit standalone [`scripts/run_vault_final_f1_bcwga_rerun.py`](scripts/run_vault_final_f1_bcwga_rerun.py) to Claude Fable for pre-run diff review before executing `F1` once.

---

## Upstream `weft-hillclimb` Intake Status (ALL 3 CLEARED & MIGRATED!)

| Upstream Pillar | Frozen Commits (`weft-hillclimb`) | Upstream `AUDIT 1` Verdict | Migrated Archive (`legacy/`) | Carry-Forward `[WORDING]` Steers |
|---|---|---|---|---|
| **Pillar 1 (`04_weft_scalefree`)** | `8bdc80f` / `beb4baa` / `f2c506a` | **`GO — CLEARED (Pass 3)`** | `legacy/04_weft_scalefree/` + `legacy/audit/AUDIT_LOG_04_*.md` | `T04-S21` (`VAL_DEV_OPENED.lock`), `T04-S22` (re-audit unified runner); O.J.R. waivers `S2/S3/S5` |
| **Pillar 2 (`01_weft_skeleton`)** | `6fe0f1a` / `4ee71fc` / `a5d50ba` | **`GO — CLEARED (Pass 3)`** | `legacy/01_weft_skeleton/` + `legacy/audit/AUDIT_LOG_01_*.md` | `T01-S19` (enforce hashes/clean tree/lock sentinel), `T01-S20` (doc cleanup) |
| **Pillar 3 (`06_weft_protdd`)** | `93051e9` / `90d3a61` / `1358070` / `91939fe` | **`GO — CLEARED (Pass 3, O.J.R. exception)`** | `legacy/06_weft_protdd/` + `legacy/audit/AUDIT_LOG_06_*.md` + `AUDIT_06_*_PASS3_*.md` | `T06-S59` (dynamic notes), `T06-S60` (exploratory `S33`), `T06-S61a–d` (statistical caveats); O.J.R. waivers `S10/S19/S27/S41/S51` |

---

## Confirmatory Audit Progress (Unified `weft-scalefree` Repo)

| Gate | Scope (`ROADMAP.md`) | Status | Commit | Handoff |
|---|---|---|---|---|
| **`v0.1` (`SANDBOX`)** | Unified intersection splits + `vault_guard.py` + unified `src/weft_scalefree/` + $M_{\text{chain}}(4^3)$ + exact $2^3$ 56-face conjoint + parity verifier + fresh internal review | **`DONE — VERIFIED`** | `4f6ce7a` | [Entry 002](LAB_NOTEBOOK.md) |
| **`v0.2` (`SANDBOX`)** | All 3 Cross-Pillar Integrations (`ScaleFree-Skeleton` HARPE/Wong, $2^3$ Binary Conjoint `CR9114`/`Omicron`, Unified `DEV` benchmarks) + parity verifiers + fresh internal review | **`DONE — VERIFIED`** | `8a5c8d4` | [Entry 003](LAB_NOTEBOOK.md) |
| **`v0.3` (`SANDBOX`)** | Stone's Throw rescue (`40/40 -> 0/40`) + `VAL_DEV` pre-reg (`F1..F7`) + locked one-shot runner (`7/7` dry-run) + carry-forward steer closure + fresh internal review | **`DONE — FROZEN`** | `764def0` | [Entry 005](LAB_NOTEBOOK.md) |
| **`AUDIT 1` (`CONFIRMATORY`)** | Unified `DEV` Freeze Verification (`Pass 1` -> `Pass 2` `U-S1..U-S12` closed, `U-S3` `[ACKNOWLEDGED — O.J.R.]`) | **`GO — CLEARED (Pass 2, 2026-12-06)`** | `764def0` / `27da847` | [AUDIT_LOG.md](docs/audit/AUDIT_LOG.md#L145-L235) |
| **`AUDIT 2` (`CONFIRMATORY`)** | Unified `VAL_DEV` Replication (`F1,F2,F3,F5,F6` PASS; `F4 E4.2` & `F7 E7` FAIL) | **`GO — RESTRICTED (5 Surviving Families: F1,F2,F3,F5,F6; F4 & F7 Retired)`** | `d615743` / `a8afd3a` | [AUDIT_LOG.md](docs/audit/AUDIT_LOG.md#L307-L398) |
| **`AUDIT 3` Pre-Unseal** | Locked 5-family `VAULT_FINAL` runner, `BCWGA` staging, & `DEV`/`VAL_DEV` parity (`U-S20..U-S23`) | **`GO — CLEARED (2026-12-08, U-S24..U-S26)`** | `60292ff` / `14c09cd` | [AUDIT_LOG.md](docs/audit/AUDIT_LOG.md#L402-L475) |
| **`AUDIT 3` Initial Run** | One-shot `VAULT_FINAL` (`3/5` PASS [`F3,F5,F6`]; `F2` FAIL; `F1` `error_not_evaluated`, `all_primary_pass = False`) | **`PRESERVED VERBATIM`** | `eab413f` | [HANDOFF_AUDIT_3.md](docs/audit/HANDOFF_AUDIT_3.md) |
| **`AUDIT 3` (`U-S24.6` `F1` Rerun)** | Pre-run diff cleared (`80e8618`); `F1` `BCWGA` (`NZ_CP034551.1`) `9->1`, `E1_pass = False` (`85.82s`) | **`PRESERVED VERBATIM`** | `80e8618` / `1ff6a28` | [HANDOFF_AUDIT_3.md](docs/audit/HANDOFF_AUDIT_3.md) |
| **`AUDIT 3` Final (`CONFIRMATORY`)** | Final `VAULT_FINAL` Evaluation (`3/5` PASS with `F1` rerun, `3/7` overall, `all_primary_pass = False`) | **`VERIFIED — GO TO MODE C (RESTRICTED BY U-S28..U-S31)`** | `beea8ca` / `b831fb5` | [AUDIT_LOG.md](docs/audit/AUDIT_LOG.md#L548-L655) |
| **Pre-`M1` Exploratory Audit (`v0.5`–`v0.8`)** | Spent-vault diagnostics + `CR9114`/`Omicron`/`CH65`/`eqFP` + `U-S32..U-S40` remediation (`5210533`) | **`CONDITIONAL GO (`5210533`); `U-S32..U-S39` REMEDIATED (`0edd535`); REPO PARKED FOR NEXT TRACK`** | `0edd535` + Head | [NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md](docs/NEXT_TRACK_HANDOFF_EPISTASIS_MANIFOLD.md) |

---

## Queued `M1` Manuscript Steers (O.J.R. + `U-S40` Binding Scope)
- **Dropped / Retracted Exploratory Lines (`2026-12-08`):**
  - *Tetrahymena* (`v0.7` Block 3): **dropped from `M1` scope** per O.J.R. after `U-S32` showed `R4` temp contrast was a `n_boot = 200` seed artifact.
  - `Omicron CoV555 [G446S, Q493R, G496S]` (`U-S33`): **retracted** (outcome-dependent non-binder missingness).
  - `eqFP` (`mTagBFP2 ↔ mKate2`, `v0.8`, `U-S37`): `trial1` certificates vanish at `floor >= 0.25`, `log10(blue)` drops to `0`, and **`MOESM8 trial2` gives `0/286`**; cannot be presented as a replicated 3-way motif discovery.
- **AI-Assisted Methods Discovery Framing (Methods Section Only — Framing, Not Headline):**
  - Enclose the statistical methodology inside an honest provenance narrative explaining how the methods were derived procedurally: starting from `WEFT v1` Layer-0 discrete Amari/IPF, using Gemini Neon to hillclimb the mathematical/statistical design across **three initially separate tracks** (`04_weft_scalefree`, `01_weft_skeleton`, `06_weft_protdd`) before unifying their converged primitives (`ScaleFree-Skeleton`, exact $2^3$ conjoint, DR-AIPW, adaptive SIM), governed throughout by antagonistic external Claude Fable audits and strict two-vault anti-leakage hygiene.
  - **Readability & Balance:** Keep this strictly as **framing** (not the headline or main scientific meat), so the core statistical definitions, theorems, and biological results read like a clean, standard flagship methods paper without interference.
  - **Pre-empt Reviewer Skepticism (`U-S40` #7):** Directly anticipate *"how do you know this isn't AI slop, Goodharting, or sandbagging?"* in Methods—answering via locked code digests, two-vault physical seals + SHA256/clean-tree locks, antagonistic Fable audits with immutable verdicts (including `U-S32`–`U-S40` retractions), and honest full disclosure of failed `VAL_DEV`/`VAULT_FINAL` families (`3/7`, `U-S28`), *without* offering zero-edit external runs as validation (`U-S40` #7).

---

## Active & Historical Steer Triage (Unified Repo)
| Steer # | Pass | Triage Tag | Summary | Status | Verified Commit |
|---:|---:|---|---|---|---|
| **`U-S1`** | 1 | `[BLOCKING]` | Pre-lock `DC3000` staging/MD5/SHA256 verification before `VAL_DEV_OPENED.lock` + atomic `.partial.json` checkpoints | `REMEDIATED (READY FOR PASS 2)` | `764def0` |
| **`U-S2`** | 1 | `[BLOCKING]` | Converged `MoCHI-2S`/`MoCHI-3S`/`vcregression` (`require_converged=True`), positive `MoCHI-3S` ridge `{1e-5,1e-4,1e-3}`, `OMP=1/8` invariance & updated `E5.1` | `REMEDIATED (READY FOR PASS 2)` | `764def0` |
| **`U-S3`** | 1 | `[BLOCKING]` | `pcawg/cohorts/validation/SBS2.tsv.gz` `atime` disclosure (`4e726146` byte-hash only, never parsed), wording fix, & O.J.R. sign-off | **`[ACKNOWLEDGED — O.J.R.]` (`2026-12-06 19:40 UTC`, READY FOR PASS 2)** | `b28b61d` + Head |
| **`U-S4`** | 1 | `[WORDING]` | Dated `2026-12-04 11:11–11:36 UTC` pre-`03_weft_repair` APOBEC3A record (`Track-03-informed` `[2,3,4]`) | `CLOSED` | `764def0` |
| **`U-S5`** | 1 | `[WORDING]` | Clean-tree two-commit dry-run law (`workspace_dirty: false`, `git_head == 764def0`) | `CLOSED` | `764def0` + Commit B |
| **`U-S6`** | 1 | `[WORDING]` | Global-null (`F4`), `F6` permuted-null, & `F1` Arm-1B Type I calibration vs empirical specificity framing | `CLOSED` | `764def0` + Commit B |
| **`U-S7`** | 1 | `[WORDING]` | All-3-chains hierarchy invariant (`F2`/`F3`) + per-triad 17-triad HARPE `per_triad_records` export | `CLOSED` | `764def0` |
| **`U-S8`** | 1 | `[WORDING]` | Retire real-data "oracle-fail" phrasing on `F1`/`F3` in favor of naive/biological baseline framing | `CLOSED` | `764def0` + Commit B |
| **`U-S9`** | 1 | `[WORDING]` | Explicit Clopper–Pearson 95% CIs on small-$n$ synthetic rates (`n=15, 20, 30, 40`) | `CLOSED` | Commit B |
| **`U-S10`** | 1 | `[WORDING]` | Explicit Rep-2-only `PSERM` disclosure (`Rep 1` clonal jackpots excluded per `T06-S35`) | `CLOSED` | `764def0` + Commit B |
| **`U-S11`** | 1 | `[WORDING]` | Refuse `WEFT_*` data env overrides, hash/rebuild `.so`/`.npy`, & log `thread_env` | `CLOSED` | `764def0` |
| **`U-S12`** | 1 | `[WORDING]` | Evaluate primary pass/fail bounds on exact unrounded floats (`F2`, `F4`, `F5`, `F6`, `F7`) | `CLOSED` | `764def0` |
| **`U-S13`** | 2 | `[WORDING]` now, `[BLOCKING]` at `AUDIT 3` | Fix inherited 65-hex-char `validation/SBS13.tsv.gz` digest typo in `splits/` before `AUDIT 3` freeze | **`SUPERSEDED BY U-S20 (F4 RETIRED — NEVER OPENED)`** | `60292ff` / `d682f59` |
| **`U-S14`** | 2 | `[WORDING]` | Every `F5` report states in same sentence `SIM-k2` ties converged `MoCHI-3S Joint k2` (`+0.00015, z=0.48` on DEV; `+0.00388, z=5.95` on VAL_DEV), with `SIM-k3 − MoCHI-3S` (`+0.00577` / `+0.00885`) secondary | **`APPLIED IN HANDOFF_AUDIT_2`** | Head |
| **`U-S15`** | 2 | `[WORDING]` (binding) | Post-lock failure rule & `U-S15(d)` `F5..F7` crash-only resume (`9275aab` -> `d615743` -> `6045c69` -> `results/val_dev_confirmatory.json`) | **`COMPLETED`** | Head |
| **`U-S16`** | 2 | `[WORDING]` | Minor residuals (`E5.1` margins `+0.00760` & `+0.02001 >> 5e-6`, `DC3000.fna.gz` pin, cache digests, `SBS13` access time) | **`VERIFIED / TRACKED`** | Head |
| **`U-S17`** | 2 | `[WORDING]` (binding) | Resume conditions (`b642d27c...fe22`, `OMP/OPENBLAS/MKL=8/8/8`, new `val_dev_confirmatory_resume.log`, zero edits to `src/`/`scripts/`/`splits/`) | **`SATISFIED`** | Head |
| **`U-S18`** | 2 | `[WORDING]` (binding) | Second-failure rule (`F5..F7` succeeded on first resume run at `max_iter=15000`; `fold_nits=[1687,1711,2586,6183,1248]`) | **`RESOLVED (NO 2ND CRASH)`** | Head |
| **`U-S19`** | 2 | `[WORDING]` | Report `VAL_DEV` `MoCHI-3S` fold nits & raised cap plainly; update prereg with `U-S15` text post-`AUDIT 2` (`splits/` kept frozen for `AUDIT 2`) | **`CLOSED (ADDENDUM IN VAL_DEV_PREREGISTRATION.md)`** | `60292ff` / `d682f59` |
| **`U-S20`** | 2 (`AUDIT 2 GO`) | `[BLOCKING]` | Retire `F4_apobec3a` & `F7_pserm` cleanly (zero `VAULT_FINAL` loader paths/reads); mark `validation/SBS13.tsv.gz` 65-hex typo retired/never opened (`supersedes U-S13`) | **`CLOSED (AST + PREUNSEAL VERIFIED)`** | `60292ff` / `d682f59` |
| **`U-S21`** | 2 (`AUDIT 2 GO`) | `[BLOCKING]` | Pre-unseal freeze of `VAULT_FINAL_PREREGISTRATION.md`, `run_vault_final_confirmatory.py`, `8/8` `SHA256`, `DEV`+`VAL_DEV` parity, & `BCWGA` staging | **`CLOSED (`AUDIT 3` PRE-UNSEAL `GO`, `14c09cd`)`** | `60292ff` / `14c09cd` |
| **`U-S22`** | 2 (`AUDIT 2 GO`) | `[WORDING]` | Calibration vs detection framing, `F2` all-rows vs `score > 0`, `F5` `4/5` folds (`SIM-k2 − MoCHI-3S`) + `dr_cert_only_beyond_mochi2 = 0`, `F7` failed replication wording | **`CLOSED (incl. U-S26 residuals)`** | Head |
| **`U-S23`** | 2 (`AUDIT 2 GO`) | `[WORDING]` | Record `U-S15` & `U-S18` failure rules in dated `VAL_DEV_PREREGISTRATION.md` addendum & `VAULT_FINAL_PREREGISTRATION.md` | **`CLOSED`** | `60292ff` / `d682f59` |
| **`U-S24`** | 3 Pre-Unseal | `[WORDING]` (binding) | `VAULT_FINAL` run conditions (`847a6f77…`, `OMP=8/8/8`, `.log`, untouched `eab413f` commit, `U-S24.3` erratum, `U-S24.6` pre-stat `F1` exception) | **`SATISFIED / CLOSED`** | `eab413f` + Head |
| **`U-S25`** | 3 Pre-Unseal | `[WORDING]` | Report `MoCHI-3S` `[DIAGNOSTIC — NON-CONVERGED SECONDARY COMPARATOR]` if needed & print full `grid_telemetry` | **`CLOSED (`5/5` all-grid conv; full telemetry in HANDOFF_AUDIT_3)`** | `eab413f` + Head |
| **`U-S26`** | 3 Pre-Unseal | `[WORDING]` | Restore `VAL_DEV` `F5` (`cap-raised`, `t=2.84, p=0.047`, `5/5` fails both splits), separate 5-fam regression vs `5/7` `VAL_DEV`, state `VAULT_FINAL` `N`, cal vs det, `F1` contig/counts | **`CLOSED`** | Head |
| **`U-S27`** | 3 `F1` Diff | `[WORDING]` (binding) | `U-S24.6` `F1` rerun conditions (`6a685dad…`, `OMP=8/8/8`, `.log`, untouched `1ff6a28`, dual-tally rule, `head -n 3` disclosure, no `F2` re-entry) | **`SATISFIED / CLOSED`** | `80e8618` / `1ff6a28` + Head |
| **`U-S28`** | 3 (`AUDIT 3 GO`) | `[BLOCKING]` (`Mode C`) | Manuscript claims: abstract/first paragraph `all_primary_pass = False` (`VAL_DEV 5/7`, `VAULT_FINAL 3/5`), `3/7` (`2` cal, `1` det), no post-hoc confirmatory rescue, label spent-vault analyses `[EXPLORATORY]` | **`ACTIVE FOR MODE C / APPLIED TO EXPLORATORY PLAN`** | `b831fb5` + Head |
| **`U-S29`** | 3 (`AUDIT 3 GO`) | `[WORDING]` | `F1` wording: no `"calibration PASS"` sub-clause, state all 5 counts (`9, 2, 2, 1, 1`), wrong-assembly + `head -n 3` + `incumbents.py:50` one-line gap | **`CLOSED IN LAB_NOTEBOOK (CARRY INTO MODE C)`** | Head |
| **`U-S30`** | 3 (`AUDIT 3 GO`) | `[WORDING]` | `F2` wording: mark `+18..+20/+27..+32` localization `post hoc` or drop, report `6/7 -> 2/7` & ACM `12 -> 5` vs raw `32 -> 37`, no standalone `E2.2` hype, no new anchors | **`CLOSED IN LAB_NOTEBOOK (CARRY INTO MODE C)`** | Head |
| **`U-S31`** | 3 (`AUDIT 3 GO`) | `[WORDING]` | `F5`/`F6`/`F3` wording: name comparators + `MoCHI-3S` tie adjacent, frozen triad also found by 3 comparators, no over-call/proof-of-absence claims | **`ENFORCED IN EXPLORATORY & MODE C`** | `b831fb5` + Head |
| **`U-S32`** | Pre-`M1` Expl. | `[BLOCKING]` | Retract *Tetrahymena* `30°C->37°C` `R4=2->0` / thermal-melting / kinetic-trapping (`n_boot=200` seed artifact); **dropped from `M1`** | **`CLOSED (RETRACTED & DROPPED)`** | Head |
| **`U-S33`** | Pre-`M1` Expl. | `[BLOCKING]` | Retract `CoV555 [G446S, Q493R, G496S]` & `"5 motifs"`; disclose `50–72%` outcome-dependent missingness on `CB6`/`CoV555`/`REGN10987` | **`CLOSED (RETRACTED)`** | Head |
| **`U-S34`** | Pre-`M1` Expl. | `[BLOCKING]` | Exact parity-dominance wording (`not parity-dominated on 8 marginal cell means`), 3 limits (`2^{L-3}`, per-triad, `δ>a/2`), ban hyperbole, plain 3D compactness | **`CLOSED (REMEDIATED)`** | Head |
| **`U-S35`** | Pre-`M1` Expl. | `[BLOCKING]` | `F2` `DEV` slices are **in-sample** (`3–6` vs `VAULT_FINAL` `2`); delete `"confirming ... sampling tail variance"` | **`CLOSED (REMEDIATED)`** | Head |
| **`U-S36`** | Pre-`M1` Expl. | `[WORDING]` | `F1`: `"consistent with, post hoc"`; remove `"held calibration cleanly"` / `"tested the dataset, not the method"` in governance doc | **`CLOSED (REMEDIATED)`** | Head |
| **`U-S37`** | Pre-`M1` Expl. | `[WORDING]` | `eqFP`: `eqFP611` vs `eqFP578`/`3M24` `Ile174`, `A174L+Y197R` recurring pair, variance reduction (zero LD), `v0.8` floor & `trial2` non-rep (`0/286`) | **`CLOSED (v0.8 VERIFIED)`** | Head |
| **`U-S38`** | Pre-`M1` Expl. | `[WORDING]` | `CH65` non-rejection under `δ>a/2`, within-phenotype FWER, `CR9114 H1` `DEV` overlap, `6M0J` WT RBD, 4 PDB `SHA256`s (`v0.8`) | **`CLOSED (REMEDIATED)`** | Head |
| **`U-S39`** | Pre-`M1` Expl. | `[WORDING]` | *Tetrahymena* Order-2 `2/4` WC vs `6–7/12` cross-strand, no `28/28` over-call claim, `0/28` shuffled calibration note | **`CLOSED (DROPPED FROM M1)`** | Head |
| **`U-S40`** | Pre-`M1` Expl. | `[BLOCKING]` | `8` binding constraints on `manuscript/outline.md` & `FIGURE_SPEC.md` §1 (`U-S28`, `[EXPLORATORY]` prefixes, `U-S34`, `U-S32..S39`, no validation overclaim) | **`ACTIVE BINDING FOR M1`** | `5210533` + Head |
| **`T01-S19..S20`, `T04-S21..S22`, `T06-S59..S61`** | Pre | `[WORDING]` | Upstream carry-forward steers + O.J.R. waivers `T04-S2/S3/S5` & `T06-S10/S19/S27/S41/S51` | `CLOSED / HONORED` | `764def0` |
