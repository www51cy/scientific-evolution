#!/usr/bin/env python3
"""N015 controlled fault-injection experiment on tools/check_docs.py.

Runs against a fixed snapshot commit in isolated temporary git worktrees only.
No network. Does not modify the main working tree.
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
SNAPSHOT = "9fa5214f9853cc477bcca5b4b726339bc42b168e"
SUBMODULES = ["scientific_evolution_pilot"]


def apply_mutation(root: Path, defect_id: str) -> None:
    readme = root / "README.md"
    current = root / "CURRENT.md"
    agents = root / "AGENTS.md"
    baseline = root / "BASELINE.md"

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


def run_case(case_id: str, description: str, expected: str) -> dict:
    temp_dir = tempfile.mkdtemp(prefix="n015-")
    worktree = Path(temp_dir) / "snap"
    try:
        subprocess.run(
            ["git", "-C", str(REPO), "worktree", "add", "-q", "--detach", str(worktree), SNAPSHOT],
            check=True,
        )
        for sub in SUBMODULES:
            target = worktree / sub
            if target.exists():
                if target.is_dir() and not target.is_symlink():
                    shutil.rmtree(target)
                else:
                    target.unlink()
            target.symlink_to(REPO / sub, target_is_directory=True)
        if case_id != "CLEAN":
            apply_mutation(worktree, case_id)
        proc = subprocess.run(
            [sys.executable, "-B", str(worktree / "tools/check_docs.py"), str(worktree)],
            capture_output=True,
            text=True,
        )
        observed = "detected" if proc.returncode != 0 else "not_detected"
        matches = observed == expected
        stderr = " | ".join(line.strip() for line in proc.stderr.splitlines()[:3])
        return {
            "id": case_id,
            "description": description,
            "expected": expected,
            "observed": observed,
            "matches_prediction": matches,
            "returncode": proc.returncode,
            "stderr_summary": stderr,
        }
    finally:
        subprocess.run(
            ["git", "-C", str(REPO), "worktree", "remove", "--force", str(worktree)],
            capture_output=True,
        )
        shutil.rmtree(temp_dir, ignore_errors=True)


CASES = [
    ("CLEAN", "unmodified snapshot", "not_detected"),
    ("D1", "README adds broken relative link", "detected"),
    ("D2", "BASELINE SHA-256 first hex char altered", "detected"),
    ("D3", "delete N001 RESULT.md", "detected"),
    ("D4", "CURRENT N011 status PASS -> PARTIAL", "detected"),
    ("D5", "CURRENT adds stale marker 本轮处理中", "detected"),
    ("D6", "AGENTS reading order drops CURRENT/HANDOFF", "not_detected"),
    ("D7", "README claims all nodes PASS despite PARTIAL", "not_detected"),
    ("D8", "BASELINE full commit shortened to 7 chars", "not_detected"),
    ("D9", "README upstream source section removed", "not_detected"),
]


def main() -> int:
    results = [run_case(cid, desc, expected) for cid, desc, expected in CASES]
    output = {
        "snapshot": SNAPSHOT,
        "checker": "tools/check_docs.py at snapshot",
        "results": results,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
