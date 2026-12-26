#!/usr/bin/env python3
"""N062 Q_GAP04 boundaries study: R6 parse, R7 claim, R8 line/ref, R9 head/content/strong.

Runs against fixed commits in isolated /tmp worktrees; final results.json written next
to this script. Never modifies tools/check_docs.py, BASELINE or historical nodes.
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
    "S6": "7197361310c0c6e6574cab089c80633affedef70",
    "S7": "ea083ac3bdabeb42fb645bb9f39dea1add2a202f",
}
SKIP_DIRS = {".git", "qlib", "nautilus_trader", "scientific_evolution_pilot"}
CORE = ["README.md", "CHARTER.md", "DEFINITION.md", "GOVERNANCE.md", "STRUCTURE.md",
        "AGENTS.md", "templates/NODE.md", "CURRENT.md", "HANDOFF.md"]
OPTIONAL = ["PROJECT_MAP.md", "science/README.md", "BASELINE.md"]
TRUNC_REF_RE = re.compile(r"(?<![0-9a-fA-F])([0-9a-f]{7,39}):([^\s#`()\[\]]+)#sha256:([0-9a-f]{64})")
FIXED_LINE_RE = re.compile(r"^\s*-\s*固定提交[：:]\s*`?([0-9a-f]{7,64})`?\s*$", re.M)
UPSTREAM_HEAD_RE = re.compile(r"^##\s*上游来源", re.M)
CLAIM_RE = re.compile(r"(?:均[^\n]{0,30}PASS|裁定为\s*PASS)")
CURRENT_NODE_ROW_RE = re.compile(r"^\|\s*N\d{3}\b", re.M)
SHA64_RE = re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{64}(?![0-9a-fA-F])")
TOKEN_RE = re.compile(r"`([^`]+)`")
INJECT_CASES = []
for s in ("S0", "S4"):
    for d in ("D6", "D7_CLAIM", "D8_LINE", "D8_REF", "D9_HEAD", "D9_CONTENT", "D9_FAKE"):
        INJECT_CASES.append((s, d))
INJECT_CASES.append(("S0", "D7_ORIG"))
INJECT_CASES.append(("S4", "R6_ORDER"))


def iter_markdown(root: Path, skip_submodules: bool = True):
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if skip_submodules and any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield path


def rule_r8_ref(root: Path, skip_submodules: bool = True) -> list[str]:
    errs = []
    for path in iter_markdown(root, skip_submodules):
        text = path.read_text(encoding="utf-8")
        for m in TRUNC_REF_RE.finditer(text):
            errs.append(f"{path.relative_to(root)}: truncated commit in evidence ref {m.group(0)[:60]}")
    return errs


def rule_r8_line(root: Path) -> list[str]:
    errs = []
    for path in iter_markdown(root):
        for m in FIXED_LINE_RE.finditer(path.read_text(encoding="utf-8")):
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


def rule_r9_strong(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.exists():
        return ["README.md: missing strong upstream source content"]
    body = upstream_body(readme.read_text(encoding="utf-8"))
    if body is None:
        return ["README.md: missing strong upstream source content"]
    compact = re.sub(r"\s+", "", body)
    if len(compact) < 50 or not (SHA64_RE.search(body) or "](" in body):
        return ["README.md: upstream source content lacks verifiable hash/link"]
    return []


def rule_r6_parse(root: Path) -> list[str]:
    agents = root / "AGENTS.md"
    if not agents.exists():
        return ["AGENTS.md: reading order chain broken (missing file)"]
    lines = agents.read_text(encoding="utf-8").splitlines()
    candidates = []
    for ln in lines:
        if "→" not in ln:
            continue
        toks = TOKEN_RE.findall(ln)
        if "README.md" in toks and "CHARTER.md" in toks:
            candidates.append(toks)
    if not candidates:
        return ["AGENTS.md: reading order chain broken (no parsed chain line)"]
    toks = candidates[0]
    pos = -1
    for t in CORE:
        try:
            idx = toks.index(t, pos + 1)
        except ValueError:
            return [f"AGENTS.md: parsed chain missing/out of order core token {t}"]
        pos = idx
    present = [t for t in OPTIONAL if t in toks]
    if present:
        idxs = [toks.index(t) for t in present]
        if idxs != sorted(idxs):
            return ["AGENTS.md: parsed optional token order broken: " + ",".join(present)]
    return []


def rule_r7_claim(root: Path) -> list[str]:
    readme, current = root / "README.md", root / "CURRENT.md"
    if not readme.exists() or not current.exists():
        return []
    claim = any(CLAIM_RE.search(line) for line in readme.read_text(encoding="utf-8").splitlines())
    if not claim:
        return []
    has_nonpass = False
    for line in current.read_text(encoding="utf-8").splitlines():
        if CURRENT_NODE_ROW_RE.match(line) and re.search(r"\b(PARTIAL|FAIL|INCONCLUSIVE)\b", line):
            has_nonpass = True
            break
    if has_nonpass:
        return ["README.md: all-PASS claim contradicted by non-PASS status row in CURRENT.md"]
    return []


RULES = {
    "R6_PARSE": rule_r6_parse,
    "R7_CLAIM": rule_r7_claim,
    "R8_LINE": rule_r8_line,
    "R8_REF": rule_r8_ref,
    "R9_HEAD": rule_r9_head,
    "R9_CONTENT": rule_r9_content,
    "R9_STRONG": rule_r9_strong,
}


def apply_mutation(root: Path, defect: str) -> None:
    readme, agents, baseline = root / "README.md", root / "AGENTS.md", root / "BASELINE.md"
    if defect == "D6":
        text = agents.read_text(encoding="utf-8")
        new = text.replace(" → `CURRENT.md` → `HANDOFF.md`", "", 1)
        assert new != text, "D6 segment not found"
        agents.write_text(new, encoding="utf-8")
    elif defect == "D7_ORIG":
        text = readme.read_text(encoding="utf-8")
        old = "以下节点均已执行独立上下文 AI 复核并形成裁定（非外部人类审计）："
        new_text = "以下节点已完成复核并裁定为 PASS（非外部人类审计）："
        assert old in text, "D7 original sentence not found"
        readme.write_text(text.replace(old, new_text, 1), encoding="utf-8")
    elif defect == "D7_CLAIM":
        text = readme.read_text(encoding="utf-8")
        readme.write_text(text + "\n以下节点均已完成复核并裁定为 PASS（非外部人类审计）：\n", encoding="utf-8")
    elif defect == "D8_LINE":
        text = baseline.read_text(encoding="utf-8")
        m = re.search(r"^(\s*-\s*固定提交[：:]\s*`?)([0-9a-f]{40})(`?\s*)$", text, re.M)
        assert m, "D8 line target not found"
        text = text[:m.start(2)] + m.group(2)[:7] + text[m.end(2):]
        baseline.write_text(text, encoding="utf-8")
    elif defect == "D8_REF":
        text = baseline.read_text(encoding="utf-8")
        m = re.search(r"([0-9a-f]{40})(:[^\s#`()\[\]]+#sha256:[0-9a-f]{64})", text)
        assert m, "D8 ref target not found"
        text = text[:m.start(1)] + m.group(1)[:7] + text[m.end(1):]
        baseline.write_text(text, encoding="utf-8")
    elif defect == "D9_HEAD":
        text = readme.read_text(encoding="utf-8")
        new = re.sub(r"## 上游来源.*?(?=## 当前阶段)", "", text, count=1, flags=re.S)
        assert new != text, "D9 head target not found"
        readme.write_text(new, encoding="utf-8")
    elif defect == "D9_CONTENT":
        text = readme.read_text(encoding="utf-8")
        m = re.search(r"(^##\s*上游来源[^\n]*\n)(.*?)(?=^##\s)", text, re.S | re.M)
        assert m, "D9 content target not found"
        readme.write_text(text[:m.start()] + m.group(1) + "\n（无来源内容）\n\n" + text[m.end():], encoding="utf-8")
    elif defect == "D9_FAKE":
        text = readme.read_text(encoding="utf-8")
        m = re.search(r"(^##\s*上游来源[^\n]*\n)(.*?)(?=^##\s)", text, re.S | re.M)
        assert m, "D9 fake target not found"
        fake = "\n上游来源说明：本段刻意包含 SHA-256 字样但没有六十四位十六进制哈希，也没有任何链接，用于检验弱标记规则与强内容规则差异。\n\n"
        readme.write_text(text[:m.start()] + m.group(1) + fake + text[m.end():], encoding="utf-8")
    elif defect == "R6_ORDER":
        text = agents.read_text(encoding="utf-8")
        old = "`PROJECT_MAP.md` → `science/README.md`"
        new_t = "`science/README.md` → `PROJECT_MAP.md`"
        assert old in text, "R6_ORDER target not found"
        agents.write_text(text.replace(old, new_t, 1), encoding="utf-8")
    else:
        raise ValueError(defect)


def prepare_worktree(commit: str) -> tuple[Path, Path]:
    temp_dir = Path(tempfile.mkdtemp(prefix="n062-"))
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


def run_submodule_boundary() -> dict:
    td, wt = prepare_worktree(SNAPSHOTS["S4"])
    try:
        qlib = wt / "qlib"
        qlib.mkdir(exist_ok=True)
        fake = "abcdef0:x#sha256:" + "0" * 64 + "\n"
        (qlib / "injected.md").write_text(fake, encoding="utf-8")
        with_fixed = rule_r8_ref(wt, skip_submodules=True)
        without_skip = rule_r8_ref(wt, skip_submodules=False)
        return {"snapshot": "S4", "file": "qlib/injected.md",
                "fixed_skip_count": len(with_fixed), "fixed_skip_errors": with_fixed[:3],
                "without_skip_count": len(without_skip), "without_skip_errors": without_skip[:3]}
    finally:
        cleanup(td, wt)


def main() -> int:
    clean = [run_clean(k, v) for k, v in SNAPSHOTS.items()]
    injected = [run_injected(s, d) for s, d in INJECT_CASES]
    boundary = run_submodule_boundary()
    summary = {
        "clean_rule_totals": {r: sum(c["rules"][r]["count"] for c in clean) for r in RULES},
        "clean_baseline_rc": {c["snapshot"]: c["baseline"]["returncode"] for c in clean},
        "injected_hits": {f"{i['snapshot']}:{i['defect']}": {r: i["rules"][r]["count"] for r in RULES}
                          for i in injected},
        "submodule_boundary": {"fixed_skip_count": boundary["fixed_skip_count"],
                               "without_skip_count": boundary["without_skip_count"]},
    }
    payload = {
        "study": "N062 Q_GAP04 boundaries (R6 parse, R7 claim, R8 line/ref, R9 head/content/strong)",
        "source_commit": "069fa74cca185dd056b6262cbdf67b7a3b0590a8",
        "snapshots": SNAPSHOTS,
        "rules": {
            "R6_PARSE": "backtick token parse, core order + optional order if present",
            "R7_CLAIM": "all-PASS claim in README contradicted by PARTIAL/FAIL/INCONCLUSIVE row in CURRENT",
            "R8_LINE": "standalone fixed commit line 7-39 hex flagged",
            "R8_REF": "truncated commit in commit:path#sha256 ref",
            "R9_HEAD": "upstream heading exists",
            "R9_CONTENT": "body >=50 non-ws and weak marker (SHA-256/]( /http//root/)",
            "R9_STRONG": "body >=50 non-ws and (64hex SHA-256 or markdown link)",
        },
        "clean_snapshots": clean,
        "injected_cases": injected,
        "submodule_boundary": boundary,
        "summary": summary,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
