#!/usr/bin/env python3
"""Build a deterministic inventory of N001-N041 node records at a fixed commit.

This script only indexes files and extracts stated fields; it does not infer
causal relations or scientific conclusions.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

NODE_RE = re.compile(r"^N\d{3}")


def git_blob(repo: Path, commit: str, path: str) -> bytes:
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{commit}:{path}"]
    )


def extract_lines(text: str, patterns: list[str]) -> dict[str, list[str]]:
    out = {p: [] for p in patterns}
    for line in text.splitlines():
        for p in patterns:
            if re.search(p, line):
                out[p].append(line.strip())
    return out


def summarize_result(text: str) -> dict:
    patterns = [
        r"工程/治理验收",
        r"科学/经验裁定",
        r"line_role",
        r"line_id",
        r"继承方法",
        r"能力增量",
        r"下一步",
        r"复核轮次",
        r"复核状态",
        r"认识变化",
        r"结果裁定",
        r"目标距离",
    ]
    return extract_lines(text, patterns)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    repo = Path(args.repo).resolve()
    commit = args.commit
    nodes_dir = repo / "nodes"
    records = []
    for directory in sorted(nodes_dir.iterdir()):
        if not directory.is_dir() or not NODE_RE.match(directory.name):
            continue
        if directory.name.startswith("N042"):
            continue
        files = []
        for path in sorted(directory.iterdir()):
            if not path.is_file():
                continue
            rel = path.relative_to(repo).as_posix()
            data = git_blob(repo, commit, rel)
            files.append(
                {
                    "path": rel,
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
            )
        result_path = directory / "RESULT.md"
        result_text = (
            git_blob(repo, commit, result_path.relative_to(repo).as_posix()).decode(
                "utf-8", errors="replace"
            )
            if result_path.exists()
            else ""
        )
        prereg_path = directory / "PREREGISTRATION.md"
        prereg_text = (
            git_blob(repo, commit, prereg_path.relative_to(repo).as_posix()).decode(
                "utf-8", errors="replace"
            )
            if prereg_path.exists()
            else ""
        )
        records.append(
            {
                "node": directory.name,
                "files": files,
                "result_summary": summarize_result(result_text),
                "prereg_first_heading": next(
                    (ln for ln in prereg_text.splitlines() if ln.startswith("#")), ""
                ),
            }
        )
    output = {
        "source_commit": commit,
        "node_count": len(records),
        "nodes": records,
        "note": "Index only; no causal relations inferred.",
    }
    Path(args.output).write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"wrote {args.output}: {len(records)} nodes")


if __name__ == "__main__":
    main()
