# Deletion Queue — `thegraveyard`

> **Zero Unilateral Destruction Policy:** Repositories and sub-tracks listed under **Flagged for Deletion** have been compacted into verified Minimum Effective Archives (`tombs/<repo>/` or `remnants/<id>/`) and are safe to remove locally upon Oliver's command.
> Run `python3 scripts/scan_graveyard.py` to audit live disk sizes, tomb integrity, `HEAD` SHA drift, and **The Crypt** ([`crypt/INDEX.md`](crypt/INDEX.md)) coverage.

---

## 1. Flagged Repos for Deletion (`0` Repos | `0 B` Reclaimable)

```text
(none)
```

---

## 2. Flagged Tracks for Deletion (`13` Tracks | `19.00 MB` Reclaimable)

```text
Multicollis-maximalis__syn120_mirna_chromatin_processing | 6.16 MB | /home/oliver/code/Multicollis-maximalis/workspaces/syn120_mirna_chromatin_processing | remnants/Multicollis-maximalis__syn120_mirna_chromatin_processing/TOMB.md
Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc    | 3.53 MB | /home/oliver/code/Multicollis-maximalis/workspaces/cld834s1_hiporec_single_mol_5mc    | remnants/Multicollis-maximalis__cld834s1_hiporec_single_mol_5mc/TOMB.md
Multicollis-maximalis__06_msms_phys                      | 2.81 MB | /home/oliver/code/Multicollis-maximalis/workspaces/06_msms_phys                      | remnants/Multicollis-maximalis__06_msms_phys/TOMB.md
Multicollis-maximalis__syn115_119_psi_recoding_adar      | 1.89 MB | /home/oliver/code/Multicollis-maximalis/workspaces/syn115_119_psi_recoding_adar      | remnants/Multicollis-maximalis__syn115_119_psi_recoding_adar/TOMB.md
Multicollis-maximalis__cld834_witness_concatemer_panel   | 1.78 MB | /home/oliver/code/Multicollis-maximalis/workspaces/cld834_witness_concatemer_panel   | remnants/Multicollis-maximalis__cld834_witness_concatemer_panel/TOMB.md
Multicollis-maximalis__cld844_pmhub_plant_metabolome     | 1.30 MB | /home/oliver/code/Multicollis-maximalis/workspaces/cld844_pmhub_plant_metabolome     | remnants/Multicollis-maximalis__cld844_pmhub_plant_metabolome/TOMB.md
Multicollis-maximalis__cld823_comp_susie_panel           | 556 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/cld823_comp_susie_panel           | remnants/Multicollis-maximalis__cld823_comp_susie_panel/TOMB.md [DEP: docs/triage/PRIMITIVES_REGISTRY.md (P-191 TRACK_LOCAL_CODE code_ref)]
Multicollis-maximalis__cld823s1_tahoe_survival_deconfound| 480 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/cld823s1_tahoe_survival_deconfound| remnants/Multicollis-maximalis__cld823s1_tahoe_survival_deconfound/TOMB.md
Multicollis-maximalis__cld874_rlbase_rloop_deconv        | 400 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/cld874_rlbase_rloop_deconv        | remnants/Multicollis-maximalis__cld874_rlbase_rloop_deconv/TOMB.md
Multicollis-maximalis__cld858_cfdna_nuclease_coupling    |  35 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/cld858_cfdna_nuclease_coupling    | remnants/Multicollis-maximalis__cld858_cfdna_nuclease_coupling/TOMB.md
Multicollis-maximalis__idv2_01_hdx_ex2                   |  32 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/idv2_01_hdx_ex2                   | remnants/Multicollis-maximalis__idv2_01_hdx_ex2/TOMB.md
Multicollis-maximalis__05_del_synergy                    |  31 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/05_del_synergy                    | remnants/Multicollis-maximalis__05_del_synergy/TOMB.md
Multicollis-maximalis__syn118_psi_knockrbp_apa           |  25 KB  | /home/oliver/code/Multicollis-maximalis/workspaces/syn118_psi_knockrbp_apa           | remnants/Multicollis-maximalis__syn118_psi_knockrbp_apa/TOMB.md
```

