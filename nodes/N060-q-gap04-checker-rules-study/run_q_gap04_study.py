#!/usr/bin/env python3
"""N060 Q_GAP04 C-line study: version-aware R6, R8 line/ref, R9 head/content.

Runs against fixed historical commits in isolated /tmp git worktrees only.
Never modifies the main working tree, tools/check_docs.py, or BASELINE.
Final results.json is written next to this script in the node directory.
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
    "S4": "b2c851e00fd0350134be59523d099274d7043f26",
    "S5": "4c45b3488823b377af15c5dd7883af854f50666d",
}
SKIP_DIRS = {".git", *SUBMODULES}
CORE_CHAIN = ["README.md", "CHARTER.md", "DEFINITION.md", "GOVERNANCE.md", "STRUCTURE.md",
              "AGENTS.md", "templates/NODE.md", "CURRENT.md", "HANDOFF.md"]
OPTIONAL_CHAIN = ["PROJECT_MAP.md", "science/README.md", "BASELINE.md"]
TRUNC_REF_RE = re.compile(r"(?<![0-9a-fA-F])([0-9a-f]{7,39}):([^\s#`()\[\]]+)#sha256:([0-9a-f]{64})")
FIXED_LINE_RE = re.compile(r"^\s*-\s*固定提交[：:]\s*`?([0-9a-f]{7,64})`?\s*$", re.M)
UPSTREAM_HEAD_RE = re.compile(r"^##\s*上游来源", re.M)
INJECT_CASES = [
    ("S0", "D6"), ("S0", "D8_LINE"), ("S0", "D8_REF"), ("S0", "D9_HEAD"), ("S0", "D9_CONTENT"), ("S0", "D7"),
    ("S4", "D6"), ("S4", "D8_LINE"), ("S4", "D8_REF"), ("S4", "D9_HEAD"), ("S4", "D9_CONTENT"),
]


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield path


def rule_r8_ref(root: Path) -> list[str]:
    errs = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        for m in TRUNC_REF_RE.finditer(text):
            errs.append(f"{path.relative_to(root)}: truncated commit in evidence ref {m.group(0)[:60]}")
    return errs


def rule_r8_line(root: Path) -> list[str]:
    errs = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        for m in FIXED_LINE_RE.finditer(text):
            h = m.group(1)
            if 7 <= len(h) < 40:
                errs.append(f"{path.relative_to(root)}: truncated standalone fixed commit {h}")
    return errs


def upstream_body(text: str) -> str | None:
    m = re.search(r"^##\s*上游来源[^\n]*\n", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^##\s", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def rule_r9_head(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.exists() or not UPSTREAM_HEAD_RE.search(readme.read_text(encoding="utf-8")):
        return ["README.md: missing upstream source section heading"]
    return []


def rule_r9_content(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.exists():
        return ["README.md: missing upstream source content"]
    body = upstream_body(readme.read_text(encoding="utf-8"))
    if body is None:
        return ["README.md: missing upstream source content"]
    compact = re.sub(r"\s+", "", body)
    markers = ("SHA-256", "](", "http", "/root/")
    if len(compact) < 50 or not any(mk in body for mk in markers):
        return ["README.md: upstream source content missing/insufficient"]
    return []


def rule_r6_version(root: Path) -> list[str]:
    agents = root / "AGENTS.md"
    if not agents.exists():
        return ["AGENTS.md: reading order chain broken (missing file)"]
    lines = agents.read_text(encoding="utf-8").splitlines()
    candidates = [ln for ln in lines if "→" in ln and "README.md" in ln]
    if not candidates:
        return ["AGENTS.md: reading order chain broken (no chain line)"]
    line = candidates[0]
    pos = -1
    for token in CORE_CHAIN:
        idx = line.find(token, pos + 1)
        if idx < 0:
            return [f"AGENTS.md: reading order chain broken (missing/out of order core: {token})"]
        pos = idx
    present = [t for t in OPTIONAL_CHAIN if t in line]
    if present:
        order = [t for t in OPTIONAL_CHAIN if t in line]
        pos = -1
        for token in order:
            idx = line.find(token, pos + 1)
            if idx < 0:
                return [f"AGENTS.md: reading order chain broken (optional out of order: {token})"]
            pos = idx
    return []


RULES = {
    "R6_VERSION": rule_r6_version,
    "R8_LINE": rule_r8_line,
    "R8_REF": rule_r8_ref,
    "R9_HEAD": rule_r9_head,
    "R9_CONTENT": rule_r9_content,
}


def apply_mutation(root: Path, defect: str) -> None:
    readme, agents, baseline = root / "README.md", root / "AGENTS.md", root / "BASELINE.md"
    if defect == "D6":
        text = agents.read_text(encoding="utf-8")
        new = text.replace(" → `CURRENT.md` → `HANDOFF.md`", "", 1)
        assert new != text, "reading order segment not found"
        agents.write_text(new, encoding="utf-8")
    elif defect == "D7":
        text = readme.read_text(encoding="utf-8")
        old = "以下节点均已执行独立上下文 AI 复核并形成裁定（非外部人类审计）："
        new_text = "以下节点已完成复核并裁定为 PASS（非外部人类审计）："
        assert old in text, "D7 sentence not found"
        readme.write_text(text.replace(old, new_text, 1), encoding="utf-8")
    elif defect == "D8_LINE":
        text = baseline.read_text(encoding="utf-8")
        m = re.search(r"^(\s*-\s*固定提交[：:]\s*`?)([0-9a-f]{40})(`?\s*)$", text, re.M)
        assert m, "fixed commit line not found"
        text = text[:m.start(2)] + m.group(2)[:7] + text[m.end(2):]
        baseline.write_text(text, encoding="utf-8")
    elif defect == "D8_REF":
        text = baseline.read_text(encoding="utf-8")
        m = re.search(r"([0-9a-f]{40})(:[^\s#`()\[\]]+#sha256:[0-9a-f]{64})", text)
        assert m, "full hash ref not found"
        text = text[:m.start(1)] + m.group(1)[:7] + text[m.end(1):]
        baseline.write_text(text, encoding="utf-8")
    elif defect == "D9_HEAD":
        text = readme.read_text(encoding="utf-8")
        new = re.sub(r"## 上游来源.*?(?=## 当前阶段)", "", text, count=1, flags=re.S)
        assert new != text, "upstream section not found"
        readme.write_text(new, encoding="utf-8")
    elif defect == "D9_CONTENT":
        text = readme.read_text(encoding="utf-8")
        m = re.search(r"(^##\s*上游来源[^\n]*\n)(.*?)(?=^##\s)", text, re.S | re.M)
        assert m, "upstream section not found"
        readme.write_text(text[:m.start()] + m.group(1) + "\n（无来源内容）\n\n" + text[m.end():], encoding="utf-8")
    else:
        raise ValueError(defect)


def prepare_worktree(commit: str) -> tuple[Path, Path]:
    temp_dir = Path(tempfile.mkdtemp(prefix="n060-"))
    worktree = temp_dir / "snap"
    subprocess.run(["git", "-C", str(REPO), "worktree", "add", "-q", "--detach", str(worktree), commit],
                   check=True, capture_output=True)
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
    subprocess.run(["git", "-C", str(REPO), "worktree", "remove", "--force", str(worktree)], capture_output=True)
    shutil.rmtree(temp_dir, ignore_errors=True)


def run_baseline(worktree: Path) -> dict:
    proc = subprocess.run([sys.executable, "-B", str(worktree / "tools/check_docs.py"), str(worktree)],
                          capture_output=True, text=True)
    return {"returncode": proc.returncode, "detected": proc.returncode != 0,
            "stdout": proc.stdout.strip()[:300],
            "stderr_summary": " | ".join(x.strip() for x in proc.stderr.splitlines()[:3])[:400]}


def run_rules(worktree: Path) -> dict:
    out = {}
    for name, fn in RULES.items():
        errs = fn(worktree)
        out[name] = {"count": len(errs), "errors": errs[:3]}
    return out


def run_clean(name: str, commit: str) -> dict:
    td, wt = prepare_worktree(commit)
    try:
        return {"snapshot": name, "commit": commit, "baseline": run_baseline(wt), "rules": run_rules(wt)}
    finally:
        cleanup(td, wt)


def run_injected(snap: str, defect: str) -> dict:
    td, wt = prepare_worktree(SNAPSHOTS[snap])
    try:
        apply_mutation(wt, defect)
        return {"snapshot": snap, "defect": defect, "rules": run_rules(wt)}
    finally:
        cleanup(td, wt)


def main() -> int:
    clean = [run_clean(k, v) for k, v in SNAPSHOTS.items()]
    injected = [run_injected(s, d) for s, d in INJECT_CASES]
    summary = {
        "clean_rule_totals": {r: sum(c["rules"][r]["count"] for c in clean) for r in RULES},
        "clean_baseline_rc": {c["snapshot"]: c["baseline"]["returncode"] for c in clean},
        "injected_hits": {f"{i['snapshot']}:{i['defect']}": {r: i["rules"][r]["count"] for r in RULES}
                          for i in injected},
    }
    payload = {
        "study": "N060 Q_GAP04 checker rules (version-aware R6, R8 line/ref, R9 head/content)",
        "source_commit": SNAPSHOTS["S5"],
        "snapshots": SNAPSHOTS,
        "rules": {
            "R6_VERSION": "core chain + optional chain order if present",
            "R8_LINE": "standalone '- 固定提交：`<hex>`' line must be 40 hex (7-39 flagged)",
            "R8_REF": "truncated commit in commit:path#sha256 ref",
            "R9_HEAD": "README ## 上游来源 heading exists",
            "R9_CONTENT": "upstream section body >=50 non-ws chars and contains source marker",
        },
        "clean_snapshots": clean,
        "injected_cases": injected,
        "summary": summary,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
