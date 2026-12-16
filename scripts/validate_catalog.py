#!/usr/bin/env python3
"""Check seed catalog metadata locally (no dependency installs or network)."""
import csv
import re
from pathlib import Path, PurePosixPath

root = Path(__file__).resolve().parents[1]
required = {
    "id", "name", "category", "role", "repository", "commit", "source_path",
    "source_url", "manifest_path", "proposed_property", "status",
}
with (root / "data/seed-catalog.csv").open(newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    if set(reader.fieldnames or ()) != required:
        raise SystemExit("Unexpected CSV columns")
    rows = list(reader)

if not rows:
    raise SystemExit("Catalog is empty")
ids, pins = set(), set()
index = (root / "docs/seed-catalog.md").read_text(encoding="utf-8")
expected = []
for row in rows:
    ident = row.get("id") or "<unknown>"
    repo, commit = row["repository"], row["commit"]
    if None in row or not all(row.get(field, "").strip() for field in required):
        raise SystemExit(f"{ident}: missing field or extra column")
    if not re.fullmatch(r"SC-[0-9]{3,}", ident) or ident in ids:
        raise SystemExit(f"{ident}: invalid or duplicate identifier")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit(f"{ident}: invalid GitHub repository or commit")
    for field in ("source_path", "manifest_path"):
        path = PurePosixPath(row[field])
        if path.is_absolute() or ".." in path.parts:
            raise SystemExit(f"{ident}: invalid {field}")
    pin = (repo, commit, row["source_path"])
    if pin in pins or row["source_url"] != f"https://github.com/{repo}/blob/{commit}/{row['source_path']}":
        raise SystemExit(f"{ident}: duplicate source or mismatched pinned URL")
    expected.append(
        f"| {ident} | {row['name']} | {row['category']} | {row['role']} | "
        f"[{repo}]({row['source_url']}) | {row['proposed_property']} |"
    )
    ids.add(ident)
    pins.add(pin)

actual = [line for line in index.splitlines() if line.startswith("| SC-")]
if sorted(actual) != sorted(expected):
    for line in sorted(set(expected) ^ set(actual)):
        print(f"Catalog mismatch: {line}")
    raise SystemExit("Check Markdown rows against the CSV, including duplicate entries.")
print(f"Validated {len(rows)} distinct source pins across {len({row['repository'] for row in rows})} repositories.")
