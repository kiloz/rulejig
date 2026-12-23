#!/usr/bin/env python3
"""Index authoring rules in the legacy flat layout or the namespaced layout."""

from __future__ import annotations

import re
import sys
from pathlib import Path

PUBLIC_NAMESPACE = "rj"
CATEGORIES = ("core", "sdlc", "security", "topology", "lang", "host", "project")
NAMESPACE_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def rules_dir(root: Path) -> Path:
    return root / "rules" if (root / "rules").is_dir() else root


def detect_layout(root: Path) -> str:
    directory = rules_dir(root)
    if any(directory.glob("factory-*.mdc")):
        return "legacy"
    return "namespaced"


def parse_packs(path: Path) -> dict[str, str]:
    """Return rule id -> pack name from the restricted packs.yml subset."""
    packs: dict[str, str] = {}
    section = ""
    current_pack = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line == "namespaces:" or line == "packs:":
            section = line[:-1]
            current_pack = ""
            continue
        if section == "namespaces":
            continue
        if section != "packs":
            continue
        pack_header = re.fullmatch(r"  ([A-Za-z0-9_./-]+):", line)
        if pack_header:
            current_pack = pack_header.group(1)
            continue
        item = re.fullmatch(r"    - (\S+)", line)
        if item and current_pack:
            rule_id = item.group(1)
            if rule_id in packs:
                raise ValueError(f"duplicate pack membership for {rule_id}")
            packs[rule_id] = current_pack
            continue
        raise ValueError(f"unparsed packs.yml line: {raw}")
    return packs


def parse_namespaces(path: Path) -> dict[str, str]:
    namespaces: dict[str, str] = {}
    section = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line == "namespaces:" or line == "packs:":
            section = line[:-1]
            continue
        if section != "namespaces":
            continue
        match = re.fullmatch(r"  ([a-z0-9-]+): (public|private)", line)
        if not match:
            raise ValueError(f"unparsed namespaces line: {raw}")
        namespaces[match.group(1)] = match.group(2)
    return namespaces


def list_rules(root: Path) -> list[dict[str, str]]:
    directory = rules_dir(root)
    layout = detect_layout(root)
    rows: list[dict[str, str]] = []
    if layout == "legacy":
        for path in sorted(directory.glob("factory-*.mdc")):
            rows.append(
                {
                    "id": path.stem,
                    "sot": f"rules/{path.name}" if directory.name == "rules" else path.name,
                    "consumer": path.name,
                    "namespace": "factory",
                    "category": "legacy",
                    "visibility": "private",
                    "layout": layout,
                }
            )
        return rows

    packs_path = directory / "packs.yml"
    namespaces = parse_namespaces(packs_path) if packs_path.is_file() else {}
    for path in sorted(directory.glob("*/*/*.mdc")):
        namespace, category, filename = path.relative_to(directory).parts
        name = path.stem
        rule_id = f"{namespace}/{name}"
        sot = f"rules/{namespace}/{category}/{filename}" if directory.name == "rules" else f"{namespace}/{category}/{filename}"
        rows.append(
            {
                "id": rule_id,
                "sot": sot,
                "consumer": f"{namespace}/{filename}",
                "namespace": namespace,
                "category": category,
                "visibility": namespaces.get(namespace, "private"),
                "layout": layout,
            }
        )
    return rows


def lint_layout(root: Path) -> list[str]:
    directory = rules_dir(root)
    errors: list[str] = []
    layout = detect_layout(root)
    if layout == "legacy":
        if not list_rules(root):
            errors.append(f"no factory rules in {directory}")
        return errors

    packs_path = directory / "packs.yml"
    if not packs_path.is_file():
        errors.append(f"missing {packs_path}")
        return errors
    try:
        packs = parse_packs(packs_path)
        namespaces = parse_namespaces(packs_path)
    except ValueError as exc:
        return [str(exc)]

    if PUBLIC_NAMESPACE not in namespaces or namespaces[PUBLIC_NAMESPACE] != "public":
        errors.append("packs.yml must mark namespace rj as public")

    rows = list_rules(root)
    if not rows:
        errors.append(f"no namespaced rules in {directory}")
        return errors

    seen: set[str] = set()
    for row in rows:
        namespace = row["namespace"]
        category = row["category"]
        name = row["id"].split("/", 1)[1]
        if not NAMESPACE_RE.fullmatch(namespace):
            errors.append(f"{row['sot']}: namespace must be rj or a GitHub org/user login")
        if namespace not in namespaces:
            errors.append(f"{row['sot']}: namespace {namespace} is missing from packs.yml")
        if category not in CATEGORIES:
            errors.append(f"{row['sot']}: unknown category {category}")
        if not NAME_RE.fullmatch(name):
            errors.append(f"{row['sot']}: rule name must be lowercase kebab-case")
        if row["id"] in seen:
            errors.append(f"duplicate rule id {row['id']}")
        seen.add(row["id"])
        if row["id"] not in packs:
            errors.append(f"{row['id']} is missing from packs.yml")
        if namespace == PUBLIC_NAMESPACE and row["visibility"] != "public":
            errors.append(f"{row['id']} is public but packs.yml does not mark rj public")
        if namespace != PUBLIC_NAMESPACE and row["visibility"] != "private":
            errors.append(f"{row['id']} must stay private under its GitHub owner namespace")

    for rule_id in packs:
        if rule_id not in seen:
            errors.append(f"packs.yml lists missing rule {rule_id}")
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    command = sys.argv[2] if len(sys.argv) > 2 else "list"
    if command == "layout":
        print(detect_layout(root))
        return 0
    if command == "lint-layout":
        errors = lint_layout(root)
        for error in errors:
            print(error, file=sys.stderr)
        return 1 if errors else 0
    for row in list_rules(root):
        print(
            "\t".join(
                [
                    row["id"],
                    row["sot"],
                    row["consumer"],
                    row["namespace"],
                    row["category"],
                    row["visibility"],
                    row["layout"],
                ]
            )
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
