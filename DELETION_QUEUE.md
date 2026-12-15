# Deletion Queue — `thegraveyard`

> **Zero Unilateral Destruction Policy:** Repositories and sub-tracks listed under **Flagged for Deletion** have been compacted into verified Minimum Effective Archives (`tombs/<repo>/` or `remnants/<id>/`) and are safe to remove locally upon Oliver's command.
> Run `python3 scripts/scan_graveyard.py` to audit live disk sizes, tomb integrity, `HEAD` SHA drift, and **The Crypt** ([`crypt/INDEX.md`](crypt/INDEX.md)) coverage.

---

## 1. Flagged Repos for Deletion (`2` Repos | `1.51 GB` Reclaimable)

```text
RiboTriad |   1.44 GB | /home/oliver/code/RiboTriad | git@github.com:ojr-projects/RiboTriad.git | tombs/RiboTriad/TOMB.md
weft-qec  |  75.10 MB | /home/oliver/code/weft-qec  | git@github.com:ojr-projects/weft-qec.git  | tombs/weft-qec/TOMB.md
```

---

## 2. Flagged Tracks for Deletion (`13` Tracks | `11.16 MB` Reclaimable)

```text
Multicollis-maximalis__07_twinpeaks               |   3.22 MB | /home/oliver/code/Multicollis-maximalis/workspaces/07_twinpeaks               | remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md
Multicollis-maximalis__12_ecdna_coset             |   2.38 MB | /home/oliver/code/Multicollis-maximalis/workspaces/12_ecdna_coset             | remnants/Multicollis-maximalis__12_ecdna_coset/TOMB.md
Multicollis-maximalis__cld319_bridge_rna_epistasis |   1.89 MB | /home/oliver/code/Multicollis-maximalis/workspaces/cld319_bridge_rna_epistasis | remnants/Multicollis-maximalis__cld319_bridge_rna_epistasis/TOMB.md
Multicollis-maximalis__cld721_p79_metabolome_geom |   1.04 MB | /home/oliver/code/Multicollis-maximalis/workspaces/cld721_p79_metabolome_geom | remnants/Multicollis-maximalis__cld721_p79_metabolome_geom/TOMB.md
Multicollis-maximalis__cld108_dms_floor_epistasis | 813 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld108_dms_floor_epistasis | remnants/Multicollis-maximalis__cld108_dms_floor_epistasis/TOMB.md
Multicollis-maximalis__cld17_splicedrug_ortho_demix | 463 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld17_splicedrug_ortho_demix | remnants/Multicollis-maximalis__cld17_splicedrug_ortho_demix/TOMB.md
Multicollis-maximalis__01_nhanes_extremal         | 443 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/01_nhanes_extremal         | remnants/Multicollis-maximalis__01_nhanes_extremal/TOMB.md
Multicollis-maximalis__09_scalefree_me            | 359 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/09_scalefree_me            | remnants/Multicollis-maximalis__09_scalefree_me/TOMB.md
Multicollis-maximalis__10_scalefree_sga           | 311 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/10_scalefree_sga           | remnants/Multicollis-maximalis__10_scalefree_sga/TOMB.md
Multicollis-maximalis__cld66_scp_mnar_factors     | 244 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld66_scp_mnar_factors     | remnants/Multicollis-maximalis__cld66_scp_mnar_factors/TOMB.md [DEP: docs/triage/PRIMITIVES_REGISTRY.md (P-65 code_ref)]
Multicollis-maximalis__cld670_yeast_complex_strain |  27 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld670_yeast_complex_strain | remnants/Multicollis-maximalis__cld670_yeast_complex_strain/TOMB.md
Multicollis-maximalis__cld571_crossnobis_gi       |  17 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld571_crossnobis_gi       | remnants/Multicollis-maximalis__cld571_crossnobis_gi/TOMB.md
Multicollis-maximalis__cld377_hiphop_moa_sim      |  16 KB    | /home/oliver/code/Multicollis-maximalis/workspaces/cld377_hiphop_moa_sim      | remnants/Multicollis-maximalis__cld377_hiphop_moa_sim/TOMB.md
```

---

## 3. Already Deleted Locally (`DELETED_LOCAL` — `11` Repos / `2.31 GB` + `4` Tracks / `1.69 MB` Reclaimed)

```text
weft-audit           |   1.77 GB reclaimed | git@github.com:ojr-projects/weft-audit.git           | tombs/weft-audit/TOMB.md
eccdna_investigation | 257.85 MB reclaimed | git@github.com:ojr-projects/eccdna_investigation.git | tombs/eccdna_investigation/TOMB.md
weft-chimera         | 197.23 MB reclaimed | git@github.com:ojr-projects/weft-chimera.git         | tombs/weft-chimera/TOMB.md
MonoPep              |  73.84 MB reclaimed | git@github.com:ojr-projects/MonoPep.git              | tombs/MonoPep/TOMB.md
weft-scalefree       |   8.30 MB reclaimed | git@github.com:ojr-projects/weft-scalefree.git       | tombs/weft-scalefree/TOMB.md
weft-microbe         |   5.73 MB reclaimed | git@github.com:ojr-projects/weft-microbe.git         | tombs/weft-microbe/TOMB.md
chromatin-repair     |   5.42 MB reclaimed | git@github.com:ojr-projects/chromatin-repair.git     | tombs/chromatin-repair/TOMB.md
weft-epidemiology    |   1.88 MB reclaimed | git@github.com:ojr-projects/weft-epidemiology.git    | tombs/weft-epidemiology/TOMB.md
weft-ribo            | 244 KB reclaimed    | git@github.com:ojr-projects/weft-ribo.git            | tombs/weft-ribo/TOMB.md
weft-forensics       | 244 KB reclaimed    | git@github.com:ojr-projects/weft-forensics.git       | tombs/weft-forensics/TOMB.md
weft-rna             | 244 KB reclaimed    | git@github.com:ojr-projects/weft-rna.git             | tombs/weft-rna/TOMB.md
```

```text
weft-hillclimb__02_weft_fiber    |   1.08 MB reclaimed | remnants/weft-hillclimb__02_weft_fiber/TOMB.md
weft-hillclimb__07_weft_radon    | 625 KB reclaimed    | remnants/weft-hillclimb__07_weft_radon/TOMB.md
weft-hillclimb__09_weft_snapback |   2 KB reclaimed    | remnants/weft-hillclimb__09_weft_snapback/TOMB.md
weft-hillclimb__10_weft_dupguard |   2 KB reclaimed    | remnants/weft-hillclimb__10_weft_dupguard/TOMB.md
```

---

## 4. Archive-Only Triage Ledgers (Non-Directory Remnants)

```text
Multicollis-maximalis__triage_graveyard | 39 KB -> 8 KB | remnants/Multicollis-maximalis__triage_graveyard/TOMB.md
weft-hillclimb__triage_graveyard        | 15 KB -> 5 KB | remnants/weft-hillclimb__triage_graveyard/TOMB.md
```

---

## 5. Pending Compaction & Exclusions

- **Pending Compaction:** `0` uncompacted whole-repo targets and `0` unharvested sub-workspace kill/parked tracks.
- **Excluded / Active Parents (NOT Flagged for Whole-Repo Deletion):**
  - `weft-phase` (`4.16 GB`, `partial_kill`): Claim B (`S_cross`) killed; Claim A (`WEFT-Phase-MC`) passed `AUDIT 3` with an active manuscript.
  - `Multicollis-maximalis` & `weft-hillclimb` (`multi_workspace_active`): Active multi-workspace repos whose dead/parked tracks live in §2–§4 above.
