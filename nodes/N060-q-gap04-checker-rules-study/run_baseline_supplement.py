#!/usr/bin/env python3
"""N060 post-review supplement: record baseline check_docs on the 11 injected cases.

This does NOT modify the original study results/rules/predictions. It supplies the
per-injection baseline detection/exit-code field required by the preregistration
(§3) and omitted by the original script. Temporary worktrees live in /tmp; output
baseline_supplement.json is written next to this script.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("n060", HERE / "run_q_gap04_study.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


def main() -> int:
    cases = []
    for snap, defect in mod.INJECT_CASES:
        td, wt = mod.prepare_worktree(mod.SNAPSHOTS[snap])
        try:
            mod.apply_mutation(wt, defect)
            base = mod.run_baseline(wt)
            cases.append({
                "snapshot": snap,
                "defect": defect,
                "snapshot_commit": mod.SNAPSHOTS[snap],
                "baseline": base,
            })
        finally:
            mod.cleanup(td, wt)
    payload = {
        "study": "N060 baseline supplement for injected cases (post-review)",
        "source_commit": mod.SNAPSHOTS["S5"],
        "note": "Post-review supplement; original results.json unchanged; not re-reviewed.",
        "cases": cases,
        "summary": {
            "count": len(cases),
            "baseline_detected": [f"{c['snapshot']}:{c['defect']}" for c in cases if c["baseline"]["detected"]],
            "returncodes": {f"{c['snapshot']}:{c['defect']}": c["baseline"]["returncode"] for c in cases},
        },
    }
    out = HERE / "baseline_supplement.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
