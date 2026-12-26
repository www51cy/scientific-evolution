#!/usr/bin/env python3
"""N069 verification: run patched query.py validate on N064's 21 corruptions and historical snapshots."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
QUERY = REPO / "science" / "network" / "query.py"
SRC_COMMIT = "2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0"
EXPECTED_SRC_NETWORK_SHA = "7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8"
EXPECTED_QUERY_SHA = "2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9"
HISTORICAL = [
    ("N051_src_0.6", "7197361310c0c6e6574cab089c80633affedef70"),
    ("N052_src_0.7", "6a6f78b8f5abf770d21c037559e78069f4c59926"),
    ("N056_src_0.8", "76096c1b08003c6023470e047267de593b94e7ef"),
    ("N062_src_1.1", "edc7f5a0c2c8f85c9945e621199b270090e2ec4e"),
]


def load_n064():
    p = REPO / "nodes" / "N064-network-validator-fault-injection" / "run_network_fault_injection.py"
    spec = importlib.util.spec_from_file_location("n064_mut", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def validate_copy(path: Path) -> dict:
    proc = subprocess.run([sys.executable, "-B", str(QUERY), "--network", str(path), "validate"],
                          cwd=REPO, capture_output=True, text=True)
    return {"returncode": proc.returncode, "detected": proc.returncode != 0,
            "stdout": proc.stdout.strip()[:300],
            "stderr_summary": " | ".join(x.strip() for x in proc.stderr.splitlines()[:4])[:500]}


def main() -> int:
    n064 = load_n064()
    raw = subprocess.check_output(["git", "-C", str(REPO), "show", f"{SRC_COMMIT}:science/network/network.json"])
    src_sha = hashlib.sha256(raw).hexdigest()
    if src_sha != EXPECTED_SRC_NETWORK_SHA:
        print(f"FAIL-CLOSED: source network sha {src_sha} != {EXPECTED_SRC_NETWORK_SHA}", file=sys.stderr)
        return 2
    query_sha = hashlib.sha256(QUERY.read_bytes()).hexdigest()
    if query_sha != EXPECTED_QUERY_SHA:
        print(f"FAIL-CLOSED: query.py sha {query_sha} != {EXPECTED_QUERY_SHA}", file=sys.stderr)
        return 2
    base = json.loads(raw.decode("utf-8"))
    results = []
    with tempfile.TemporaryDirectory(prefix="n069-") as tmp:
        tmp = Path(tmp)
        clean = tmp / "clean.json"
        clean.write_text(json.dumps(base, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        clean_res = validate_copy(clean)
        for cid, desc, predicted in n064.CASES:
            mutated = n064.mutate(base, cid)
            p = tmp / f"{cid}.json"
            p.write_text(json.dumps(mutated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            res = validate_copy(p)
            results.append({"id": cid, "description": desc,
                            "n064_predicted_detected": predicted,
                            "observed_detected": res["detected"],
                            "returncode": res["returncode"],
                            "stderr_summary": res["stderr_summary"]})
        hist = []
        for name, commit in HISTORICAL:
            data = subprocess.check_output(["git", "-C", str(REPO), "show", f"{commit}:science/network/network.json"])
            p = tmp / f"{name}.json"
            p.write_text(data.decode("utf-8"), encoding="utf-8")
            res = validate_copy(p)
            hist.append({"name": name, "commit": commit, **res})
    summary = {
        "clean": clean_res,
        "n064_cases_detected": [r["id"] for r in results if r["observed_detected"]],
        "n064_cases_not_detected": [r["id"] for r in results if not r["observed_detected"]],
        "historical_not_ok": [h["name"] for h in hist if h["returncode"] != 0],
    }
    payload = {
        "study": "N069 validator 9-miss fix verification",
        "source_commit": SRC_COMMIT,
        "query_sha256_after_fix": query_sha,
        "clean": clean_res,
        "n064_case_results": results,
        "historical_snapshots": hist,
        "summary": summary,
    }
    (HERE / "results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
