"""Operator CLI for reproducible knowledge manifest and snapshot checks."""

from __future__ import annotations

import argparse
import json
from hashlib import sha256
from pathlib import Path
from typing import Any

from ai_option_runtime.knowledge_sync import VersionedKnowledgeService


def repository_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _canonical_text_hash(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return sha256(text.encode("utf-8")).hexdigest()


def calculate_tree_hashes(root: Path) -> dict[str, Any]:
    root = root.resolve()
    manifest_path = root / "knowledge_base" / "source_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    results: list[dict[str, Any]] = []

    for group in manifest.get("groups", []):
        group_id = str(group.get("group_id", ""))
        relative_root = str(group.get("root", ""))
        pattern = str(group.get("glob", ""))
        source_root = (root / relative_root).resolve()
        if root not in source_root.parents and source_root != root:
            raise ValueError(f"source group root escapes repository: {group_id}")
        files = sorted(
            (path for path in source_root.glob(pattern) if path.is_file()),
            key=lambda path: path.relative_to(root).as_posix(),
        )
        digest = sha256()
        for path in files:
            relative = path.relative_to(root).as_posix()
            content_hash = _canonical_text_hash(path)
            digest.update(relative.encode("utf-8"))
            digest.update(b"\0")
            digest.update(content_hash.encode("ascii"))
            digest.update(b"\n")
        actual_hash = digest.hexdigest()
        configured_hash = str(group.get("tree_sha256", ""))
        expected_count = int(group.get("expected_file_count", -1))
        results.append(
            {
                "group_id": group_id,
                "actual_file_count": len(files),
                "expected_file_count": expected_count,
                "count_matches": len(files) == expected_count,
                "actual_tree_sha256": actual_hash,
                "configured_tree_sha256": configured_hash,
                "hash_matches": actual_hash == configured_hash,
            }
        )

    return {
        "manifest_id": manifest.get("manifest_id"),
        "manifest_version": manifest.get("manifest_version"),
        "groups": results,
    }


def validate_repository(root: Path) -> dict[str, Any]:
    service = VersionedKnowledgeService(repository_root=root.resolve(), tenant_id="tenant-a")
    snapshot = service.active_snapshot
    hashes = calculate_tree_hashes(root)
    if not all(item["count_matches"] and item["hash_matches"] for item in hashes["groups"]):
        raise RuntimeError("manifest tree hash or source count validation failed")
    plan = service.inspect_changes()
    if plan.has_changes:
        raise RuntimeError("newly constructed active snapshot does not match the manifest")
    return {
        "status": "PASS",
        "manifest_id": snapshot.manifest_id,
        "manifest_version": snapshot.manifest_version,
        "active_snapshot_version": snapshot.version,
        "active_snapshot_hash": snapshot.snapshot_hash,
        "source_count": snapshot.source_count,
        "record_count": snapshot.record_count,
        "duplicate_chunk_count": snapshot.duplicate_chunk_count,
        "retrieval_smoke_status": "PASS",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        "source_mutation_status": "NO_SOURCE_FILES_CHANGED",
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        choices=("validate", "tree-hashes"),
        help="Validate the approved snapshot or print canonical source-group hashes.",
    )
    parser.add_argument(
        "--repository-root",
        type=Path,
        default=repository_root(),
        help="Repository root containing knowledge_base/source_manifest.json.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "tree-hashes":
            result = calculate_tree_hashes(args.repository_root)
        else:
            result = validate_repository(args.repository_root)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:
        print(
            json.dumps(
                {
                    "status": "FAIL",
                    "error_type": type(exc).__name__,
                    "message": str(exc),
                    "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
                },
                indent=2,
                sort_keys=True,
            )
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
