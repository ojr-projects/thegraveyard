#!/usr/bin/env python3
"""Read-only Graveyard Keeper & Meditator scanner for /home/oliver/code.

Audits sibling git repositories against GRAVEYARD_MANIFEST.json:
  1. Verifies existing tombs (tombs/<repo>/TOMB.md + KILL_REPORT.md present and non-empty).
  2. Verifies harvested sub-track remnants (remnants/<id>/TOMB.md + source notice if present).
  3. Reports all repos currently FLAGGED_FOR_DELETION, recoverable disk space,
     DELETED_LOCAL reclaimed space, and any git HEAD drift since compaction.
  4. Detects newly killed whole-repo candidates (top-level KILL_REPORT.md) and
     new unharvested sub-workspace KILL_REPORT.md files.
  5. Audits Graveyard Meditator Wikipedia coverage (wiki/INDEX.md and
     wiki/interactions/<id>.md for every tomb + remnant) and flags
     FRESH_DEAD_UNMEDITATED items as high priority.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "target",
    ".pytest_cache",
}


def human_bytes(num_bytes: int) -> str:
    value = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024.0 or unit == "TB":
            if unit in ("B", "KB"):
                return f"{int(round(value))} {unit}"
            return f"{value:.2f} {unit}"
        value /= 1024.0
    return f"{num_bytes} B"


def git_head_sha(repo_dir: Path) -> str | None:
    res = subprocess.run(
        ["git", "-C", str(repo_dir), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return None
    return res.stdout.strip()


def git_origin_url(repo_dir: Path) -> str | None:
    res = subprocess.run(
        ["git", "-C", str(repo_dir), "remote", "get-url", "origin"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return None
    return res.stdout.strip() or None


def dir_size_bytes(path: Path) -> int:
    res = subprocess.run(
        ["du", "-sb", str(path)],
        capture_output=True,
        text=True,
    )
    if res.returncode == 0 and res.stdout.strip():
        try:
            return int(res.stdout.split()[0])
        except ValueError:
            pass
    total = 0
    for item in path.rglob("*"):
        if item.is_file() and not item.is_symlink():
            try:
                total += item.stat().st_size
            except OSError:
                pass
    return total


def find_subworkspace_kill_reports(repo_dir: Path, max_depth: int = 4) -> list[str]:
    hits: list[str] = []
    base_parts = len(repo_dir.parts)
    for p in repo_dir.rglob("*"):
        if len(p.parts) - base_parts > max_depth:
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.parent == repo_dir:
            continue
        if p.is_file() and "kill" in p.name.lower() and "report" in p.name.lower():
            hits.append(str(p.relative_to(repo_dir)))
    return sorted(hits)


def scan(graveyard_root: Path, code_root: Path) -> dict[str, Any]:
    manifest_path = graveyard_root / "GRAVEYARD_MANIFEST.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {"schema_version": 1, "tombs": {}, "remnants": {}, "exclusions": {}}

    tombs_cfg: dict[str, Any] = manifest.get("tombs", {})
    remnants_cfg: dict[str, Any] = manifest.get("remnants", {})
    exclusions_cfg: dict[str, Any] = manifest.get("exclusions", {})

    sibling_repos: dict[str, Path] = {}
    if code_root.exists():
        for d in sorted(code_root.iterdir()):
            if d.is_dir() and d != graveyard_root and (d / ".git").exists():
                sibling_repos[d.name] = d

    flagged_for_deletion: list[dict[str, Any]] = []
    local_gone_ready_to_mark: list[dict[str, Any]] = []
    deleted_local_tombs: list[dict[str, Any]] = []
    other_tomb_states: list[dict[str, Any]] = []
    tomb_integrity_errors: list[str] = []

    for repo_name, entry in sorted(tombs_cfg.items()):
        tomb_dir = graveyard_root / "tombs" / repo_name
        tomb_md = tomb_dir / "TOMB.md"
        expected_files = entry.get(
            "tomb_files",
            [f"tombs/{repo_name}/TOMB.md", f"tombs/{repo_name}/KILL_REPORT.md"],
        )
        tomb_ok = tomb_md.is_file() and tomb_md.stat().st_size > 0
        if not tomb_ok:
            tomb_integrity_errors.append(f"tomb/{repo_name}: missing or empty tombs/{repo_name}/TOMB.md")
        all_ok = tomb_ok
        for rf in expected_files:
            fp = graveyard_root / rf
            if not fp.is_file() or fp.stat().st_size == 0:
                all_ok = False
                if rf != f"tombs/{repo_name}/TOMB.md":
                    tomb_integrity_errors.append(f"tomb/{repo_name}: missing or empty {rf}")

        tomb_bytes = dir_size_bytes(tomb_dir) if tomb_dir.exists() else 0
        status = entry.get("status", "UNKNOWN")
        repo_dir = sibling_repos.get(repo_name)
        exists_locally = repo_dir is not None and repo_dir.exists()

        record: dict[str, Any] = {
            "repo": repo_name,
            "status": status,
            "local_path": str(code_root / repo_name),
            "exists_locally": exists_locally,
            "remote_url": entry.get("remote_url"),
            "compacted_head_sha": entry.get("head_sha"),
            "tomb_path": f"tombs/{repo_name}/TOMB.md",
            "tomb_verified": all_ok,
            "tomb_bytes": tomb_bytes,
            "recorded_source_bytes": entry.get("source_bytes", 0),
        }

        if status == "FLAGGED_FOR_DELETION":
            if exists_locally and repo_dir is not None:
                live_sha = git_head_sha(repo_dir)
                live_bytes = dir_size_bytes(repo_dir)
                sha_drift = bool(
                    entry.get("head_sha")
                    and live_sha
                    and live_sha != entry.get("head_sha")
                )
                record["live_head_sha"] = live_sha
                record["live_source_bytes"] = live_bytes
                record["sha_drift"] = sha_drift
                flagged_for_deletion.append(record)
            else:
                local_gone_ready_to_mark.append(record)
        elif status == "DELETED_LOCAL":
            record["deleted_local_at"] = entry.get("deleted_local_at")
            deleted_local_tombs.append(record)
        else:
            other_tomb_states.append(record)

    flagged_for_deletion.sort(key=lambda r: (-r["live_source_bytes"], r["repo"]))

    # Audit harvested remnants & deletable tracks
    remnants_report: list[dict[str, Any]] = []
    flagged_tracks_for_deletion: list[dict[str, Any]] = []
    local_gone_tracks_ready_to_mark: list[dict[str, Any]] = []
    deleted_local_tracks: list[dict[str, Any]] = []
    archived_sub_kills: set[tuple[str, str]] = set()
    for rem_id, entry in sorted(remnants_cfg.items()):
        rem_dir = graveyard_root / "remnants" / rem_id
        rem_files = entry.get("tomb_files", [f"remnants/{rem_id}/TOMB.md"])
        ok = (rem_dir / "TOMB.md").is_file() and (rem_dir / "TOMB.md").stat().st_size > 0
        if not ok:
            tomb_integrity_errors.append(f"remnant/{rem_id}: missing or empty remnants/{rem_id}/TOMB.md")
        for rf in rem_files:
            fp = graveyard_root / rf
            if not fp.is_file() or fp.stat().st_size == 0:
                ok = False
                if rf != f"remnants/{rem_id}/TOMB.md":
                    tomb_integrity_errors.append(f"remnant/{rem_id}: missing or empty {rf}")
        rem_bytes = dir_size_bytes(rem_dir) if rem_dir.exists() else 0
        parent_repo = entry.get("parent_repo")
        subpath = entry.get("source_subpath", "")
        if parent_repo and subpath:
            for marker in ("KILL_REPORT.md", "PARKED.md", "DROPPED.md", "UTILITY_ONLY.md"):
                archived_sub_kills.add((parent_repo, f"{subpath}/{marker}"))

        status = entry.get("status", "TRACK_REMNANT_ARCHIVED")
        deletable = bool(entry.get("deletable", False))
        track_local_path = str(code_root / parent_repo / subpath) if (parent_repo and subpath and deletable) else None
        track_dir = (code_root / parent_repo / subpath) if (parent_repo and subpath and deletable) else None
        exists_locally = bool(track_dir is not None and track_dir.exists())

        rec = {
            "id": rem_id,
            "parent_repo": parent_repo,
            "source_subpath": subpath,
            "local_path": track_local_path,
            "deletable": deletable,
            "exists_locally": exists_locally,
            "status": status,
            "tomb_path": f"remnants/{rem_id}/TOMB.md",
            "tomb_verified": ok,
            "tomb_bytes": rem_bytes,
            "source_bytes": entry.get("source_bytes", 0),
            "kill_category": entry.get("kill_category"),
            "runtime_dep_warning": entry.get("runtime_dep_warning"),
        }
        remnants_report.append(rec)

        if status == "FLAGGED_FOR_DELETION":
            if exists_locally and track_dir is not None:
                rec_copy = dict(rec)
                rec_copy["live_source_bytes"] = dir_size_bytes(track_dir)
                flagged_tracks_for_deletion.append(rec_copy)
            else:
                local_gone_tracks_ready_to_mark.append(dict(rec))
        elif status == "DELETED_LOCAL":
            rec_copy = dict(rec)
            rec_copy["deleted_local_at"] = entry.get("deleted_local_at")
            deleted_local_tracks.append(rec_copy)

    flagged_tracks_for_deletion.sort(key=lambda r: (-r["live_source_bytes"], r["id"]))

    pending_compaction: list[dict[str, Any]] = []
    pending_remnant_compaction: list[dict[str, Any]] = []
    parked_notices: list[dict[str, Any]] = []
    subworkspace_kills: list[dict[str, Any]] = []
    exclusions_report: list[dict[str, Any]] = []

    for repo_name, repo_dir in sorted(sibling_repos.items()):
        has_top_kill = (repo_dir / "KILL_REPORT.md").is_file()
        has_parked = (repo_dir / "PARKED.md").is_file()
        sub_kills = find_subworkspace_kill_reports(repo_dir)

        if has_top_kill or has_parked:
            if repo_name in tombs_cfg:
                pass
            elif repo_name in exclusions_cfg:
                exclusions_report.append(
                    {
                        "repo": repo_name,
                        "local_path": str(repo_dir),
                        "category": exclusions_cfg[repo_name].get("category", "excluded"),
                        "reason": exclusions_cfg[repo_name].get("reason", ""),
                        "source_bytes": dir_size_bytes(repo_dir),
                    }
                )
            else:
                marker_path = repo_dir / ("KILL_REPORT.md" if has_top_kill else "PARKED.md")
                pending_compaction.append(
                    {
                        "repo": repo_name,
                        "local_path": str(repo_dir),
                        "remote_url": git_origin_url(repo_dir),
                        "head_sha": git_head_sha(repo_dir),
                        "source_bytes": dir_size_bytes(repo_dir),
                        "kill_report": str(marker_path),
                    }
                )

        if sub_kills and repo_name not in tombs_cfg:
            excl = exclusions_cfg.get(repo_name, {})
            unharvested = [sk for sk in sub_kills if (repo_name, sk) not in archived_sub_kills]
            for sk in unharvested:
                pending_remnant_compaction.append(
                    {
                        "parent_repo": repo_name,
                        "kill_report_rel": sk,
                        "full_path": str(repo_dir / sk),
                    }
                )
            subworkspace_kills.append(
                {
                    "repo": repo_name,
                    "local_path": str(repo_dir),
                    "subworkspace_kill_reports": sub_kills,
                    "unharvested_kill_reports": unharvested,
                    "category": excl.get("category", "multi_workspace"),
                    "reason": excl.get("reason", "Active repo with sub-workspace kill report(s)"),
                }
            )

    seen_excl = {e["repo"] for e in exclusions_report} | {e["repo"] for e in parked_notices} | {e["repo"] for e in subworkspace_kills}
    for repo_name, excl in sorted(exclusions_cfg.items()):
        if repo_name not in seen_excl:
            repo_dir = sibling_repos.get(repo_name)
            exclusions_report.append(
                {
                    "repo": repo_name,
                    "local_path": str(repo_dir) if repo_dir else None,
                    "category": excl.get("category", "excluded"),
                    "reason": excl.get("reason", ""),
                    "source_bytes": dir_size_bytes(repo_dir) if repo_dir else None,
                }
            )

    # Audit Graveyard Meditator Wikipedia coverage
    wiki_dir = graveyard_root / "wiki"
    wiki_index_ok = (wiki_dir / "INDEX.md").is_file() and (wiki_dir / "INDEX.md").stat().st_size > 0
    all_corpse_ids = sorted(list(tombs_cfg.keys()) + list(remnants_cfg.keys()))
    fresh_dead_unmeditated: list[str] = []
    meditated_count = 0
    for cid in all_corpse_ids:
        page = wiki_dir / "interactions" / f"{cid}.md"
        if page.is_file() and page.stat().st_size > 0:
            meditated_count += 1
        else:
            fresh_dead_unmeditated.append(cid)

    total_reclaimable_bytes = sum(r["live_source_bytes"] for r in flagged_for_deletion)
    total_reclaimed_bytes = sum(int(r.get("recorded_source_bytes") or 0) for r in deleted_local_tombs)
    total_reclaimable_track_bytes = sum(r["live_source_bytes"] for r in flagged_tracks_for_deletion)
    total_reclaimed_track_bytes = sum(int(r.get("source_bytes") or 0) for r in deleted_local_tracks)
    total_tomb_bytes = sum(
        r["tomb_bytes"] for r in flagged_for_deletion + local_gone_ready_to_mark + deleted_local_tombs + other_tomb_states
    )
    total_remnant_bytes = sum(r["tomb_bytes"] for r in remnants_report)
    wiki_bytes = dir_size_bytes(wiki_dir) if wiki_dir.exists() else 0

    return {
        "graveyard_root": str(graveyard_root),
        "code_root": str(code_root),
        "flagged_for_deletion_count": len(flagged_for_deletion),
        "flagged_tracks_for_deletion_count": len(flagged_tracks_for_deletion),
        "deleted_local_count": len(deleted_local_tombs),
        "deleted_local_tracks_count": len(deleted_local_tracks),
        "remnants_count": len(remnants_report),
        "total_reclaimable_bytes": total_reclaimable_bytes,
        "total_reclaimable_human": human_bytes(total_reclaimable_bytes),
        "total_reclaimed_bytes": total_reclaimed_bytes,
        "total_reclaimed_human": human_bytes(total_reclaimed_bytes),
        "total_reclaimable_track_bytes": total_reclaimable_track_bytes,
        "total_reclaimable_track_human": human_bytes(total_reclaimable_track_bytes),
        "total_reclaimed_track_bytes": total_reclaimed_track_bytes,
        "total_reclaimed_track_human": human_bytes(total_reclaimed_track_bytes),
        "total_tomb_bytes": total_tomb_bytes,
        "total_tomb_human": human_bytes(total_tomb_bytes),
        "total_remnant_bytes": total_remnant_bytes,
        "total_remnant_human": human_bytes(total_remnant_bytes),
        "wiki_bytes": wiki_bytes,
        "wiki_human": human_bytes(wiki_bytes),
        "flagged_for_deletion": flagged_for_deletion,
        "flagged_tracks_for_deletion": flagged_tracks_for_deletion,
        "local_gone_ready_to_mark": local_gone_ready_to_mark,
        "local_gone_tracks_ready_to_mark": local_gone_tracks_ready_to_mark,
        "deleted_local_tombs": deleted_local_tombs,
        "deleted_local_tracks": deleted_local_tracks,
        "other_tomb_states": other_tomb_states,
        "remnants": remnants_report,
        "pending_compaction": pending_compaction,
        "pending_remnant_compaction": pending_remnant_compaction,
        "tomb_integrity_errors": tomb_integrity_errors,
        "exclusions": exclusions_report,
        "parked_notices": parked_notices,
        "subworkspace_kills": subworkspace_kills,
        "wiki_index_ok": wiki_index_ok,
        "wiki_meditated_count": meditated_count,
        "wiki_total_corpses": len(all_corpse_ids),
        "fresh_dead_unmeditated": fresh_dead_unmeditated,
    }


def print_human_report(report: dict[str, Any]) -> None:
    print("=" * 72)
    print("GRAVEYARD KEEPER & MEDITATOR REPORT")
    print(f"Code root      : {report['code_root']}")
    print(f"Graveyard root : {report['graveyard_root']}")
    print("=" * 72)

    flagged = report["flagged_for_deletion"]
    print(
        f"\n[1] FLAGGED REPOS FOR DELETION ({len(flagged)} repos | "
        f"reclaimable: {report['total_reclaimable_human']} | "
        f"tomb size: {report['total_tomb_human']})"
    )
    if not flagged:
        print("  (none)")
    else:
        for r in flagged:
            drift = " [DRIFT]" if r.get("sha_drift") else ""
            err = "" if r.get("tomb_verified") else " [ERR]"
            print(
                f"{r['repo']} | {human_bytes(r['live_source_bytes'])} | "
                f"{r['local_path']} | {r.get('remote_url')} | {r['tomb_path']}{drift}{err}"
            )

    ftracks = report["flagged_tracks_for_deletion"]
    print(
        f"\n[2] FLAGGED TRACKS FOR DELETION ({len(ftracks)} tracks | "
        f"reclaimable: {report['total_reclaimable_track_human']})"
    )
    if not ftracks:
        print("  (none)")
    else:
        for r in ftracks:
            err = "" if r.get("tomb_verified") else " [ERR]"
            dep = f" [DEP: {r['runtime_dep_warning']}]" if r.get("runtime_dep_warning") else ""
            print(
                f"{r['id']} | {human_bytes(r['live_source_bytes'])} | "
                f"{r['local_path']} | {r['tomb_path']}{dep}{err}"
            )

    if report["local_gone_ready_to_mark"] or report["local_gone_tracks_ready_to_mark"]:
        n_gone = len(report["local_gone_ready_to_mark"]) + len(report["local_gone_tracks_ready_to_mark"])
        print(f"\n[3] LOCALLY DELETED — UPDATE MANIFEST TO DELETED_LOCAL ({n_gone})")
        for r in report["local_gone_ready_to_mark"]:
            print(f"  - [REPO] {r['repo']} (missing at {r['local_path']}, tomb={r['tomb_path']})")
        for r in report["local_gone_tracks_ready_to_mark"]:
            print(f"  - [TRACK] {r['id']} (missing at {r['local_path']}, tomb={r['tomb_path']})")

    deleted = report["deleted_local_tombs"]
    dtracks = report["deleted_local_tracks"]
    print(
        f"\n[4] DELETED_LOCAL (TOMBS PRESERVED: {len(deleted)} repos / {report['total_reclaimed_human']} | "
        f"{len(dtracks)} tracks / {report['total_reclaimed_track_human']})"
    )
    if not deleted and not dtracks:
        print("  (none)")
    else:
        for r in deleted:
            print(
                f"{r['repo']} | {human_bytes(r['recorded_source_bytes'])} reclaimed | "
                f"{r['tomb_path']}"
            )
        for r in dtracks:
            print(
                f"{r['id']} | {human_bytes(r['source_bytes'])} reclaimed | "
                f"{r['tomb_path']}"
            )

    print(
        f"\n[5] PENDING COMPACTION: {len(report['pending_compaction'])} whole-repo | "
        f"{len(report['pending_remnant_compaction'])} sub-workspace kill reports"
    )
    for r in report["pending_compaction"]:
        print(
            f"  - [WHOLE REPO] {r['repo']}: {human_bytes(r['source_bytes'])} | "
            f"HEAD={str(r.get('head_sha') or '')[:7]} | {r['kill_report']}"
        )
    for r in report["pending_remnant_compaction"]:
        print(f"  - [SUB-WORKSPACE] {r['parent_repo']}: {r['kill_report_rel']}")

    rems = report["remnants"]
    ledgers = [r for r in rems if not r.get("deletable")]
    print(
        f"\n[6] HARVESTED TRACK REMNANTS ({len(rems)} total: "
        f"{len(ftracks)} flagged, {len(dtracks)} deleted, {len(ledgers)} archive-only ledgers | "
        f"remnant archive size: {report['total_remnant_human']})"
    )
    for r in ledgers:
        integrity_note = "" if r.get("tomb_verified") else " [ERR]"
        print(
            f"{r['id']} | {r['kill_category']} | {human_bytes(r['source_bytes'])} -> "
            f"{human_bytes(r['tomb_bytes'])} | {r['tomb_path']}{integrity_note}"
        )

    if report["tomb_integrity_errors"]:
        print(f"\n[!] INTEGRITY ERRORS ({len(report['tomb_integrity_errors'])})")
        for err in report["tomb_integrity_errors"]:
            print(f"  - {err}")

    print(
        f"\n[7] GRAVEYARD MEDITATOR WIKI COVERAGE: "
        f"{report['wiki_meditated_count']}/{report['wiki_total_corpses']} corpses meditated | "
        f"index={'OK' if report['wiki_index_ok'] else 'MISSING'} | size={report['wiki_human']}"
    )
    if report["fresh_dead_unmeditated"]:
        print(
            f"  [HIGH PRIORITY] FRESH_DEAD_UNMEDITATED ({len(report['fresh_dead_unmeditated'])}): "
            + ", ".join(report["fresh_dead_unmeditated"])
        )
    else:
        print("  All tombs and remnants have verified interaction pages in wiki/interactions/.")

    print("\n[8] EXCLUDED / EDGE CASES (NOT FLAGGED FOR DELETION)")
    for e in report["exclusions"]:
        sz = human_bytes(e["source_bytes"]) if e.get("source_bytes") is not None else "n/a"
        print(f"  - {e['repo']} [{e['category']}] ({sz}): {e['reason']}")
    for s in report["subworkspace_kills"]:
        unh = f" | unharvested={len(s['unharvested_kill_reports'])}" if s["unharvested_kill_reports"] else " (all harvested)"
        print(
            f"  - {s['repo']} [{s['category']}]: sub-workspace kill reports = "
            f"{', '.join(s['subworkspace_kill_reports'])}{unh}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan /home/oliver/code for Graveyard Keeper & Meditator status.")
    parser.add_argument(
        "--code-root",
        type=Path,
        default=None,
        help="Root directory containing git repos (defaults to parent of thegraveyard).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON instead of human-readable report.",
    )
    args = parser.parse_args()

    graveyard_root = Path(__file__).resolve().parent.parent
    code_root = args.code_root.resolve() if args.code_root else graveyard_root.parent

    report = scan(graveyard_root, code_root)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human_report(report)

    has_errors = bool(report["tomb_integrity_errors"])
    return 1 if has_errors else 0


if __name__ == "__main__":
    sys.exit(main())
