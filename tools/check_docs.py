#!/usr/bin/env python3
"""Minimal documentation consistency checker for scientific-evolution.

Checks:
- relative Markdown links resolve;
- evidence refs (<subproject>@)?<40-char commit>:<path>#sha256:<64-char hex> match git objects;
- each nodes/N*/ directory has PREREGISTRATION.md and RESULT.md;
- README.md/CURRENT.md node status tables match nodes/*/RESULT.md engineering verdicts,
  cover all node dirs, and contain no known stale placeholders.

No network access. Historical node records are checked for evidence refs but not rewritten.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUBMODULES = {"qlib", "nautilus_trader", "scientific_evolution_pilot"}
SKIP_DIRS = {".git", *SUBMODULES}
VERDICTS = ("PASS", "PARTIAL", "FAIL", "INDETERMINATE", "N/A", "PENDING")
VERDICT_RE = "|".join(re.escape(v) for v in VERDICTS)
NODE_ROW_RE = re.compile(rf"^\|\s*(N\d{{3}})\b[^|]*\|(.*)$")
RESULT_VERDICT_RE = re.compile(rf"工程/治理验收[：:]\s*`({VERDICT_RE})`")
STATUS_TOKEN_RE = re.compile(rf"`({VERDICT_RE})`")
HASH_REF_RE = re.compile(
    r"(?:([A-Za-z0-9_.-]+)@)?"
    r"([0-9a-f]{40}):([^\s#`()\[\]]+)#sha256:([0-9a-f]{64})"
)
STALE_MARKERS = ("本轮处理中", "将在此后提交", "待独立复核后填写", "待提交后回填")


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield path


def check_links(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            raw = match.group(1).strip()
            if not raw or raw.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = raw.split("#", 1)[0].strip()
            if not target:
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)}: broken link {raw}")
    return errors


def check_hash_refs(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        for match in HASH_REF_RE.finditer(text):
            sub, commit, file_path, expected = match.groups()
            if sub and sub not in SUBMODULES:
                errors.append(
                    f"{path.relative_to(root)}: unknown subproject {sub} in ref {match.group(0)}"
                )
                continue
            repo = root / sub if sub else root
            try:
                data = subprocess.check_output(
                    ["git", "-C", str(repo), "show", f"{commit}:{file_path}"],
                    stderr=subprocess.DEVNULL,
                )
            except (subprocess.CalledProcessError, FileNotFoundError) as exc:
                errors.append(
                    f"{path.relative_to(root)}: cannot resolve {match.group(0)} ({exc})"
                )
                continue
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected:
                errors.append(
                    f"{path.relative_to(root)}: sha256 mismatch for {commit}:{file_path} "
                    f"(expected {expected}, got {actual})"
                )
    return errors


def node_dirs(root: Path):
    nodes = root / "nodes"
    if not nodes.exists():
        return []
    return sorted(p for p in nodes.iterdir() if p.is_dir() and re.fullmatch(r"N\d{3}.*", p.name))


def result_verdict(path: Path) -> str | None:
    if not path.exists():
        return None
    match = RESULT_VERDICT_RE.search(path.read_text(encoding="utf-8"))
    return match.group(1) if match else None


def check_nodes(root: Path) -> list[str]:
    errors: list[str] = []
    for directory in node_dirs(root):
        for name in ("PREREGISTRATION.md", "RESULT.md"):
            if not (directory / name).exists():
                errors.append(f"{directory.relative_to(root)}: missing {name}")
    return errors


def check_status_tables(root: Path) -> list[str]:
    errors: list[str] = []
    dirs = node_dirs(root)
    by_id = {}
    for directory in dirs:
        match = re.match(r"(N\d{3})", directory.name)
        if match:
            by_id[match.group(1)] = directory

    for doc_name in ("README.md", "CURRENT.md"):
        doc_path = root / doc_name
        if not doc_path.exists():
            errors.append(f"{doc_name}: missing")
            continue
        text = doc_path.read_text(encoding="utf-8")
        for marker in STALE_MARKERS:
            if marker in text:
                errors.append(f"{doc_name}: stale marker {marker!r}")
        rows: dict[str, str] = {}
        for line in text.splitlines():
            match = NODE_ROW_RE.match(line)
            if not match:
                continue
            node_id, rest = match.groups()
            verdicts = STATUS_TOKEN_RE.findall(rest)
            if not verdicts:
                errors.append(f"{doc_name}: status row for {node_id} has no verdict token")
                continue
            rows[node_id] = verdicts[0]
        for node_id, directory in by_id.items():
            if node_id not in rows:
                errors.append(f"{doc_name}: missing status row for {node_id}")
                continue
            expected = result_verdict(directory / "RESULT.md")
            if expected is not None and rows[node_id] != expected:
                errors.append(
                    f"{doc_name}: {node_id} status {rows[node_id]} != RESULT verdict {expected}"
                )
        for node_id in rows:
            if node_id not in by_id:
                errors.append(f"{doc_name}: status row for unknown node {node_id}")
    return errors


def collect_errors(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    errors.extend(check_links(root))
    errors.extend(check_hash_refs(root))
    errors.extend(check_nodes(root))
    errors.extend(check_status_tables(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    root = Path(argv[1]).resolve() if argv and len(argv) > 1 else ROOT
    errors = collect_errors(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK: links, evidence hash refs, node files and status tables valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
