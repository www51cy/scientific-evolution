#!/usr/bin/env python3
"""N037: simplest-consistent method selection + active question selection prototype."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

INPUTS = [(0, 0), (0, 1), (1, 0), (1, 1)]
ALL_RULES = [tuple((mask >> i) & 1 for i in range(4)) for mask in range(16)]
XOR_RULE = (0, 1, 1, 0)
XNOR_RULE = (1, 0, 0, 1)
BUDGET = 12


def rule_name(rule) -> str:
    if rule is None:
        return "None"
    if tuple(rule) == XOR_RULE:
        return "XOR"
    if tuple(rule) == XNOR_RULE:
        return "XNOR"
    return "custom:" + "".join(str(x) for x in rule)


def env_output(shifted: bool, step: int, input_index: int) -> int:
    rule = XOR_RULE if (not shifted or step <= 4) else XNOR_RULE
    return rule[input_index]


def segment_consistent(seg) -> bool:
    mapping = {}
    for inp, out in seg:
        if inp in mapping and mapping[inp] != out:
            return False
        mapping[inp] = out
    return True


def static_consistent(history) -> bool:
    return segment_consistent([(inp, out) for _, inp, out in history])


def valid_splits(history):
    pairs = [(inp, out) for _, inp, out in history]
    out = []
    for c in range(1, len(pairs) + 1):
        pre, post = pairs[: c - 1], pairs[c - 1 :]
        if segment_consistent(pre) and segment_consistent(post):
            out.append((c, pre, post))
    return out


def one_switch_consistent(history) -> bool:
    return bool(valid_splits(history))


def rules_consistent(seg):
    pairs = [(inp, out) for inp, out in seg]
    return [r for r in ALL_RULES if all(r[inp] == out for inp, out in pairs)]


def static_candidates(history):
    return rules_consistent([(inp, out) for _, inp, out in history])


def post_rule_union(history):
    found = set()
    for _, _, post in valid_splits(history):
        for r in rules_consistent(post):
            found.add(r)
    return sorted(found)


def select_input(candidates) -> int:
    n = len(candidates)
    if n == 0:
        raise ValueError("no candidates")
    best_idx = 0
    best_score = None
    for idx in range(4):
        c1 = sum(1 for r in candidates if r[idx] == 1)
        c0 = n - c1
        if c0 == 0 or c1 == 0:
            score = math.log(n)
        else:
            score = (c0 / n) * math.log(c0) + (c1 / n) * math.log(c1)
        if best_score is None or score < best_score - 1e-15:
            best_score = score
            best_idx = idx
    return best_idx


def choose_method(history) -> str:
    if static_consistent(history):
        return "static"
    if one_switch_consistent(history):
        return "one_switch"
    return "unrepresentable"


def final_model(history):
    if static_consistent(history):
        cands = static_candidates(history)
        return {
            "kind": "static",
            "pre_rule": None,
            "post_rule": None,
            "rule": rule_name(cands[0]) if len(cands) == 1 else None,
            "rule_candidates": len(cands),
            "split_c": None,
            "explained": 1.0 if cands else 0.0,
        }
    if one_switch_consistent(history):
        splits = valid_splits(history)
        # prefer a split with fewest candidate rules (parsimony/tie smallest c)
        options = []
        for c, pre, post in splits:
            pre_rules = rules_consistent(pre)
            post_rules = rules_consistent(post)
            options.append((len(pre_rules) + len(post_rules), c, pre_rules, post_rules))
        options.sort(key=lambda x: (x[0], x[1]))
        _, c, pre_rules, post_rules = options[0]
        pre_name = rule_name(pre_rules[0]) if len(pre_rules) == 1 else None
        post_name = rule_name(post_rules[0]) if len(post_rules) == 1 else None
        explained = 1.0 if pre_rules and post_rules else 0.0
        return {
            "kind": "one_switch",
            "pre_rule": pre_name,
            "post_rule": post_name,
            "rule": None,
            "rule_candidates": len(pre_rules) + len(post_rules),
            "split_c": c,
            "explained": explained,
        }
    return {"kind": "unrepresentable", "pre_rule": None, "post_rule": None,
            "rule": None, "rule_candidates": 0, "split_c": None, "explained": 0.0}


def run_full(shifted: bool, trace: list[str]) -> dict:
    history = []
    method_sequence = []
    prev = None
    changes = 0
    trace.append(f"### Full / {'变化世界' if shifted else '稳定世界'}")
    for step in range(1, BUDGET + 1):
        method = choose_method(history)
        if prev is not None and method != prev:
            changes += 1
        prev = method
        method_sequence.append(method)
        if method == "static":
            cands = static_candidates(history)
        elif method == "one_switch":
            cands = post_rule_union(history)
        else:
            break
        inp = select_input(cands)
        trace.append(f"- 第 {step} 次：方法 `{method}`，候选 {len(cands)}，问输入 {INPUTS[inp]}。")
        obs = env_output(shifted, step, inp)
        history.append((step, inp, obs))
        trace.append(f"  观察 y={obs}；历史静态一致={static_consistent(history)}，单切换一致={one_switch_consistent(history)}。")
    final = final_model(history)
    after5_method = None
    if len(history) >= 5:
        after5_method = choose_method(history[:5])
    return {
        "arm": "Full", "world": "shifted" if shifted else "stationary",
        "method_sequence": method_sequence, "method_changes": changes,
        "final_method": final["kind"], "final_model": final,
        "queries_used": len(history), "history": [[s, i, o] for s, i, o in history],
        "method_after_step5": after5_method,
    }


def run_static_only(shifted: bool, trace: list[str]) -> dict:
    history = []
    falsified = False
    trace.append(f"### Static-only / {'变化世界' if shifted else '稳定世界'}")
    for step in range(1, BUDGET + 1):
        if not static_consistent(history):
            falsified = True
            break
        cands = static_candidates(history)
        inp = select_input(cands)
        obs = env_output(shifted, step, inp)
        history.append((step, inp, obs))
        trace.append(f"- 第 {step} 次（静态）：问输入 {INPUTS[inp]} → y={obs}。")
        if not static_consistent(history):
            falsified = True
            trace.append("  静态一致性被推翻；Static-only 不改变表示，停止。")
            break
    final = final_model(history) if not falsified else {
        "kind": "static", "pre_rule": None, "post_rule": None, "rule": None,
        "rule_candidates": 0, "split_c": None, "explained": 0.0,
    }
    return {
        "arm": "Static-only", "world": "shifted" if shifted else "stationary",
        "method_sequence": ["static"] * len(history), "method_changes": 0,
        "static_falsified": falsified, "final_method": "static",
        "final_model": final, "queries_used": len(history),
        "history": [[s, i, o] for s, i, o in history],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--trace", required=True)
    args = parser.parse_args()
    trace = ["# N037 自动轨迹：方法/问题选择", "", "> 确定性程序生成，非外部科学证据。", ""]
    worlds = {}
    for shifted, name in ((False, "stationary"), (True, "shifted")):
        trace.append(f"## {name}")
        worlds[name] = {
            "Full": run_full(shifted, trace),
            "Static-only": run_static_only(shifted, trace),
        }
        trace.append("")
    fs, f0 = worlds["shifted"]["Full"], worlds["stationary"]["Full"]
    ss = worlds["shifted"]["Static-only"]
    criteria = {
        "full_shifted_starts_static": bool(fs["method_sequence"]) and fs["method_sequence"][0] == "static",
        "full_shifted_changes_once": fs["method_changes"] == 1,
        "full_shifted_final_one_switch": fs["final_method"] == "one_switch",
        "full_shifted_pre_XOR": fs["final_model"]["pre_rule"] == "XOR",
        "full_shifted_post_XNOR": fs["final_model"]["post_rule"] == "XNOR",
        "full_shifted_explained": fs["final_model"]["explained"] == 1.0,
        "full_shifted_budget": fs["queries_used"] == BUDGET,
        "full_stationary_static": f0["method_changes"] == 0 and f0["final_method"] == "static",
        "full_stationary_XOR": f0["final_model"]["rule"] == "XOR",
        "full_stationary_explained": f0["final_model"]["explained"] == 1.0,
        "static_only_falsified": ss["static_falsified"] is True,
        "static_only_no_method_change": ss["method_changes"] == 0,
        "static_only_partial_history": ss["final_model"]["explained"] < 1.0,
        "counterfactual_method_sensitive": (
            f0["method_after_step5"] == "static" and fs["method_after_step5"] == "one_switch"
        ),
    }
    if all(criteria.values()):
        verdict = "SUPPORTED"
    elif any(v is False for v in criteria.values()):
        verdict = "REFUTED"
    else:
        verdict = "INCONCLUSIVE"
    record = {
        "node": "N037", "budget": BUDGET, "worlds": worlds,
        "criteria": criteria, "verdict": verdict,
        "limits": "toy Boolean two-method environment; not real-domain science, not E6b met",
    }
    Path(args.output).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    Path(args.trace).write_text("\n".join(trace) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict, "criteria": criteria,
                      "full_shifted": {k: fs[k] for k in ("method_sequence","method_changes","final_method","final_model","queries_used","method_after_step5")},
                      "full_stationary": {k: f0[k] for k in ("method_sequence","method_changes","final_method","final_model","queries_used","method_after_step5")},
                      "static_only": ss}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
