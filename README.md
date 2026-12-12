# thegraveyard

**Minimum Effective Archives (MEAs) and Cross-Project Synthesis Knowledge Base ("The Crypt", `crypt/`) for killed and parked research repositories.**

`thegraveyard` prevents local and GitHub repository bloat by compacting killed projects into dense, lossless-in-substance technical tombs (`tombs/<repo>/TOMB.md` + verbatim `KILL_REPORT.md`) and harvested sub-track remnants (`remnants/<parent>__<track>/`) before flagging dead whole repositories for deletion. Its companion **The Crypt ([`crypt/INDEX.md`](crypt/INDEX.md))** distills the set of verified truths across all corpses—cross-tomb failure laws, salvaged primitives, pairwise interactions, and concrete recombination syntheses (*what these dead engines can do if combined differently*).

## Quick Check (Graveyard Scanner)

```bash
python3 scripts/scan_graveyard.py
# Or machine-readable JSON:
python3 scripts/scan_graveyard.py --json
```

## Key Locations

- [`DELETION_QUEUE.md`](DELETION_QUEUE.md) — Compact 1-line-per-item deletion queues for flagged repositories and killed/parked sub-tracks, `DELETED_LOCAL` history, exclusions, and archive-only ledgers.
- [`GRAVEYARD_MANIFEST.json`](GRAVEYARD_MANIFEST.json) — Machine-readable registry of `tombs`, `remnants`, `exclusions`, compacted `HEAD` SHAs, byte counts, and deletion flags (for both repos and deletable tracks).
- [`crypt/INDEX.md`](crypt/INDEX.md) — **The Crypt**: Cross-Tomb Laws (`L01`–`L08`), Recombination Syntheses (`S01`–`S10`), Pairwise Matrix, Primitives Catalog, Carbon Meditator Reflection (`MEDITATIONS.md`), and per-corpse interaction pages.
- [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) — Graveyard Keeper & Meditator protocol, always-report rule, and 7-section MEA specification.
- [`scripts/scan_graveyard.py`](scripts/scan_graveyard.py) — Read-only scanner auditing `/home/oliver/code` against `GRAVEYARD_MANIFEST.json` and `crypt/interactions/`.
- `tombs/<repo>/` — Compacted `TOMB.md` and verbatim `KILL_REPORT.md` for whole killed repositories.
- `remnants/<parent>__<track>/` — Compacted `TOMB.md` and kill/drop notice for killed sub-tracks inside active multi-workspace repositories (`weft-hillclimb`, `Multicollis-maximalis`).
