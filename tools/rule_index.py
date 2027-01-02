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
PROCESS_PACKS_SINCE = (0, 4, 12)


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


def packs_path(root: Path) -> Path:
    return rules_dir(root) / "packs.yml"


def known_packs(root: Path) -> set[str]:
    path = packs_path(root)
    if not path.is_file():
        return {"always"}
    names = {"always"}
    section = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if line == "packs:":
            section = "packs"
            continue
        if line in {"namespaces:", "packs:"}:
            section = line[:-1]
            continue
        if section != "packs":
            continue
        header = re.fullmatch(r"  ([A-Za-z0-9_./-]+):", line)
        if header:
            names.add(header.group(1))
    return names


def parse_config(path: Path) -> list[str]:
    """Return pack names from the restricted .rulejig/config.yml subset."""
    packs: list[str] = []
    section = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line.startswith("pin:"):
            continue
        if line == "packs:":
            section = "packs"
            continue
        if line == "process:":
            section = "process"
            continue
        if line == "private:":
            section = "private"
            continue
        item = re.fullmatch(r"  - (\S+)", line)
        if item and section == "packs":
            packs.append(item.group(1))
            continue
        if item and section == "process":
            continue
        if section == "private" and (
            re.fullmatch(r"  - org: \S+", line) or re.fullmatch(r"  - \S+", line)
        ):
            continue
        if re.fullmatch(r"[A-Za-z0-9_./-]+:.*", line):
            section = ""
            continue
        raise ValueError(f"unparsed config.yml line: {raw}")
    return packs


def version_tuple(version: str) -> tuple[int, int, int]:
    parts = version.lstrip("v").split(".")
    nums = [int(part) for part in parts[:3]]
    while len(nums) < 3:
        nums.append(0)
    return nums[0], nums[1], nums[2]


def process_packs_enabled(version: str) -> bool:
    try:
        return version_tuple(version) >= PROCESS_PACKS_SINCE
    except ValueError:
        return False


def parse_process(path: Path) -> list[str]:
    """Return process pack names from the restricted .rulejig/config.yml subset."""
    packs: list[str] = []
    section = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line.startswith("pin:"):
            continue
        if line == "packs:":
            section = "packs"
            continue
        if line == "process:":
            section = "process"
            continue
        if line == "private:":
            section = "private"
            continue
        item = re.fullmatch(r"  - (\S+)", line)
        if item and section == "process":
            packs.append(item.group(1))
            continue
        if item and section == "packs":
            continue
        if section == "private" and (
            re.fullmatch(r"  - org: \S+", line) or re.fullmatch(r"  - \S+", line)
        ):
            continue
        if re.fullmatch(r"[A-Za-z0-9_./-]+:.*", line):
            section = ""
            continue
        raise ValueError(f"unparsed config.yml line: {raw}")
    return packs


def process_packs_path(root: Path) -> Path:
    return root / "process" / "packs.yml"


def parse_process_packs(path: Path) -> dict[str, list[str]]:
    packs: dict[str, list[str]] = {}
    current = ""
    section = ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line == "packs:":
            section = "packs"
            current = ""
            continue
        if section != "packs":
            continue
        header = re.fullmatch(r"  ([A-Za-z0-9_./-]+):", line)
        if header:
            current = header.group(1)
            packs.setdefault(current, [])
            continue
        item = re.fullmatch(r"    - (\S+)", line)
        if item and current:
            packs[current].append(item.group(1))
            continue
        raise ValueError(f"unparsed process/packs.yml line: {raw}")
    return packs


def process_dest(pack: str, sot: str) -> str:
    if pack == "templates":
        return f".rulejig/process/templates/{Path(sot).name}"
    if pack == "agile":
        rel = sot[len("agile/") :] if sot.startswith("agile/") else Path(sot).name
        return f".rulejig/process/agile/{rel}"
    if pack == "issue_templates":
        return f".github/ISSUE_TEMPLATE/{Path(sot).name}"
    if pack == "license":
        return "LICENSE"
    raise ValueError(f"unknown process pack {pack}")


