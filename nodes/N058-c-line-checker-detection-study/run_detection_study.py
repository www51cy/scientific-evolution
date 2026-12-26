#!/usr/bin/env python3
"""N058 C-line study: candidate deterministic rules for N015 D6/D8/D9 defects.

Runs against fixed historical commits in isolated temporary git worktrees only.
Never modifies the main working tree, tools/check_docs.py, or BASELINE.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "results.json"
SUBMODULES = ["scientific_evolution_pilot"]
SNAPSHOTS = {
    "S0": "9fa5214f9853cc477bcca5b4b726339bc42b168e",
    "S1": "6cc060cd0ec0fb8da8c6558c6b772610971d3273",
    "S2": "76096c1b08003c6023470e047267de593b94e7ef",
    "S3": "27f868b4b37f048898093d37e8e0c27e9cf4b5f3",
}
SKIP_DIRS = {".git", *SUBMODULES}
TRUNC_REF_RE = re.compile(
    r"(?<![0-9a-fA-F])([0-9a-f]{7,39}):([^\s#`()\[\]]+)#sha256:([0-9a-f]{64})"
)
UPSTREAM_RE = re.compile(r"^##\s*上游来源", re.M)
CHAIN = [
    "README.md", "CHARTER.md", "DEFINITION.md", "GOVERNANCE.md", "STRUCTURE.md",
    "AGENTS.md", "templates/NODE.md", "PROJECT_MAP.md", "science/README.md",
    "CURRENT.md", "HANDOFF.md", "BASELINE.md",
]
CASES = [
    ("CLEAN", "unmodified snapshot"),
    ("D1", "README adds broken relative link"),
    ("D2", "BASELINE SHA-256 first hex char altered"),
    ("D3", "delete N001 RESULT.md"),
    ("D4", "CURRENT N011 status PASS -> PARTIAL"),
    ("D5", "CURRENT adds stale marker 本轮处理中"),
    ("D6", "AGENTS reading order drops CURRENT/HANDOFF"),
    ("D7", "README claims all nodes PASS despite PARTIAL"),
    ("D8", "BASELINE full commit shortened to 7 chars"),
    ("D9", "README upstream source section removed"),
]


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield path


def rule_r8(root: Path) -> list[str]:
    errors: list[str] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        for m in TRUNC_REF_RE.finditer(text):
            errors.append(f"{path.relative_to(root)}: truncated commit hash in evidence ref {m.group(0)[:60]}")
    return errors


def rule_r9(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.exists():
        return ["README.md: missing upstream source section"]
    if not UPSTREAM_RE.search(readme.read_text(encoding="utf-8")):
        return ["README.md: missing upstream source section"]
    return []


def rule_r6(root: Path) -> list[str]:
    agents = root / "AGENTS.md"
    if not agents.exists():
        return ["AGENTS.md: reading order chain broken (missing file)"]
    lines = agents.read_text(encoding="utf-8").splitlines()
    candidates = [ln for ln in lines if "→" in ln and "README.md" in ln and "BASELINE.md" in ln]
    if not candidates:
        return ["AGENTS.md: reading order chain broken (chain line not found)"]
    line = candidates[0]
    pos = -1
    for token in CHAIN:
        idx = line.find(token, pos + 1)
        if idx < 0:
            return [f"AGENTS.md: reading order chain broken (missing/out of order: {token})"]
        pos = idx
    return []


RULES = {"R8": rule_r8, "R9": rule_r9, "R6": rule_r6}


def apply_mutation(root: Path, defect_id: str) -> None:
    readme = root / "README.md"
    current = root / "CURRENT.md"
    agents = root / "AGENTS.md"
    baseline = root / "BASELINE.md"
    if defect_id == "CLEAN":
        return
    if defect_id == "D1":
        readme.write_text(readme.read_text(encoding="utf-8") + "\n[broken](no-such-file.md)\n", encoding="utf-8")
    elif defect_id == "D2":
        text = baseline.read_text(encoding="utf-8")
        match = re.search(r"#sha256:([0-9a-f]{64})", text)
        assert match, "no sha256 ref in BASELINE.md"
        old = match.group(1)
        flipped = ("a" if old[0] != "a" else "b") + old[1:]
        baseline.write_text(text.replace(old, flipped, 1), encoding="utf-8")
    elif defect_id == "D3":
        (root / "nodes/N001-define-scientific-evolution/RESULT.md").unlink()
    elif defect_id == "D4":
        text = current.read_text(encoding="utf-8")
        new = text.replace("| N011 | `PASS`；", "| N011 | `PARTIAL`；", 1)
        assert new != text, "N011 PASS row not found"
        current.write_text(new, encoding="utf-8")
    elif defect_id == "D5":
        current.write_text(current.read_text(encoding="utf-8") + "\n本轮处理中\n", encoding="utf-8")
    elif defect_id == "D6":
        text = agents.read_text(encoding="utf-8")
        new = text.replace(" → `CURRENT.md` → `HANDOFF.md`", "", 1)
        assert new != text, "reading order line not found"
        agents.write_text(new, encoding="utf-8")
    elif defect_id == "D7":
        text = readme.read_text(encoding="utf-8")
        old = "以下节点均已执行独立上下文 AI 复核并形成裁定（非外部人类审计）："
        new_text = "以下节点已完成复核并裁定为 PASS（非外部人类审计）："
        assert old in text, "README review sentence not found"
        readme.write_text(text.replace(old, new_text, 1), encoding="utf-8")
    elif defect_id == "D8":
        text = baseline.read_text(encoding="utf-8")
        full = "9b106f949938ed8d486655993f1691b17f88d01c"
        assert full in text, "full baseline commit not found"
        baseline.write_text(text.replace(full, "9b106f9", 1), encoding="utf-8")
    elif defect_id == "D9":
        text = readme.read_text(encoding="utf-8")
        new = re.sub(r"## 上游来源.*?(?=## 当前阶段)", "", text, count=1, flags=re.S)
        assert new != text, "upstream section not found"
        readme.write_text(new, encoding="utf-8")
    else:
        raise ValueError(defect_id)


def prepare_worktree(commit: str) -> tuple[Path, Path]:
    temp_dir = Path(tempfile.mkdtemp(prefix="n058-"))
    worktree = temp_dir / "snap"
    subprocess.run(
        ["git", "-C", str(REPO), "worktree", "add", "-q", "--detach", str(worktree), commit],
        check=True, capture_output=True,
    )
    for sub in SUBMODULES:
        target = worktree / sub
        if target.exists() or target.is_symlink():
            if target.is_dir() and not target.is_symlink():
                shutil.rmtree(target)
            else:
                target.unlink()
        target.symlink_to(REPO / sub, target_is_directory=True)
    return temp_dir, worktree


def cleanup(temp_dir: Path, worktree: Path) -> None:
    subprocess.run(
        ["git", "-C", str(REPO), "worktree", "remove", "--force", str(worktree)],
        capture_output=True,
    )
    shutil.rmtree(temp_dir, ignore_errors=True)


def run_baseline(worktree: Path) -> dict:
    proc = subprocess.run(
        [sys.executable, "-B", str(worktree / "tools/check_docs.py"), str(worktree)],
        capture_output=True, text=True,
    )
    return {
        "returncode": proc.returncode,
        "detected": proc.returncode != 0,
        "stdout": proc.stdout.strip()[:500],
        "stderr_summary": " | ".join(line.strip() for line in proc.stderr.splitlines()[:3])[:500],
    }


def run_rules(worktree: Path) -> dict:
    out = {}
    for name, fn in RULES.items():
        errs = fn(worktree)
        out[name] = {"count": len(errs), "errors": errs[:5]}
    return out


def run_case(case_id: str, description: str) -> dict:
    temp_dir, worktree = prepare_worktree(SNAPSHOTS["S0"])
    try:
        if case_id != "CLEAN":
            apply_mutation(worktree, case_id)
        baseline = run_baseline(worktree)
        rules = run_rules(worktree)
        ext_detected = baseline["detected"] or any(v["count"] > 0 for v in rules.values())
        return {
            "id": case_id,
            "description": description,
            "baseline": baseline,
            "rules": rules,
            "extended_detected": ext_detected,
        }
    finally:
        cleanup(temp_dir, worktree)


def run_clean_snapshot(name: str, commit: str) -> dict:
    temp_dir, worktree = prepare_worktree(commit)
    try:
        baseline = run_baseline(worktree)
        rules = run_rules(worktree)
        return {"snapshot": name, "commit": commit, "baseline": baseline, "rules": rules}
    finally:
        cleanup(temp_dir, worktree)


def main() -> int:
    case_results = [run_case(cid, desc) for cid, desc in CASES]
    clean_results = [run_clean_snapshot(name, commit) for name, commit in SNAPSHOTS.items()]
    summary = {
        "baseline_detected": [c["id"] for c in case_results if c["baseline"]["detected"]],
        "extended_detected": [c["id"] for c in case_results if c["extended_detected"]],
        "clean_rule_findings": {
            r: sum(s["rules"][r]["count"] for s in clean_results) for r in RULES
        },
        "clean_baseline_returncodes": {s["snapshot"]: s["baseline"]["returncode"] for s in clean_results},
    }
    payload = {
        "study": "N058 C-line checker detection",
        "source_commit": SNAPSHOTS["S3"],
        "snapshots": SNAPSHOTS,
        "rules": {
            "R8": "truncated commit hash in evidence ref (7-39 hex before :path#sha256:<64>)",
            "R9": "README.md must contain heading ## 上游来源",
            "R6": "AGENTS.md reading-order chain must contain canonical tokens in order",
        },
        "cases": case_results,
        "clean_snapshots": clean_results,
        "summary": summary,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
