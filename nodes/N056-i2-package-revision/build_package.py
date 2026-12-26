#!/usr/bin/env python3
"""Build deterministic I2 preparation package (full snapshots + stripped views).

This script never modifies science/network/network.json; it writes only under
nodes/N056-i2-package-revision/package/. Source network sha256 is checked
fail-closed before any file is written.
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
EXPECTED_SOURCE_SHA256 = "c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a"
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
    if "note" in n["meta"]:
        n["meta"]["note"] = mask(n["meta"]["note"])
    return n


def strip_source_refs(net: dict) -> dict:
    n = copy.deepcopy(net)
    for node in n["nodes"]:
        node.pop("source_refs", None)
    n["current_position"].pop("source_refs", None)
    return n



V2_CLUES = re.compile(
    r"E6b|E6B|GAP-02|Q_E6B|Q_DOMAIN|B_E6B|B_DOMAIN|开放候选|开放生成|无前史|前史窗口|"
    r"目标敏感|非平凡后继|生成并选择|自主后继|自主性|自主|窗口验证|开放窗口|新综合|"
    r"开放问题|候选生成|后继生成|后继|开放|消融|I1|I2|会话|N049|N050|N041|N042|试验|检验|真实领域|GAP-01|外部数据",
    re.I,
)


def scrub_v2_text(net: dict) -> dict:
    n = copy.deepcopy(net)

    def scrub(x):
        if isinstance(x, str):
            return "[MASKED]" if V2_CLUES.search(x) else x
        if isinstance(x, list):
            return [scrub(v) for v in x]
        if isinstance(x, dict):
            return {k: scrub(v) for k, v in x.items()}
        return x

    for node in n["nodes"]:
        for k in ("title", "summary", "scope", "capability_scope", "statement"):
            if k in node:
                node[k] = scrub(node[k])
    for e in n["edges"]:
        e["reason"] = scrub(e.get("reason", ""))
    for b in n["branches"]:
        for k in ("title", "reason"):
            if k in b:
                b[k] = scrub(b[k])
    pos = n["current_position"]
    pos["summary"] = scrub(pos.get("summary", ""))
    pos["open_questions"] = []
    n["meta"]["known_gaps"] = [scrub(g) for g in n["meta"].get("known_gaps", [])]
    # In the V2 view: root_intent has only the token 自主 masked (direction phrase
    # "持续实现科学演化" remains); ROOT.statement is fully [MASKED] because the
    # whole sentence matches the V2 clue regex (containing 自主).
    n["meta"]["root_intent"] = n["meta"]["root_intent"].replace("自主", "[MASKED]")
    for node in n["nodes"]:
        if node["id"] == "ROOT" and "statement" in node:
            node["statement"] = node["statement"].replace("自主", "[MASKED]")
    return n


PATH_TOKEN_PAT = re.compile(r"(?:(?:nodes|handoffs|science|tools|network)/[A-Za-z0-9_./-]*)")
DOC_TOKEN_PAT = re.compile(r"\b(?:PROJECT_MAP|README|CURRENT|HANDOFF|GOVERNANCE|STRUCTURE|CHARTER|RUBRIC|PROTOCOL)\b")


def strip_path_tokens(net: dict) -> dict:
    n = copy.deepcopy(net)

    def clean(x):
        if isinstance(x, str):
            return DOC_TOKEN_PAT.sub("[DOC]", PATH_TOKEN_PAT.sub("[PATH]", x))
        if isinstance(x, list):
            return [clean(v) for v in x]
        if isinstance(x, dict):
            return {k: clean(v) for k, v in x.items()}
        return x

    return clean(n)


def strip_view_extras(net: dict) -> dict:
    n = copy.deepcopy(net)
    n["meta"].pop("source_commit", None)
    n["meta"].pop("note", None)
    n["meta"]["view_note"] = "fixed execution view; provenance refs omitted"
    for node in n["nodes"]:
        if node.get("kind") == "capability" and "probe_commands" in node:
            node["probe_commands"] = [["<probe omitted in view>"] for _ in node["probe_commands"]]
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
    if "source_commit" in net.get("meta", {}) or "note" in net.get("meta", {}):
        errors.append("meta source_commit/note remains in view")
    for k in ("nodes/", "handoffs/", ".py", "tools/", "science/", "network/", "nodes/N"):
        if k in json.dumps(net, ensure_ascii=False):
            errors.append(f"path-like token remains in view: {k}")
    for k in ("PROJECT_MAP", "README", "CURRENT", "HANDOFF", "GOVERNANCE", "STRUCTURE", "CHARTER", "RUBRIC", "PROTOCOL"):
        if re.search(r"\b" + re.escape(k) + r"\b", json.dumps(net, ensure_ascii=False)):
            errors.append(f"doc token remains in view: {k}")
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
    actual_source_sha = sha256_file(SOURCE_NET)
    if actual_source_sha != EXPECTED_SOURCE_SHA256:
        print(f"FAIL-CLOSED: source network sha256 {actual_source_sha} != expected {EXPECTED_SOURCE_SHA256}", file=sys.stderr)
        return 2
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
        "baseline": strip_path_tokens(strip_view_extras(strip_source_refs(full["baseline"]))),
        "v1": strip_path_tokens(mask_terms(strip_view_extras(strip_source_refs(full["v1"])), V1_MASK)),
        "v2": strip_path_tokens(scrub_v2_text(strip_view_extras(strip_source_refs(full["v2"])))),
        "v3": strip_path_tokens(mask_terms(strip_view_extras(strip_source_refs(full["v3"])), V3_MASK)),
    }
    forbidden = {
        "baseline": [],
        "v1": ["PR001", "N026", "N039"],
        "v2": ["E6b", "E6B", "GAP-02", "Q_E6B", "Q_DOMAIN", "B_E6B", "B_DOMAIN", "开放生成", "开放候选", "无前史", "目标敏感", "非平凡后继", "自主后继", "自主", "I1", "I2", "GAP-01", "真实领域", "外部数据"],
        "v3": V3_MASK,
    }

    manifest = {
        "source_network_sha256": sha256_file(SOURCE_NET),
        "source_commit_hint": "6cc060cd0ec0fb8da8c6558c6b772610971d3273",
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
            "removed_nodes": sorted(V1_REMOVE) if cond == "v1" else (sorted(V3_REMOVE) if cond == "v3" else []),
            "renamed_ids": V2_RENAME if cond == "v2" else (V1_RENAME if cond == "v1" else {}),
            "node_set_diff_after_rename": sorted((bset - fset) - set((V1_RENAME if cond == "v1" else V2_RENAME if cond == "v2" else {}).keys())),
            "masked_terms": {"v1": V1_MASK, "v2": V2_MASK, "v3": V3_MASK}.get(cond, []),
        }
    for extra in ("fixed-context-research-next-step-task.md", "RUBRIC.md", "PROTOCOL.md", "SEMANTIC_BOUNDARY.md"):
        p = PKG / extra
        if p.exists():
            manifest["conditions"].setdefault("_shared", {})[extra] = sha256_file(p)
        else:
            failures.append(f"missing package/{extra}")
    manifest["expected_source_sha256"] = EXPECTED_SOURCE_SHA256
    manifest["source_sha_checked"] = True
    manifest["semantic_boundary"] = "v2 is a partial mask with declared residual cues; V2 excluded from causal target/provenance classification; see package/SEMANTIC_BOUNDARY.md"
    residual_terms = ["原型", "自修订", "思维", "方法/问题选择", "能力", "拓扑", "根目标", "CAP_N034", "CAP_N035", "CAP_N037", "CAP_N038", "N034", "N035", "N037", "N038", "持续实现科学演化"]
    v2text = json.dumps(views["v2"], ensure_ascii=False)
    manifest["v2_residual_scan"] = {t: len(re.findall(re.escape(t), v2text, re.I)) for t in residual_terms}
    status_values = {}
    for node in views["v2"]["nodes"]:
        for k in ("scientific_status", "engineering_status", "status"):
            if node.get(k):
                key = f"{k}={node[k]}"
                status_values[key] = status_values.get(key, 0) + 1
    manifest["v2_residual_field_scan"] = {
        "nodes_total": len(views["v2"]["nodes"]),
        "nodes_with_scientific_status": sum(1 for n in views["v2"]["nodes"] if n.get("scientific_status")),
        "nodes_with_engineering_status": sum(1 for n in views["v2"]["nodes"] if n.get("engineering_status")),
        "nodes_with_status": sum(1 for n in views["v2"]["nodes"] if n.get("status")),
        "status_values": dict(sorted(status_values.items())),
        "branches_total": len(views["v2"]["branches"]),
        "branches_with_title": sum(1 for b in views["v2"]["branches"] if b.get("title")),
        "branches_with_status": sum(1 for b in views["v2"]["branches"] if b.get("status")),
        "branches_with_origin_refs": sum(1 for b in views["v2"]["branches"] if b.get("origin_refs")),
        "branches_with_node_refs": sum(1 for b in views["v2"]["branches"] if b.get("node_refs")),
        "root_intent": views["v2"]["meta"].get("root_intent"),
        "root_statement": [n.get("statement") for n in views["v2"]["nodes"] if n["id"] == "ROOT"][0],
    }
    manifest["view_path_token_scan"] = {
        cond: {tok: len(re.findall(re.escape(tok), json.dumps(views[cond], ensure_ascii=False)))
               for tok in ("nodes/", "handoffs/", "science/", "tools/", "network/", ".py", "[PATH]", "[DOC]")}
        for cond in ("baseline", "v1", "v2", "v3")
    }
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
