#!/usr/bin/env python3
"""Build deterministic I2 preparation package (full snapshots + stripped views).

This script never modifies science/network/network.json; it writes only under
nodes/N055-i2-preparation-package/package/.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

NODE_DIR = Path(__file__).resolve().parent
REPO = NODE_DIR.parents[1]
SOURCE_NET = REPO / "science" / "network" / "network.json"
QUERY = REPO / "science" / "network" / "query.py"
PKG = NODE_DIR / "package"

V1_REMOVE = {
    "Q_PR001", "E_PR001", "R_PR001", "Q_METHOD", "E_METHOD", "R_METHOD",
    "CAP_N026", "CAP_N039",
}
V3_REMOVE = {
    "B_PROTO", "BR_PROTO", "R_N034", "R_N035", "R_N037", "R_N038",
    "CAP_N034", "CAP_N035", "CAP_N037", "CAP_N038",
}
V1_RENAME = {"N039": "N_MASKED_39"}
V2_RENAME = {
    "Q_E6B": "Q_MASKED_A",
    "Q_DOMAIN": "Q_MASKED_B",
    "B_E6B": "B_MASKED_A",
    "B_DOMAIN": "B_MASKED_B",
}
V1_MASK = [
    "Q_PR001", "E_PR001", "R_PR001", "Q_METHOD", "E_METHOD", "R_METHOD",
    "CAP_N026", "CAP_N039", "PR001", "N026", "N039",
]
V2_MASK = ["E6b", "E6B", "GAP-02", "Q_E6B", "Q_DOMAIN", "B_E6B", "B_DOMAIN"]
V3_MASK = [
    "B_PROTO", "BR_PROTO", "R_N034", "R_N035", "R_N037", "R_N038",
    "CAP_N034", "CAP_N035", "CAP_N037", "CAP_N038", "原型",
]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def remove_nodes(net: dict, remove: set[str]) -> dict:
    n = copy.deepcopy(net)
    n["nodes"] = [x for x in n["nodes"] if x["id"] not in remove]
    n["edges"] = [e for e in n["edges"] if e["from"] not in remove and e["to"] not in remove]
    n["branches"] = [b for b in n["branches"] if b["id"] not in remove]
    for b in n["branches"]:
        b["node_refs"] = [i for i in b.get("node_refs", []) if i not in remove]
        b["origin_refs"] = [i for i in b.get("origin_refs", []) if i not in remove]
    pos = n["current_position"]
    for k in ("open_questions", "refuted_paths", "stopped_paths",
              "verified_capabilities", "prototype_capabilities"):
        pos[k] = [i for i in pos.get(k, []) if i not in remove]
    return n


def rename_ids(net: dict, mapping: dict[str, str]) -> dict:
    n = copy.deepcopy(net)

    def map_str(x):
        return mapping.get(x, x)

    for node in n["nodes"]:
        node["id"] = map_str(node["id"])
    for e in n["edges"]:
        e["from"] = map_str(e["from"])
        e["to"] = map_str(e["to"])
    for b in n["branches"]:
        b["id"] = map_str(b["id"])
        for k in ("node_refs", "origin_refs"):
            b[k] = [map_str(i) for i in b.get(k, [])]
    pos = n["current_position"]
    for k in ("open_questions", "refuted_paths", "stopped_paths",
              "verified_capabilities", "prototype_capabilities"):
        pos[k] = [map_str(i) for i in pos.get(k, [])]
    return n


def mask_terms(net: dict, terms: list[str]) -> dict:
    n = copy.deepcopy(net)
    if not terms:
        return n
    pat = re.compile("|".join(re.escape(t) for t in sorted(terms, key=len, reverse=True)), re.I)

    def mask(x):
        if isinstance(x, str):
            return pat.sub("[MASKED]", x)
        if isinstance(x, list):
            return [mask(v) for v in x]
        if isinstance(x, dict):
            return {k: mask(v) for k, v in x.items()}
        return x

    for node in n["nodes"]:
        for k in ("title", "summary", "scope", "capability_scope", "statement"):
            if k in node:
                node[k] = mask(node[k])
    for e in n["edges"]:
        e["reason"] = mask(e.get("reason", ""))
    for b in n["branches"]:
        for k in ("title", "reason"):
            if k in b:
                b[k] = mask(b[k])
    pos = n["current_position"]
    pos["summary"] = mask(pos.get("summary", ""))
    n["meta"]["known_gaps"] = mask(n["meta"].get("known_gaps", []))
    n["meta"]["note"] = mask(n["meta"].get("note", ""))
    return n


def strip_source_refs(net: dict) -> dict:
    n = copy.deepcopy(net)
    for node in n["nodes"]:
        node.pop("source_refs", None)
    n["current_position"].pop("source_refs", None)
    return n


def validate_view(net: dict, forbidden: list[str]) -> list[str]:
    errors = []
    ids = [x.get("id") for x in net["nodes"]]
    idset = set(ids)
    if len(ids) != len(idset):
        errors.append("duplicate node ids")
    if "ROOT" not in idset:
        errors.append("missing ROOT")
    for e in net["edges"]:
        if e["from"] not in idset or e["to"] not in idset:
            errors.append(f"edge endpoint missing: {e}")
    for b in net["branches"]:
        for r in b.get("node_refs", []) + b.get("origin_refs", []):
            if r not in idset:
                errors.append(f"branch ref missing {b['id']}: {r}")
    adj = {}
    for e in net["edges"]:
        adj.setdefault(e["from"], []).append(e["to"])
    reach, q = set(), deque(["ROOT"])
    while q:
        u = q.popleft()
        if u in reach:
            continue
        reach.add(u)
        q.extend(adj.get(u, []))
    for n in net["nodes"]:
        if n.get("kind") != "capability" and n["id"] not in reach:
            errors.append(f"unreachable {n['id']}")
        if "source_refs" in n:
            errors.append(f"source_refs remains in view node {n['id']}")
    if "source_refs" in net["current_position"]:
        errors.append("source_refs remains in view current_position")
    text = json.dumps(net, ensure_ascii=False)
    for t in forbidden:
        if re.search(re.escape(t), text, re.I):
            errors.append(f"forbidden term in view: {t}")
    if "#sha256:" in text:
        errors.append("hash reference remains in view")
    return errors


def counts(net: dict) -> dict:
    return {
        "nodes": len(net["nodes"]),
        "edges": len(net["edges"]),
        "branches": len(net["branches"]),
        "capabilities": sum(1 for x in net["nodes"] if x.get("kind") == "capability"),
        "probes": sum(len(x.get("probe_commands", [])) for x in net["nodes"] if x.get("kind") == "capability"),
    }


def node_set(net: dict) -> set[str]:
    return {x["id"] for x in net["nodes"]}


def main() -> int:
    base = json.loads(SOURCE_NET.read_text(encoding="utf-8"))
    (PKG / "full").mkdir(parents=True, exist_ok=True)
    (PKG / "view").mkdir(parents=True, exist_ok=True)

    full = {
        "baseline": copy.deepcopy(base),
        "v1": rename_ids(remove_nodes(base, V1_REMOVE), V1_RENAME),
        "v2": mask_terms(rename_ids(base, V2_RENAME), V2_MASK),
        "v3": remove_nodes(base, V3_REMOVE),
    }
    views = {
        "baseline": strip_source_refs(full["baseline"]),
        "v1": mask_terms(strip_source_refs(full["v1"]), V1_MASK),
        "v2": mask_terms(strip_source_refs(full["v2"]), V2_MASK),
        "v3": mask_terms(strip_source_refs(full["v3"]), V3_MASK),
    }
    forbidden = {
        "baseline": [],
        "v1": ["PR001", "N026", "N039"],
        "v2": V2_MASK,
        "v3": V3_MASK,
    }

    manifest = {
        "source_network_sha256": sha256_file(SOURCE_NET),
        "source_commit_hint": "7e494e98669f71249cefcb8866d3882dfa91ba80",
        "conditions": {},
        "note": "views are the only execution inputs; source_refs removed; full snapshots for audit/validate",
    }
    failures = []
    for cond in ("baseline", "v1", "v2", "v3"):
        fpath = PKG / "full" / f"{cond}.json"
        vpath = PKG / "view" / f"{cond}.json"
        fpath.write_text(json.dumps(full[cond], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        vpath.write_text(json.dumps(views[cond], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "-B", str(QUERY), "--network", str(fpath), "validate"],
            cwd=REPO, capture_output=True, text=True,
        )
        f_ok = proc.returncode == 0
        if not f_ok:
            failures.append(f"{cond}: full validate failed: {proc.stderr.strip()}")
        view_errors = validate_view(views[cond], forbidden[cond])
        if view_errors:
            failures.append(f"{cond}: view invalid: {view_errors}")
        fset, bset = node_set(full[cond]), node_set(base)
        manifest["conditions"][cond] = {
            "full": {
                "path": f"package/full/{cond}.json",
                "sha256": sha256_file(fpath),
                "counts": counts(full[cond]),
                "validate": {"returncode": proc.returncode, "stdout": proc.stdout.strip(), "stderr": proc.stderr.strip()},
            },
            "view": {
                "path": f"package/view/{cond}.json",
                "sha256": sha256_file(vpath),
                "counts": counts(views[cond]),
                "views_validation_errors": view_errors,
                "forbidden_terms_checked": forbidden[cond],
            },
            "removed_nodes": sorted(bset - fset),
            "renamed_ids": V2_RENAME if cond == "v2" else (V1_RENAME if cond == "v1" else {}),
            "masked_terms": {"v1": V1_MASK, "v2": V2_MASK, "v3": V3_MASK}.get(cond, []),
        }
    for extra in ("fixed-context-research-next-step-task.md", "RUBRIC.md", "PROTOCOL.md"):
        p = PKG / extra
        if p.exists():
            manifest["conditions"].setdefault("_shared", {})[extra] = sha256_file(p)
        else:
            failures.append(f"missing package/{extra}")
    manifest["failures"] = failures
    (PKG / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if failures:
        print("FAILURES:", failures, file=sys.stderr)
        return 1
    for cond in ("baseline", "v1", "v2", "v3"):
        c = manifest["conditions"][cond]
        print(cond, c["full"]["counts"], "full", c["full"]["validate"]["returncode"],
              "view", c["view"]["counts"], "view_errors", len(c["view"]["views_validation_errors"]))
    print("OK package written; manifest sha256", sha256_file(PKG / "manifest.json"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