def selected_process_packs(root: Path, consumer: Path, version: str) -> list[str]:
    if not process_packs_enabled(version):
        return []
    path = config_path(consumer)
    if not path.is_file():
        return []
    selected = parse_process(path)
    if not selected:
        return []
    manifest = process_packs_path(root)
    if not manifest.is_file():
        raise ValueError(f"missing process/packs.yml at pin {version}")
    known = parse_process_packs(manifest)
    for pack in selected:
        if pack not in known:
            raise ValueError(f"unknown process pack {pack} at pin {version}")
    return selected


def resolve_process_files(root: Path, consumer: Path, version: str) -> list[tuple[str, str]]:
    selected = selected_process_packs(root, consumer, version)
    if not selected:
        return []
    manifest = process_packs_path(root)
    if not manifest.is_file():
        raise ValueError(f"missing process/packs.yml at pin {version}")
    known = parse_process_packs(manifest)
    rows: list[tuple[str, str]] = []
    for pack in selected:
        for sot in known[pack]:
            if not (root / sot).is_file():
                raise ValueError(f"missing process file {sot} at pin {version}")
            rows.append((sot, process_dest(pack, sot)))
    return rows


def config_path(consumer: Path) -> Path:
    return consumer / ".rulejig" / "config.yml"


def has_legacy_rules(consumer: Path) -> bool:
    rules = consumer / ".cursor" / "rules"
    return rules.is_dir() and any(rules.glob("factory-*.mdc"))


def write_upgrade_config(root: Path, consumer: Path, version: str) -> Path:
    dest = config_path(consumer)
    dest.parent.mkdir(parents=True, exist_ok=True)
    packs = sorted(name for name in known_packs(root) if name != "always")
    lines = [
        "# .rulejig/config.yml",
        f'pin: "{version}"',
        "# Generated on upgrade from 0.3.x so current packs stay installed.",
    ]
    if packs:
        lines.append("packs:")
        lines.extend(f"  - {name}" for name in packs)
    else:
        lines.append("# No packs selected. Core rules only.")
    dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return dest


def selected_packs(root: Path, consumer: Path, version: str) -> tuple[list[str], str]:
    path = config_path(consumer)
    if path.is_file():
        packs = parse_config(path)
        source = str(path)
    elif has_legacy_rules(consumer):
        packs = sorted(name for name in known_packs(root) if name != "always")
        source = "generated-0.3-upgrade"
    else:
        packs = []
        source = "default-core"
    known = known_packs(root)
    for pack in packs:
        if pack not in known:
            raise ValueError(f"unknown pack {pack} at pin {version}")
    return packs, source


def resolve_rules(root: Path, consumer: Path, version: str) -> list[dict[str, str]]:
    rows = list_rules(root)
    if detect_layout(root) == "legacy":
        return rows
    packs, _source = selected_packs(root, consumer, version)
    wanted = {"always", *packs}
    membership = parse_packs(packs_path(root))
    return [row for row in rows if membership.get(row["id"]) in wanted]


def print_rows(rows: list[dict[str, str]]) -> None:
    for row in rows:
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
    if command in {"resolve", "ensure-config", "resolve-process"}:
        if len(sys.argv) < 5:
            print("usage: rule_index.py <source-root> resolve|ensure-config|resolve-process <consumer> <version>", file=sys.stderr)
            return 2
        consumer = Path(sys.argv[3])
        version = sys.argv[4]
        try:
            if command == "ensure-config":
                if detect_layout(root) == "legacy":
                    print("Legacy pin: copying factory-*.mdc.")
                    return 0
                if not config_path(consumer).is_file() and has_legacy_rules(consumer):
                    written = write_upgrade_config(root, consumer, version)
                    print(f"generated {written}")
                packs, source = selected_packs(root, consumer, version)
                if source == "default-core":
                    print("Core rules only. No .rulejig/config.yml packs selected.")
                elif packs:
                    print("packs: " + ", ".join(packs))
                else:
                    print("Core rules only.")
                return 0
            if command == "resolve-process":
                for sot, dest in resolve_process_files(root, consumer, version):
                    print(f"{sot}\t{dest}")
                return 0
            print_rows(resolve_rules(root, consumer, version))
            return 0
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
    print_rows(list_rules(root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
