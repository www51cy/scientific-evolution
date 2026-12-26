#!/usr/bin/env python3
"""N064: single-fault injection on a fixed network.json snapshot to probe query.py validate boundary.

Reads network.json from fixed commit into /tmp, applies one mutation per case, runs
`query.py --network <copy> validate`. Never modifies the working tree or query.py.
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "results.json"
SRC_COMMIT = "504fefa42da4cf475f697a85061a17b52761998e"
SRC_NETWORK_SHA = "7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8"
QUERY = REPO / "science" / "network" / "query.py"
EXPECTED_QUERY_SHA = "bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a"

CASES = [
    ("V1", "duplicate node id (N016 id -> N015)", True),
    ("V2", "delete ROOT node", True),
    ("V3", "edge endpoint set to missing node", True),
    ("V4", "B_MAIN.node_refs add missing node", True),
    ("V5", "add isolated non-capability node N999 with valid source_refs", True),
    ("V6", "N015 first source_ref malformed 'badref'", True),
    ("V7", "N015 first source_ref expected sha last char altered", True),
    ("V8", "N015 engineering_status -> BOGUS", True),
    ("V9", "N015 scientific_status -> BOGUS", True),
    ("V10", "N015 scope -> 123 (non-string)", True),
    ("V11", "meta.root_intent changed", True),
    ("V12", "N015 source_refs emptied []", True),
    ("V13", "current_position.open_questions add Q_NOSUCH", False),
    ("V14", "current_position.refuted_paths add R_NOSUCH", False),
    ("V15", "first edge type -> bogus_type", False),
    ("V16", "first edge reason deleted", False),
    ("V17", "B_MAIN status -> bogus_status", False),
    ("V18", "N015 kind -> wrongkind", False),
    ("V19", "N015 title deleted", False),
    ("V20", "append duplicate of first edge", False),
    ("V21", "meta.version -> 999", False),
]


def node_by_id(net, nid):
    for n in net["nodes"]:
        if n["id"] == nid:
            return n
    raise KeyError(nid)


def mutate(net, cid):
    n = copy.deepcopy(net)
    if cid == "V1":
        node_by_id(n, "N016")["id"] = "N015"
    elif cid == "V2":
        n["nodes"] = [x for x in n["nodes"] if x["id"] != "ROOT"]
    elif cid == "V3":
        n["edges"][0]["to"] = "NO_SUCH_NODE"
    elif cid == "V4":
        for b in n["branches"]:
            if b["id"] == "B_MAIN":
                b["node_refs"].append("NO_SUCH_NODE")
    elif cid == "V5":
        ref = node_by_id(n, "N015")["source_refs"][0]
        n["nodes"].append({"id": "N999", "kind": "conclusion", "title": "orphan",
                           "status": "completed", "summary": "orphan",
                           "engineering_status": "PASS", "scientific_status": "N/A",
                           "scope": "orphan", "source_refs": [ref]})
    elif cid == "V6":
        node_by_id(n, "N015")["source_refs"][0] = "badref"
    elif cid == "V7":
        ref = node_by_id(n, "N015")["source_refs"][0]
        assert "#sha256:" in ref
        prefix, h = ref.rsplit("#sha256:", 1)
        flipped = h[:-1] + ("0" if h[-1] != "0" else "1")
        node_by_id(n, "N015")["source_refs"][0] = prefix + "#sha256:" + flipped
    elif cid == "V8":
        node_by_id(n, "N015")["engineering_status"] = "BOGUS"
    elif cid == "V9":
        node_by_id(n, "N015")["scientific_status"] = "BOGUS"
    elif cid == "V10":
        node_by_id(n, "N015")["scope"] = 123
    elif cid == "V11":
        n["meta"]["root_intent"] = "changed root intent for test"
    elif cid == "V12":
        node_by_id(n, "N015")["source_refs"] = []
    elif cid == "V13":
        n["current_position"]["open_questions"].append("Q_NOSUCH")
    elif cid == "V14":
        n["current_position"]["refuted_paths"].append("R_NOSUCH")
    elif cid == "V15":
        n["edges"][0]["type"] = "bogus_type"
    elif cid == "V16":
        n["edges"][0].pop("reason", None)
    elif cid == "V17":
        for b in n["branches"]:
            if b["id"] == "B_MAIN":
                b["status"] = "bogus_status"
    elif cid == "V18":
        node_by_id(n, "N015")["kind"] = "wrongkind"
    elif cid == "V19":
        node_by_id(n, "N015").pop("title", None)
    elif cid == "V20":
        n["edges"].append(copy.deepcopy(n["edges"][0]))
    elif cid == "V21":
        n["meta"]["version"] = 999
    else:
        raise ValueError(cid)
    return n


def run_validate(path: Path) -> dict:
    proc = subprocess.run(
        [sys.executable, "-B", str(QUERY), "--network", str(path), "validate"],
        cwd=REPO, capture_output=True, text=True,
    )
    return {
        "returncode": proc.returncode,
        "detected": proc.returncode != 0,
        "stdout": proc.stdout.strip()[:300],
        "stderr_summary": " | ".join(x.strip() for x in proc.stderr.splitlines()[:3])[:500],
        "error_lines": [x.strip() for x in proc.stderr.splitlines() if x.strip()][:5],
    }


def main() -> int:
    raw = subprocess.check_output(
        ["git", "-C", str(REPO), "show", f"{SRC_COMMIT}:science/network/network.json"]
    )
    import hashlib
    src_sha = hashlib.sha256(raw).hexdigest()
    assert src_sha == SRC_NETWORK_SHA, (src_sha, SRC_NETWORK_SHA)
    query_sha = hashlib.sha256(QUERY.read_bytes()).hexdigest()
    if query_sha != EXPECTED_QUERY_SHA:
        print(f"FAIL-CLOSED: query.py sha256 {query_sha} != expected {EXPECTED_QUERY_SHA}", file=sys.stderr)
        return 2
    base = json.loads(raw.decode("utf-8"))
    results = []
    with tempfile.TemporaryDirectory(prefix="n064-") as tmp:
        clean_path = Path(tmp) / "clean.json"
        clean_path.write_text(json.dumps(base, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        clean_res = run_validate(clean_path)
        for cid, desc, predicted_detected in CASES:
            mutated = mutate(base, cid)
            p = Path(tmp) / f"{cid}.json"
            p.write_text(json.dumps(mutated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            res = run_validate(p)
            matches = res["detected"] == predicted_detected
            results.append({
                "id": cid, "description": desc,
                "predicted_detected": predicted_detected,
                "observed_detected": res["detected"],
                "matches_prediction": matches,
                **res,
            })
    summary = {
        "clean": {"returncode": clean_res["returncode"], "detected": clean_res["detected"],
                  "stdout": clean_res["stdout"]},
        "predicted_detected_ids": [c[0] for c in CASES if c[2]],
        "predicted_missed_ids": [c[0] for c in CASES if not c[2]],
        "observed_detected_ids": [r["id"] for r in results if r["observed_detected"]],
        "observed_missed_ids": [r["id"] for r in results if not r["observed_detected"]],
        "mismatches": [r["id"] for r in results if not r["matches_prediction"]],
    }
    payload = {
        "study": "N064 network validator fault injection (N015 method reuse)",
        "source_commit": SRC_COMMIT,
        "source_network_sha256": src_sha,
        "validator": f"{SRC_COMMIT}:science/network/query.py",
        "validator_sha256": query_sha,
        "cases": results,
        "summary": summary,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
