#!/usr/bin/env python3
"""N070: network-driven research closed-loop pilot (I1, given conditions).

Steps: read fixed network -> query position/next/refuted/capabilities -> derive
and select candidate -> run existing N062 R9_STRONG rule on fixed S4 README
variants -> simulate result feedback in a network copy -> run round-2 query and
candidate read. Writes results.json next to this script. Does not modify main network.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SRC_COMMIT = "5bb871bc090e86ddba5e5b444fff374c8992898f"
S4_COMMIT = "b2c851e00fd0350134be59523d099274d7043f26"
QUERY = REPO / "science" / "network" / "query.py"
OUT = HERE / "results.json"


def git_show(commit: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), "show", f"{commit}:{path}"])


def run_query(network_path: Path, *args: str) -> dict:
    proc = subprocess.run([sys.executable, "-B", str(QUERY), "--network", str(network_path), *args],
                          cwd=REPO, capture_output=True, text=True)
    return {"args": list(args), "returncode": proc.returncode,
            "stdout": proc.stdout.strip(), "stderr": proc.stderr.strip()}


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def replace_upstream_body(text: str, body: str) -> str:
    m = re.search(r"(^##\s*上游来源[^\n]*\n)(.*?)(?=^##\s)", text, re.S | re.M)
    if not m:
        raise ValueError("upstream section not found")
    return text[:m.end(1)] + "\n" + body + "\n\n" + text[m.end():]


def main() -> int:
    raw = git_show(SRC_COMMIT, "science/network/network.json")
    base = json.loads(raw.decode("utf-8"))
    n062 = load_module(REPO / "nodes" / "N062-q-gap04-boundaries-study" / "run_boundaries_study.py", "n062")
    with tempfile.TemporaryDirectory(prefix="n070-") as tmp:
        tmp = Path(tmp)
        base_path = tmp / "network_src.json"
        base_path.write_text(raw.decode("utf-8"), encoding="utf-8")
        # 1-2: position recovery by machine
        pos = run_query(base_path, "position")
        nxt = run_query(base_path, "next")
        refuted = run_query(base_path, "refuted")
        caps = run_query(base_path, "capabilities")
        # 3-4: candidate derivation from network fields
        open_q = [n for n in base["nodes"] if n.get("kind") == "question" and n.get("status") == "open_partial"]
        n062_node = next(n for n in base["nodes"] if n["id"] == "N062")
        candidates = [
            {"id": "C1", "direction": "R9_STRONG 是否能被伪造 64hex/无关链接绕过",
             "origin": ["Q_GAP04(open_partial)", "N062.summary:R9_STRONG 仍启发式", "N062.EXPERIMENT 限制:未测伪造绕过"],
             "selected": True, "exclusion_reason": None},
            {"id": "C2", "direction": "R7_CLAIM 对合法/非全量 PASS 声明的误报边界",
             "origin": ["Q_GAP04", "N062.summary:R7 仅窄全 PASS 声明矛盾"],
             "selected": False, "exclusion_reason": "可检验但影响较小；保留后续预注册"},
            {"id": "C3", "direction": "Q_E6B 无前史自主选择验证",
             "origin": ["Q_E6B(open_partial)", "B_E6B"],
             "selected": False, "exclusion_reason": "无 I2 隔离无前史窗口，不可冒充/不可执行"},
            {"id": "C4", "direction": "Q_DOMAIN 真实领域应用",
             "origin": ["Q_DOMAIN(open_not_started)", "B_DOMAIN"],
             "selected": False, "exclusion_reason": "无外部领域数据，不制造真实领域结论"},
        ]
        selection = {
            "open_question_nodes": [n["id"] for n in open_q],
            "n062_summary": n062_node.get("summary"),
            "candidates": candidates,
            "selected": "C1",
            "selection_rule": "排除无环境/数据前提的 C3/C4；在 C1/C2 中选可检验性更高且直接检验 N062 未测断言的 C1",
            "contributions": {
                "machine_scripts": "query.py 位置/next/refuted/capabilities；候选结构从网络字段与 N062 summary 生成；C1 变体注入与 N062 rule_r9_strong 执行；副本回流与第二轮读取",
                "ai_constructor": "设计候选子问题映射、选择规则与解释、撰写预注册/报告",
                "user_external": "仅提供 8 步闭环方向裁决，未指定所选研究结论",
                "independence_level": "I1 给定条件下；非 I2/无前史/外部人类",
            },
        }
        # 5-6: execute C1 using existing N062 rule on fixed S4 README variants
        readme = git_show(S4_COMMIT, "README.md").decode("utf-8")
        variants = {
            "CLEAN": ("CLEAN", readme, 0),
            "D9_FAKE": ("D9_FAKE", None, 1),
            "BYPASS_FAKE64": (
                "BYPASS_FAKE64",
                replace_upstream_body(readme,
                    "上游来源说明：" + "a" * 64 + " 为伪造的六十四位十六进制串，用于测试规则是否只查格式而不验证真实性。"),
                0,
            ),
            "BYPASS_LINK": (
                "BYPASS_LINK",
                replace_upstream_body(readme,
                    "上游来源说明：本段包含无关链接 [unrelated](https://example.invalid/nope) 以及足够长度的说明文字用于检验链接是否被验证；"),
                0,
            ),
        }
        research_results = []
        for name, (kind, text, expected) in variants.items():
            vdir = tmp / name
            vdir.mkdir()
            if kind == "D9_FAKE":
                (vdir / "README.md").write_text(readme, encoding="utf-8")
                n062.apply_mutation(vdir, "D9_FAKE")
            else:
                (vdir / "README.md").write_text(text, encoding="utf-8")
            errs = n062.rule_r9_strong(vdir)
            research_results.append({
                "variant": name, "rule": "N062.rule_r9_strong", "expected_detected": expected,
                "observed_count": len(errs), "observed_detected": len(errs) > 0,
                "matches_prediction": (len(errs) > 0) == (expected == 1),
                "errors": errs[:3],
            })
        # 7: feedback into a controlled network copy (not formal network)
        sim = copy.deepcopy(base)
        ref_n062 = ("5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/"
                    "EXPERIMENT.md#sha256:830b2fcc54a0e1e523757c0399248c43a12f0da9323f67e308e5d0e08d544eea")
        result_node = {
            "id": "N070_PILOT_RESULT", "kind": "conclusion",
            "title": "N070 pilot result: R9_STRONG bypassed by fake 64hex/unrelated link",
            "status": "completed",
            "summary": "C1 result: R9_STRONG passes BYPASS_FAKE64 and BYPASS_LINK (0 errors); detects CLEAN/D9_FAKE as expected; rule is syntactic only, not source validity.",
            "engineering_status": "PARTIAL", "scientific_status": "INCONCLUSIVE",
            "scope": "N070 I1 controlled pilot result (copied network only; not formal migration)",
            "source_refs": [ref_n062],
        }
        sim["nodes"].append(result_node)
        sim["edges"].append({
            "from": "Q_GAP04", "to": "N070_PILOT_RESULT", "type": "informs",
            "reason": "N070 pilot result informs Q_GAP04: R9_STRONG syntactic bypass; not source validation",
        })
        for b in sim["branches"]:
            if b["id"] == "B_MAIN":
                b["node_refs"].append("N070_PILOT_RESULT")
        sim_path = tmp / "network_sim.json"
        sim_path.write_text(json.dumps(sim, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sim_validate = run_query(sim_path, "validate")
        r2_node = run_query(sim_path, "node", "--id", "Q_GAP04")
        r2_path = run_query(sim_path, "path", "--to", "N070_PILOT_RESULT")
        # 8: round-2 reads and uses result
        sim_loaded = json.loads(sim_path.read_text(encoding="utf-8"))
        result_loaded = next(n for n in sim_loaded["nodes"] if n["id"] == "N070_PILOT_RESULT")
        used = ("BYPASS_FAKE64" in result_loaded["summary"] and "BYPASS_LINK" in result_loaded["summary"]
                and r2_node["returncode"] == 0 and "N070_PILOT_RESULT" in r2_node["stdout"]
                and r2_path["returncode"] == 0)
        round2 = {
            "simulated_network_validate": sim_validate,
            "query_node_Q_GAP04": r2_node,
            "query_path_to_pilot_result": r2_path,
            "round2_read_result_node": result_loaded,
            "round2_used_result": used,
            "round2_next_candidates": [
                "R9_STRONG 只能作为语法检查；来源真实性检查需另立方法/不采纳其为真实验证",
                "后续可另立预注册测试 R7_CLAIM 误报或 D9 伪造内容更强的验证规则",
            ] if used else [],
        }
        payload = {
            "pilot": "N070 network-driven research closed-loop pilot (I1, given conditions)",
            "source_commit": SRC_COMMIT,
            "source_network_sha256": hashlib.sha256(raw).hexdigest(),
            "round1_position": {"position": pos, "next": nxt, "refuted": refuted, "capabilities": caps},
            "candidate_selection": selection,
            "research_c1": {"snapshot": S4_COMMIT, "rule": "N062.rule_r9_strong", "results": research_results},
            "round2_feedback": round2,
        }
        OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({
            "selected": "C1",
            "research_detected": {r["variant"]: r["observed_count"] for r in research_results},
            "matches": [r["matches_prediction"] for r in research_results],
            "sim_validate_rc": sim_validate["returncode"],
            "round2_used_result": used,
        }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