---

## 3. Already Deleted Locally (`DELETED_LOCAL` — `13` Repos / `3.82 GB` + `17` Tracks / `12.84 MB` Reclaimed)

```text
weft-audit           |   1.77 GB reclaimed | git@github.com:ojr-projects/weft-audit.git           | tombs/weft-audit/TOMB.md
RiboTriad            |   1.44 GB reclaimed | git@github.com:ojr-projects/RiboTriad.git            | tombs/RiboTriad/TOMB.md
eccdna_investigation | 257.85 MB reclaimed | git@github.com:ojr-projects/eccdna_investigation.git | tombs/eccdna_investigation/TOMB.md
weft-chimera         | 197.23 MB reclaimed | git@github.com:ojr-projects/weft-chimera.git         | tombs/weft-chimera/TOMB.md
weft-qec             |  75.10 MB reclaimed | git@github.com:ojr-projects/weft-qec.git             | tombs/weft-qec/TOMB.md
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
Multicollis-maximalis__07_twinpeaks               |   3.22 MB reclaimed | remnants/Multicollis-maximalis__07_twinpeaks/TOMB.md
Multicollis-maximalis__12_ecdna_coset             |   2.38 MB reclaimed | remnants/Multicollis-maximalis__12_ecdna_coset/TOMB.md
Multicollis-maximalis__cld319_bridge_rna_epistasis |   1.89 MB reclaimed | remnants/Multicollis-maximalis__cld319_bridge_rna_epistasis/TOMB.md
weft-hillclimb__02_weft_fiber                     |   1.08 MB reclaimed | remnants/weft-hillclimb__02_weft_fiber/TOMB.md
Multicollis-maximalis__cld721_p79_metabolome_geom |   1.04 MB reclaimed | remnants/Multicollis-maximalis__cld721_p79_metabolome_geom/TOMB.md
Multicollis-maximalis__cld108_dms_floor_epistasis | 813 KB reclaimed    | remnants/Multicollis-maximalis__cld108_dms_floor_epistasis/TOMB.md
weft-hillclimb__07_weft_radon                     | 625 KB reclaimed    | remnants/weft-hillclimb__07_weft_radon/TOMB.md
Multicollis-maximalis__cld17_splicedrug_ortho_demix | 463 KB reclaimed    | remnants/Multicollis-maximalis__cld17_splicedrug_ortho_demix/TOMB.md
Multicollis-maximalis__01_nhanes_extremal         | 440 KB reclaimed    | remnants/Multicollis-maximalis__01_nhanes_extremal/TOMB.md
Multicollis-maximalis__09_scalefree_me            | 356 KB reclaimed    | remnants/Multicollis-maximalis__09_scalefree_me/TOMB.md
Multicollis-maximalis__10_scalefree_sga           | 308 KB reclaimed    | remnants/Multicollis-maximalis__10_scalefree_sga/TOMB.md
Multicollis-maximalis__cld66_scp_mnar_factors     | 244 KB reclaimed    | remnants/Multicollis-maximalis__cld66_scp_mnar_factors/TOMB.md
Multicollis-maximalis__cld670_yeast_complex_strain |  27 KB reclaimed    | remnants/Multicollis-maximalis__cld670_yeast_complex_strain/TOMB.md
Multicollis-maximalis__cld571_crossnobis_gi       |  17 KB reclaimed    | remnants/Multicollis-maximalis__cld571_crossnobis_gi/TOMB.md
Multicollis-maximalis__cld377_hiphop_moa_sim      |  16 KB reclaimed    | remnants/Multicollis-maximalis__cld377_hiphop_moa_sim/TOMB.md
weft-hillclimb__09_weft_snapback                  |   2 KB reclaimed    | remnants/weft-hillclimb__09_weft_snapback/TOMB.md
weft-hillclimb__10_weft_dupguard                  |   2 KB reclaimed    | remnants/weft-hillclimb__10_weft_dupguard/TOMB.md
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
