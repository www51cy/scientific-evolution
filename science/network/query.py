#!/usr/bin/env python3
"""N040 research reasoning network read-only query/validation CLI."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "network.json"
REF_RE = re.compile(r"^([0-9a-f]{40}):([^#]+)#sha256:([0-9a-f]{64})$")
ENGINEERING_STATUSES = {"PASS", "PARTIAL", "FAIL", "PENDING", "N/A"}
SCIENTIFIC_STATUSES = {
    "SUPPORTED",
    "SUPPORTED_LIMITED",
    "REFUTED",
    "INCONCLUSIVE",
    "BLOCKED",
    "N/A",
}
NODE_KINDS = {"intent", "question", "experiment", "result", "conclusion", "branch", "capability"}
EDGE_TYPES = {"expands", "derives", "supports", "corrects", "leads_to", "returns_to", "informs"}
BRANCH_STATUSES = {
    "active", "returned", "returned_limited", "open_partial", "not_started",
    "stopped", "stopped_partial", "completed",
}
CURRENT_REF_KEYS = (
    "open_questions", "refuted_paths", "stopped_paths",
    "verified_capabilities", "prototype_capabilities",
)
VERSION_RE = re.compile(r"\d+\.\d+")


def load(path=None):
    p = Path(path) if path else DATA
    return json.loads(p.read_text(encoding="utf-8"))


def index(net):
    return {n["id"]: n for n in net["nodes"]}


def cmd_position(net):
    pos = net["current_position"]
    nodes = index(net)
    print("ROOT:", net["meta"]["root_intent"])
    print("MAINLINE:", pos["mainline"])
    print("SUMMARY:", pos["summary"])
    print("OPEN_QUESTIONS:")
    for qid in pos["open_questions"]:
        print(f"  - {qid}: {nodes[qid]['title']} [{nodes[qid]['status']}]")
    print("REFUTED_PATHS:")
    for rid in pos["refuted_paths"]:
        print(f"  - {rid}: {nodes[rid]['title']}")
    print("STOPPED_PATHS:")
    for rid in pos["stopped_paths"]:
        print(f"  - {rid}: {nodes[rid]['title']}")
    print("BRANCHES:")
    for b in net["branches"]:
        print(f"  - {b['id']} [{b['status']}]: {b['title']} — {b['reason']}")
    print("VERIFIED_CAPABILITIES:", ", ".join(pos["verified_capabilities"]))
    print("PROTOTYPE_CAPABILITIES:", ", ".join(pos["prototype_capabilities"]))
    if net.get("meta", {}).get("known_gaps"):
        print("KNOWN_GAPS:")
        for gap in net["meta"]["known_gaps"]:
            print("  -", gap)


def cmd_path(net, target):
    adj = {}
    for e in net["edges"]:
        adj.setdefault(e["from"], []).append(e)
    q = deque([("ROOT", [])])
    seen = {"ROOT"}
    while q:
        node, path = q.popleft()
        if node == target:
            print("PATH ROOT ->", target)
            for step in path:
                print(f"  {step['from']} --{step['type']}--> {step['to']}: {step['reason']}")
            return 0
        for e in adj.get(node, []):
            if e["to"] not in seen:
                seen.add(e["to"])
                q.append((e["to"], path + [e]))
    print(f"NO PATH from ROOT to {target}")
    return 1


def cmd_branches(net):
    for b in net["branches"]:
        print(f"{b['id']} [{b['status']}] {b['title']}")
        print(f"  origin={','.join(b['origin_refs'])}")
        print(f"  reason={b['reason']}")
        print(f"  nodes={','.join(b['node_refs'])}")


def cmd_refuted(net):
    for n in net["nodes"]:
        if n["status"] in ("refuted", "stopped_partial", "blocked"):
            print(f"{n['id']} [{n['status']}] {n['title']}")
            print(f"  refs={n['source_refs'][0]}")


def cmd_capabilities(net):
    for n in net["nodes"]:
        if n["kind"] == "capability":
            print(f"{n['id']} [{n['status']}] {n['title']}")
            print(f"  scope={n.get('capability_scope','')}")
            print("  probes=" + " ; ".join(" ".join(c) for c in n.get("probe_commands", [])))


def cmd_next(net):
    nodes = index(net)
    for qid in net["current_position"]["open_questions"]:
        n = nodes[qid]
        print(f"{qid} [{n['status']}] {n['title']}")
        for b in net["branches"]:
            if qid in b["node_refs"]:
                print(f"  branch={b['id']} status={b['status']}: {b['reason']}")


def cmd_node(net, nid):
    nodes = index(net)
    if nid not in nodes:
        print("UNKNOWN node", nid)
        return 1
    print(json.dumps(nodes[nid], ensure_ascii=False, indent=2))
    print("INCOMING:")
    for e in net["edges"]:
        if e["to"] == nid:
            print(f"  {e['from']} --{e['type']}--> {nid}: {e['reason']}")
    print("OUTGOING:")
    for e in net["edges"]:
        if e["from"] == nid:
            print(f"  {nid} --{e['type']}--> {e['to']}: {e['reason']}")
    return 0


def verify_ref(ref, cache):
    m = REF_RE.match(ref)
    if not m:
        return f"bad ref format: {ref}"
    if ref in cache:
        return cache[ref]
    commit, path, expected = m.groups()
    try:
        data = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{commit}:{path}"],
                                       stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        err = f"cannot resolve {commit}:{path}"
        cache[ref] = err
        return err
    actual = hashlib.sha256(data).hexdigest()
    err = None if actual == expected else f"sha mismatch {commit}:{path} expected {expected} got {actual}"
    cache[ref] = err
    return err


def validate(net, check_hashes=True):
    errors = []
    nodes = net.get("nodes", [])
    ids = [n.get("id") for n in nodes]
    if len(ids) != len(set(ids)):
        errors.append("duplicate node ids")
    if "ROOT" not in ids:
        errors.append("missing ROOT")
    nodes_by_id = {n.get("id"): n for n in nodes}
    if net.get("meta", {}).get("root_intent") != nodes_by_id.get("ROOT", {}).get("statement"):
        errors.append("root intent mismatch")
    version = net.get("meta", {}).get("version")
    if not isinstance(version, str) or not VERSION_RE.fullmatch(version):
        errors.append(f"bad meta.version: {version!r}")
    seen_edges = set()
    for e in net.get("edges", []):
        if e.get("from") not in nodes_by_id or e.get("to") not in nodes_by_id:
            errors.append(f"edge endpoint missing: {e}")
        if not (isinstance(e.get("type"), str) and e.get("type") in EDGE_TYPES):
            errors.append(f"bad edge type {e.get('from')}->{e.get('to')}: {e.get('type')!r}")
        reason = e.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            errors.append(f"missing edge reason {e.get('from')}->{e.get('to')}")
        key = (e.get("from"), e.get("to"), e.get("type"))
        if key in seen_edges:
            errors.append(f"duplicate edge {key}")
        seen_edges.add(key)
    for b in net.get("branches", []):
        if not (isinstance(b.get("status"), str) and b.get("status") in BRANCH_STATUSES):
            errors.append(f"bad branch status {b.get('id')}: {b.get('status')!r}")
        for ref in b.get("node_refs", []) + b.get("origin_refs", []):
            if ref not in nodes_by_id:
                errors.append(f"branch {b.get('id')} unknown node {ref}")
    # reachability from ROOT for non-capability nodes
    adj = {}
    for e in net.get("edges", []):
        adj.setdefault(e["from"], []).append(e["to"])
    reach = set()
    q = deque(["ROOT"])
    while q:
        u = q.popleft()
        if u in reach:
            continue
        reach.add(u)
        q.extend(adj.get(u, []))
    for n in nodes:
        if not (isinstance(n.get("kind"), str) and n.get("kind") in NODE_KINDS):
            errors.append(f"bad node kind {n['id']}: {n.get('kind')!r}")
        title = n.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"missing/empty node title {n['id']}")
        if n.get("kind") != "capability" and n["id"] not in reach:
            errors.append(f"unreachable non-capability node {n['id']}")
        if not n.get("source_refs"):
            errors.append(f"missing source_refs {n['id']}")
        for ref in n.get("source_refs", []):
            if not REF_RE.match(ref):
                errors.append(f"bad source ref {n['id']}: {ref}")
            elif check_hashes:
                err = verify_ref(ref, {})
                if err:
                    errors.append(f"{n['id']}: {err}")
        eng = n.get("engineering_status")
        if eng is not None and (not isinstance(eng, str) or eng not in ENGINEERING_STATUSES):
            errors.append(f"bad engineering_status {n['id']}: {eng}")
        sci = n.get("scientific_status")
        if sci is not None and (not isinstance(sci, str) or sci not in SCIENTIFIC_STATUSES):
            errors.append(f"bad scientific_status {n['id']}: {sci}")
        if "scope" in n and not isinstance(n["scope"], str):
            errors.append(f"bad scope {n['id']}: {n['scope']!r}")
    pos = net.get("current_position", {})
    for key in CURRENT_REF_KEYS:
        vals = pos.get(key, [])
        if not isinstance(vals, list):
            errors.append(f"current_position.{key} is not a list")
            continue
        for ref in vals:
            if not isinstance(ref, str) or ref not in nodes_by_id:
                errors.append(f"current_position.{key} unknown node {ref!r}")
    for ref in pos.get("source_refs", []):
        if check_hashes:
            err = verify_ref(ref, {})
            if err:
                errors.append(f"current_position: {err}")
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1
    print(f"OK: network valid ({len(nodes)} nodes, {len(net.get('edges', []))} edges, {len(net.get('branches', []))} branches)")
    return 0


def cmd_verify_capabilities(net, only=None):
    matched = 0
    failed = 0
    for n in net["nodes"]:
        if n["kind"] != "capability":
            continue
        if only and n["id"] != only:
            continue
        matched += 1
        for cmd in n.get("probe_commands", []):
            p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            ok = p.returncode == 0
            print(f"{'PASS' if ok else 'FAIL'} {n['id']}: {' '.join(cmd)} (exit {p.returncode})")
            if not ok:
                failed += 1
                if p.stderr:
                    print(p.stderr[-1000:])
    if only and matched == 0:
        print(f"UNKNOWN capability: {only}")
        return 1
    if failed:
        print(f"FAIL: {failed} capability probes failed")
        return 1
    print("OK: all capability probes passed")
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--network", default=str(DATA))
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("position")
    p = sub.add_parser("path"); p.add_argument("--to", required=True)
    sub.add_parser("branches")
    sub.add_parser("refuted")
    sub.add_parser("capabilities")
    sub.add_parser("next")
    p = sub.add_parser("node"); p.add_argument("--id", required=True)
    sub.add_parser("validate")
    p = sub.add_parser("verify-capabilities"); p.add_argument("--id")
    args = parser.parse_args()
    net = load(args.network)
    if args.cmd == "position": cmd_position(net)
    elif args.cmd == "path": return cmd_path(net, args.to)
    elif args.cmd == "branches": cmd_branches(net)
    elif args.cmd == "refuted": cmd_refuted(net)
    elif args.cmd == "capabilities": cmd_capabilities(net)
    elif args.cmd == "next": cmd_next(net)
    elif args.cmd == "node": return cmd_node(net, args.id)
    elif args.cmd == "validate": return validate(net)
    elif args.cmd == "verify-capabilities": return cmd_verify_capabilities(net, args.id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
