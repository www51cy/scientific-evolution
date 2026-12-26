#!/usr/bin/env python3
"""N071: build fixed counterfactual input network copies (with vs without N070 result node)."""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SRC = "259df093dc9c8e47ad3b76259fbae491066d1d6c"
QUERY = REPO / "science" / "network" / "query.py"
IN = HERE / "inputs"


def main() -> int:
    raw = subprocess.check_output(["git", "-C", str(REPO), "show", f"{SRC}:science/network/network.json"])
    expected = "7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8"
    if hashlib.sha256(raw).hexdigest() != expected:
        print("source network sha mismatch", file=sys.stderr)
        return 2
    base = json.loads(raw.decode("utf-8"))
    IN.mkdir(exist_ok=True)
    control = copy.deepcopy(base)
    with_res = copy.deepcopy(base)
    refs = [
        f"{SRC}:nodes/N070-network-driven-research-pilot/EXPERIMENT.md#sha256:8f2b67b7fa3961d01ae05589c7df80f6ad6283b9f18e9eea24c5d263a7601f7c",
        f"{SRC}:nodes/N070-network-driven-research-pilot/RESULT.md#sha256:0b4f857173306d25699e9ef127398817787391660380b02b83808bddc06cdaef",
        f"{SRC}:nodes/N070-network-driven-research-pilot/results.json#sha256:cf2c394c375e266d6dc808196ddaf223c6a411949672d77815f51b80b99bf373",
        f"{SRC}:nodes/N070-network-driven-research-pilot/REVIEW.md#sha256:50ee1baeea98cb4b6e710dd8d4726c4f15749668fbeb701ad26413e4221ba214",
    ]
    with_res["nodes"].append({
        "id": "N070_PILOT_RESULT", "kind": "conclusion",
        "title": "N070 pilot result: R9_STRONG bypassed by synthetic 64hex and unrelated link (limited)",
        "status": "completed",
        "summary": ("N070 C1 I1 controlled-copy result (PARTIAL/INCONCLUSIVE): R9_STRONG returned 0 for "
                    "BYPASS_FAKE64 (synthetic 64hex) and BYPASS_LINK (unrelated link), 1 for D9_FAKE, 0 for CLEAN; "
                    "limited to these two variants; R9_STRONG is syntactic only, cannot validate source authenticity; "
                    "N070 not formally flowed back; second-round real consumption unproven."),
        "engineering_status": "PARTIAL", "scientific_status": "INCONCLUSIVE",
        "scope": "N070 I1 controlled pilot result (fixed copy; limited to two tested variants)",
        "source_refs": refs,
    })
    with_res["edges"].append({
        "from": "Q_GAP04", "to": "N070_PILOT_RESULT", "type": "informs",
        "reason": "N070 controlled pilot result: R9_STRONG syntactic bypass; limited variants; not source validation",
    })
    for b in with_res["branches"]:
        if b["id"] == "B_MAIN":
            b["node_refs"].append("N070_PILOT_RESULT")
    paths = {"with": IN / "arm_with_result.json", "without": IN / "arm_without_result.json"}
    for name, obj in (("with", with_res), ("without", control)):
        paths[name].write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    checks = {}
    for name, p in paths.items():
        proc = subprocess.run([sys.executable, "-B", str(QUERY), "--network", str(p), "validate"],
                              cwd=REPO, capture_output=True, text=True)
        checks[name] = {"path": str(p.relative_to(REPO)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                        "validate_rc": proc.returncode, "validate_out": proc.stdout.strip(), "err": proc.stderr.strip()}
        if proc.returncode != 0:
            print(f"{name} validate failed: {proc.stderr}", file=sys.stderr)
            return 1
    (IN / "manifest.json").write_text(json.dumps({"source_commit": SRC, "inputs": checks}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(checks, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
