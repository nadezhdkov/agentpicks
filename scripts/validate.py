"""Validate every catalog entry: schema, file layout, licence rules and review consistency.

Usage: python scripts/validate.py [catalog_dir]
Exit status 0 when every entry passes, 1 otherwise. Stdlib plus jsonschema and PyYAML (requirements.txt).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "entry.schema.json"

# Copying upstream files is allowed only under these licences (docs/curation/policy.md §5).
COPY_ALLOWLIST = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "CC0-1.0"}

# Folder under catalog/ for each entry type.
TYPE_FOLDERS = {
    "skill": "skills",
    "plugin": "plugins",
    "marketplace": "marketplaces",
    "mcp-server": "mcp-servers",
    "agent": "agents",
    "hook": "hooks",
    "command": "commands",
    "tool": "tools",
}

REVIEWED_STATUSES = {"listed", "recommended", "featured"}


def rel(path: Path) -> str:
    """Path shown in messages: relative to the repository when possible."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def find_entries(catalog: Path) -> list[Path]:
    return sorted(catalog.rglob("*.yaml"))


def check_entry(path: Path, entry: dict, validator: jsonschema.Draft202012Validator, catalog: Path) -> list[str]:
    """Return the problems found in one entry (an empty list means it passes)."""
    problems: list[str] = []

    for error in sorted(validator.iter_errors(entry), key=lambda e: list(e.path)):
        where = ".".join(str(p) for p in error.path) or "<root>"
        problems.append(f"schema: {where}: {error.message}")
    if problems:
        return problems  # the checks below assume a well-formed record

    if path.stem != entry["id"]:
        problems.append(f"file name {path.name} does not match id {entry['id']}")

    expected_folder = TYPE_FOLDERS[entry["type"]]
    if path.parent.relative_to(catalog).as_posix() != expected_folder:
        problems.append(f"type {entry['type']} must live in catalog/{expected_folder}/")

    license_ = entry["license"]
    should_copy = license_["spdx"] in COPY_ALLOWLIST
    if license_["copy_allowed"] != should_copy:
        problems.append(
            f"license.copy_allowed is {license_['copy_allowed']} but {license_['spdx']} "
            f"{'is' if should_copy else 'is not'} on the copy allowlist"
        )
    if entry["distribution"] == "vendored" and not license_["copy_allowed"]:
        problems.append("distribution vendored needs a licence that allows copying")

    if entry["review"]["status"] in REVIEWED_STATUSES:
        for field in ("reviewed_commit",):
            if not entry["source"][field]:
                problems.append(f"review status {entry['review']['status']} needs source.{field}")
        for field in ("reviewer", "date", "score"):
            if entry["review"][field] is None:
                problems.append(f"review status {entry['review']['status']} needs review.{field}")

    return problems


def check_catalog(catalog: Path) -> list[str]:
    """Return every problem in the catalog, including cross-entry ones."""
    schema = load_schema()
    jsonschema.Draft202012Validator.check_schema(schema)
    validator = jsonschema.Draft202012Validator(schema)

    problems: list[str] = []
    seen_ids: dict[str, Path] = {}
    seen_sources: dict[tuple[str, str], Path] = {}

    for path in find_entries(catalog):
        rel_path = rel(path)
        try:
            entry = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            problems.append(f"{rel_path}: not valid YAML: {exc}")
            continue
        if not isinstance(entry, dict):
            problems.append(f"{rel_path}: must be a mapping")
            continue

        for problem in check_entry(path, entry, validator, catalog):
            problems.append(f"{rel_path}: {problem}")

        entry_id = entry.get("id")
        if entry_id in seen_ids:
            problems.append(f"{rel_path}: duplicate id {entry_id} (also {rel(seen_ids[entry_id])})")
        elif entry_id:
            seen_ids[entry_id] = path

        source = entry.get("source") or {}
        key = (source.get("repository", ""), source.get("path", ""))
        if key[0] and key in seen_sources:
            problems.append(f"{rel_path}: same upstream {key[0]} {key[1]} as {rel(seen_sources[key])}")
        elif key[0]:
            seen_sources[key] = path

    return problems


def main(argv: list[str]) -> int:
    catalog = Path(argv[1]).resolve() if len(argv) > 1 else ROOT / "catalog"
    entries = find_entries(catalog)
    problems = check_catalog(catalog)
    for problem in problems:
        print(f"FAIL {problem}")
    print(f"{len(entries)} entries checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
