#!/usr/bin/env python3
"""Generate a counterfactual research-network variant without modifying main network."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "network.json"
ABLATE = {"Q_PR001", "E_PR001", "R_PR001", "Q_METHOD", "E_METHOD", "R_METHOD"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["ablate_pr001"], required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    net = json.loads(DATA.read_text(encoding="utf-8"))
    if args.mode == "ablate_pr001":
        remove = ABLATE
        net["nodes"] = [n for n in net["nodes"] if n["id"] not in remove]
        net["edges"] = [e for e in net["edges"] if e["from"] not in remove and e["to"] not in remove]
        for b in net["branches"]:
            b["node_refs"] = [n for n in b.get("node_refs", []) if n not in remove]
        pos = net["current_position"]
        pos["refuted_paths"] = [n for n in pos.get("refuted_paths", []) if n not in remove]
        pos["stopped_paths"] = [n for n in pos.get("stopped_paths", []) if n not in remove]
        pos["summary"] = ("反事实变体：移除 PR001/N026/N039 相关节点与边（假设这些实验未发生）；"
                          "其余网络/能力保留。")
        net["meta"]["counterfactual"] = "ablate_pr001: removed Q_PR001,E_PR001,R_PR001,Q_METHOD,E_METHOD,R_METHOD"
    Path(args.output).write_text(json.dumps(net, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.output} ({len(net['nodes'])} nodes, {len(net['edges'])} edges)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
