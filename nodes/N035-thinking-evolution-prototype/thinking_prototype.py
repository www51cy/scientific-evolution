#!/usr/bin/env python3
"""N035: minimal scientific thinking / self-revision prototype (stdlib only)."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path

INPUTS = [(0, 0), (0, 1), (1, 0), (1, 1)]
# all Boolean truth tables over four inputs, generated from blank hypothesis space
ALL_RULES = [tuple((mask >> i) & 1 for i in range(4)) for mask in range(16)]
XOR_RULE = (0, 1, 1, 0)
XNOR_RULE = (1, 0, 0, 1)
SWITCH_AFTER = 4  # first 4 queries use phase 0; query 5+ phase 1 in shifted world
MAX_QUERIES = 12
LEDGER_QUERIES = 9


def rule_name(rule) -> str:
    if rule is None:
        return "None"
    if tuple(rule) == XOR_RULE:
        return "XOR"
    if tuple(rule) == XNOR_RULE:
        return "XNOR"
    return "custom:" + "".join(str(x) for x in rule)


def env_output(shifted: bool, step: int, input_index: int) -> int:
    """step is 1-indexed query number."""
    rule = XOR_RULE if (not shifted or step <= SWITCH_AFTER) else XNOR_RULE
    return rule[input_index]


def select_input(candidates) -> int:
    """Minimize expected posterior entropy (uniform candidates); tie -> smallest input index."""
    n = len(candidates)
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


def explain_history(history, model) -> float:
    if not history:
        return 1.0
    correct = 0
    kind = model["kind"]
    for step, inp, obs in history:
        if kind == "static":
            pred = model["rule"][inp]
        else:
            rule = model["pre_rule"] if step < model["change_step"] else model["post_rule"]
            pred = rule[inp]
        if pred == obs:
            correct += 1
    return correct / len(history)


def run_full(shifted: bool, trace: list[str]) -> dict:
    history = []
    candidates = list(ALL_RULES)
    method = "static_truth_table"
    revisions = 0
    anomaly_detected = False
    step = 0
    trace.append(f"### Full / {'变化世界' if shifted else '稳定世界'}")
    trace.append(f"- 初始状态：方法 `{method}`，候选 {len(candidates)} 个静态真值表，历史为空。")
    while len(candidates) > 1:
        inp = select_input(candidates)
        c1 = sum(1 for r in candidates if r[inp] == 1)
        step += 1
        pred_desc = f"候选中有 {c1} 个预测 1、{len(candidates)-c1} 个预测 0"
        trace.append(f"- 问（第 {step} 次）：输入 {INPUTS[inp]} 能否区分候选？{pred_desc}。")
        obs = env_output(shifted, step, inp)
        history.append((step, inp, obs))
        candidates = [r for r in candidates if r[inp] == obs]
        trace.append(f"  观察：y={obs}；剩余候选 {len(candidates)} 个。")
        if step > MAX_QUERIES:
            raise RuntimeError("query budget exceeded")
    static_rule = candidates[0]
    trace.append(f"- 认识：静态候选唯一，当前规则 {rule_name(static_rule)}（真值表 {list(static_rule)}）。")
    # confirmation / falsification test
    inp = select_input(candidates)
    pred = static_rule[inp]
    step += 1
    trace.append(f"- 问（第 {step} 次确认）：若规则是 {rule_name(static_rule)}，输入 {INPUTS[inp]} 应预测 y={pred}，是否成立？")
    obs = env_output(shifted, step, inp)
    history.append((step, inp, obs))
    trace.append(f"  观察：y={obs}。")
    if obs == pred:
        trace.append("- 反思：确认通过，没有反例；不修改规则或方法。")
        model = {"kind": "static", "rule": static_rule}
        return {
            "arm": "Full", "world": "shifted" if shifted else "stationary",
            "queries_used": step, "anomaly_detected": False,
            "method_version": method, "method_revision_count": revisions,
            "pre_rule": None, "post_rule": None,
            "current_rule": rule_name(static_rule), "current_rule_table": list(static_rule),
            "pre_shift_rule_recovered": False,
            "history_explained_fraction": round(explain_history(history, model), 6),
        }
    # anomaly and self-revision
    anomaly_detected = True
    anomaly_step = step
    trace.append(f"- 反例：预测 {pred}，实际 {obs}。静态规则 {rule_name(static_rule)} 与观察冲突。")
    trace.append("- 反思：单一规则无法解释变化；提出新问题：规则是否在时间上改变了？")
    method = "piecewise_two_phase"
    revisions += 1
    trace.append(f"- 方法自我修订：`static_truth_table` → `{method}`（保留变化前规则、变化点与变化后候选）。")
    pre_rule = static_rule
    post_candidates = [r for r in ALL_RULES if r[inp] == obs]
    while len(post_candidates) > 1:
        inp2 = select_input(post_candidates)
        c1 = sum(1 for r in post_candidates if r[inp2] == 1)
        step += 1
        trace.append(f"- 问（第 {step} 次）：变化后规则下输入 {INPUTS[inp2]} 的预测？候选 {c1}/{len(post_candidates)} 预测 1。")
        obs2 = env_output(shifted, step, inp2)
        history.append((step, inp2, obs2))
        post_candidates = [r for r in post_candidates if r[inp2] == obs2]
        trace.append(f"  观察：y={obs2}；变化后候选 {len(post_candidates)} 个。")
        if step > MAX_QUERIES:
            raise RuntimeError("query budget exceeded")
    post_rule = post_candidates[0]
    # confirm post rule
    inp_c = select_input(post_candidates)
    pred_c = post_rule[inp_c]
    step += 1
    obs_c = env_output(shifted, step, inp_c)
    history.append((step, inp_c, obs_c))
    trace.append(f"- 验证（第 {step} 次）：变化后规则 {rule_name(post_rule)} 预测输入 {INPUTS[inp_c]} 为 {pred_c}；观察 {obs_c}。")
    model = {"kind": "piecewise", "pre_rule": pre_rule, "change_step": anomaly_step, "post_rule": post_rule}
    explained = explain_history(history, model)
    trace.append(f"- 认识：形成两阶段规则 {rule_name(pre_rule)}（第 <{anomaly_step} 次）→ {rule_name(post_rule)}（第 ≥{anomaly_step} 次）；历史解释率 {explained:.3f}。")
    return {
        "arm": "Full", "world": "shifted" if shifted else "stationary",
        "queries_used": step, "anomaly_detected": anomaly_detected,
        "method_version": method, "method_revision_count": revisions,
        "pre_rule": rule_name(pre_rule), "post_rule": rule_name(post_rule),
        "current_rule": rule_name(post_rule), "current_rule_table": list(post_rule),
        "pre_shift_rule_recovered": rule_name(pre_rule) == "XOR",
        "history_explained_fraction": round(explained, 6),
    }


def run_static(shifted: bool, trace: list[str]) -> dict:
    history = []
    candidates = list(ALL_RULES)
    step = 0
    trace.append(f"### Static / {'变化世界' if shifted else '稳定世界'}")
    trace.append("- 初始状态：静态真值表方法，候选 16 个；不包含时间/两阶段表示。")
    while len(candidates) > 1:
        inp = select_input(candidates)
        step += 1
        obs = env_output(shifted, step, inp)
        history.append((step, inp, obs))
        candidates = [r for r in candidates if r[inp] == obs]
        trace.append(f"- 第 {step} 次查询输入 {INPUTS[inp]} → y={obs}；剩余 {len(candidates)} 个静态候选。")
        if step > MAX_QUERIES:
            raise RuntimeError("query budget exceeded")
    static_rule = candidates[0]
    inp = select_input(candidates)
    pred = static_rule[inp]
    step += 1
    obs = env_output(shifted, step, inp)
    history.append((step, inp, obs))
    trace.append(f"- 第 {step} 次确认：预测 {pred}，观察 {obs}。")
    if obs == pred:
        model = {"kind": "static", "rule": static_rule}
        trace.append("- 无异常，保持静态规则。")
        return {
            "arm": "Static", "world": "shifted" if shifted else "stationary",
            "queries_used": step, "anomaly_detected": False,
            "method_version": "static_truth_table", "method_revision_count": 0,
            "pre_rule": None, "post_rule": None,
            "current_rule": rule_name(static_rule), "current_rule_table": list(static_rule),
            "pre_shift_rule_recovered": False,
            "history_explained_fraction": round(explain_history(history, model), 6),
        }
    trace.append(f"- 反例：预测 {pred} 实际 {obs}；Static 对照不改变表示，仅丢弃旧历史、用反例后数据重新拟合静态规则。")
    post_candidates = [r for r in ALL_RULES if r[inp] == obs]
    while len(post_candidates) > 1:
        inp2 = select_input(post_candidates)
        step += 1
        obs2 = env_output(shifted, step, inp2)
        history.append((step, inp2, obs2))
        post_candidates = [r for r in post_candidates if r[inp2] == obs2]
        trace.append(f"- 第 {step} 次查询输入 {INPUTS[inp2]} → y={obs2}；反例后静态候选 {len(post_candidates)} 个。")
        if step > MAX_QUERIES:
            raise RuntimeError("query budget exceeded")
    post_rule = post_candidates[0]
    inp_c = select_input(post_candidates)
    pred_c = post_rule[inp_c]
    step += 1
    obs_c = env_output(shifted, step, inp_c)
    history.append((step, inp_c, obs_c))
    trace.append(f"- 第 {step} 次验证：静态规则 {rule_name(post_rule)} 预测 {pred_c}，观察 {obs_c}。")
    model = {"kind": "static", "rule": post_rule}
    explained = explain_history(history, model)
    trace.append(f"- 结果：静态规则 {rule_name(post_rule)}，无法解释反例前历史；历史解释率 {explained:.3f}。")
    return {
        "arm": "Static", "world": "shifted" if shifted else "stationary",
        "queries_used": step, "anomaly_detected": True,
        "method_version": "static_truth_table", "method_revision_count": 0,
        "pre_rule": None, "post_rule": rule_name(post_rule),
        "current_rule": rule_name(post_rule), "current_rule_table": list(post_rule),
        "pre_shift_rule_recovered": False,
        "history_explained_fraction": round(explained, 6),
    }


def run_ledger(shifted: bool, trace: list[str]) -> dict:
    history = []
    for step in range(1, LEDGER_QUERIES + 1):
        inp = (step - 1) % 4
        obs = env_output(shifted, step, inp)
        history.append((step, inp, obs))
    trace.append(f"### Ledger-only / {'变化世界' if shifted else '稳定世界'}")
    trace.append(f"- 仅按固定输入序列记录 {len(history)} 条观察，不生成规则、不预测、不反思、不修订。")
    return {
        "arm": "Ledger-only", "world": "shifted" if shifted else "stationary",
        "queries_used": len(history), "anomaly_detected": False,
        "method_version": "ledger_only", "method_revision_count": 0,
        "pre_rule": None, "post_rule": None, "current_rule": None,
        "current_rule_table": None, "pre_shift_rule_recovered": False,
        "history_explained_fraction": None,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--trace", required=True)
    args = parser.parse_args()
    trace: list[str] = ["# N035 自动思维轨迹", "", "> 本轨迹由确定性程序生成；不是外部科学证据。", ""]
    worlds = {"stationary": {}, "shifted": {}}
    for shifted, name in ((False, "stationary"), (True, "shifted")):
        trace.append(f"## {name}")
        worlds[name]["Full"] = run_full(shifted, trace)
        worlds[name]["Static"] = run_static(shifted, trace)
        worlds[name]["Ledger-only"] = run_ledger(shifted, trace)
        trace.append("")

    fs = worlds["shifted"]["Full"]
    f0 = worlds["stationary"]["Full"]
    ss = worlds["shifted"]["Static"]
    ls = worlds["shifted"]["Ledger-only"]
    criteria = {
        "full_shifted_anomaly": fs["anomaly_detected"] is True,
        "full_shifted_one_revision": fs["method_revision_count"] == 1,
        "full_shifted_pre_XOR": fs["pre_rule"] == "XOR",
        "full_shifted_post_XNOR": fs["post_rule"] == "XNOR",
        "full_shifted_history_explained": fs["history_explained_fraction"] == 1.0,
        "full_stationary_no_anomaly": f0["anomaly_detected"] is False,
        "full_stationary_no_revision": f0["method_revision_count"] == 0,
        "full_stationary_XOR": f0["current_rule"] == "XOR",
        "full_stationary_history_explained": f0["history_explained_fraction"] == 1.0,
        "static_shifted_no_revision": ss["method_revision_count"] == 0,
        "static_shifted_partial_history": ss["history_explained_fraction"] < 1.0,
        "static_shifted_no_pre_rule": ss["pre_shift_rule_recovered"] is False,
        "ledger_no_revision": ls["method_revision_count"] == 0,
        "ledger_no_model": ls["current_rule"] is None,
    }
    if all(criteria.values()):
        verdict = "SUPPORTED"
    elif any(v is False for v in criteria.values()):
        verdict = "REFUTED"
    else:
        verdict = "INCONCLUSIVE"

    record = {
        "node": "N035",
        "worlds": worlds,
        "criteria": criteria,
        "verdict": verdict,
        "limits": "toy Boolean rule environment; thinking prototype only; not real-domain science, not E6b met",
    }
    Path(args.output).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    Path(args.trace).write_text("\n".join(trace) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict, "criteria": criteria,
                      "full_shifted": fs, "full_stationary": f0, "static_shifted": ss},
                     indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
