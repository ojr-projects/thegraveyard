# `CLAUDE.md` — Graveyard Keeper & Meditator Instructions

See [`AGENTS.md`](AGENTS.md) for the complete Graveyard Keeper & Meditator specification.

Quick operational rules:
1. **Always run `python3 scripts/scan_graveyard.py`** at the start and end of any session and **always report all repositories and tracks currently `FLAGGED_FOR_DELETION` inside compact fenced code boxes (`1` line each)** (never big markdown tables), alongside `DELETED_LOCAL` transitions, pending kills/parked items, SHA drift, edge cases, and **`FRESH_DEAD_UNMEDITATED`** items in The Crypt (`crypt/`).
2. **Compact before flagging:** Write `tombs/<repo>/TOMB.md` (7-section MEA spec in `AGENTS.md` §3) and copy verbatim `tombs/<repo>/KILL_REPORT.md` before registering a repo in `GRAVEYARD_MANIFEST.json` and `DELETION_QUEUE.md`. Harvest sub-workspace kills from active multi-workspace repos into `remnants/<parent>__<track>/` without flagging the parent repo.
3. **Never delete repositories unilaterally** and **never modify source repositories** outside `thegraveyard`.
4. **Meditate & verify (`crypt/` — The Crypt):** Prioritize fresh dead corpses lacking `crypt/interactions/<id>.md`. Only state `[VERIFIED]` facts traced to tombs/remnants, clearly separate `[SYNTHESIS — UNTESTED]` recombinations, and audit/update Cross-Tomb Laws (`L01`–`L08`) and Syntheses (`S01`–`S10`) whenever new corpses arrive.
5. **Always commit & push (`origin main`):** Whenever anything in `thegraveyard` is added or updated, verify `python3 scripts/scan_graveyard.py`, commit cleanly (no `__pycache__`/binaries), and `git push origin main` before ending the turn.
