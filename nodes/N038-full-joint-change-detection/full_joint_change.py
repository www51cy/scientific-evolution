#!/usr/bin/env python3
"""N038: full-joint model/change-point posterior and EIG query selection."""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

INPUTS = [(0, 0), (0, 1), (1, 0), (1, 1)]
RULES = [tuple((mask >> i) & 1 for i in range(4)) for mask in range(16)]
CAND_CS = [3, 4, 5, 6, 7, 8]
T = 10
N_TASKS = 24
STATIC_TASKS = 12
TASK_SEED_BASE = 38000
RANDOM_ACTION_SEED_BASE = 48000

HYPOTHESES = []
PRIORS = []
for r in range(16):
    HYPOTHESES.append(("static", None, r, None))
    PRIORS.append(0.5 / 16)
for c in CAND_CS:
    for pre in range(16):
        for post in range(16):
            HYPOTHESES.append(("switch", c, pre, post))
            PRIORS.append(0.5 / (len(CAND_CS) * 16 * 16))
H_INDEX = {h: i for i, h in enumerate(HYPOTHESES)}


def rule_name(rule) -> str:
    return "rule:" + "".join(str(x) for x in rule)


def predict(h, t: int, inp: int) -> int:
    kind, c, pre, post = h
    if kind == "static":
        return RULES[pre][inp]
    return RULES[pre if t < c else post][inp]


def entropy(weights) -> float:
    total = 0.0
    for w in weights:
        if w > 0.0:
            total -= w * math.log(w)
    return total


def update(post, t: int, inp: int, obs: int):
    new = []
    s = 0.0
    for h, w in zip(HYPOTHESES, post):
        v = w if predict(h, t, inp) == obs else 0.0
        new.append(v)
        s += v
    if s <= 0.0:
        return None
    return [v / s for v in new]


def expected_entropy(post, t: int, inp: int) -> float:
    p1 = 0.0
    for h, w in zip(HYPOTHESES, post):
        if w > 0.0 and predict(h, t, inp) == 1:
            p1 += w
    p0 = 1.0 - p1
    value = 0.0
    if p0 > 0.0:
        p0_post = update(post, t, inp, 0)
        if p0_post is not None:
            value += p0 * entropy(p0_post)
    if p1 > 0.0:
        p1_post = update(post, t, inp, 1)
        if p1_post is not None:
            value += p1 * entropy(p1_post)
    return value


def select_action(post, t: int) -> int:
    best_action = 0
    best_value = expected_entropy(post, t, 0)
    for a in range(1, 4):
        value = expected_entropy(post, t, a)
        if value < best_value - 1e-15:
            best_value = value
            best_action = a
    return best_action


def make_tasks():
    tasks = []
    for i in range(N_TASKS):
        rng = random.Random(TASK_SEED_BASE + i)
        if i < STATIC_TASKS:
            r0 = rng.randrange(16)
            tasks.append({"index": i, "kind": "static", "r0": r0, "c": None, "r1": None})
        else:
            k = i - STATIC_TASKS
            c_true = 4 + k // 3
            r0 = rng.randrange(16)
            r1 = rng.randrange(16)
            while r1 == r0:
                r1 = rng.randrange(16)
            tasks.append({"index": i, "kind": "switch", "r0": r0, "c": c_true, "r1": r1})
    return tasks


def env_output(task, t: int, inp: int) -> int:
    if task["kind"] == "static" or t < task["c"]:
        return RULES[task["r0"]][inp]
    return RULES[task["r1"]][inp]


def map_hypothesis(post):
    best_idx = 0
    best_w = post[0]
    for i in range(1, len(post)):
        if post[i] > best_w:
            best_w = post[i]
            best_idx = i
    return best_idx, HYPOTHESES[best_idx]


def final_rule_of(h):
    kind, c, pre, post = h
    return pre if kind == "static" else post


def metrics_from_post(task, post, queries_used, static_falsified=False):
    true_kind = task["kind"]
    true_final = task["r0"] if true_kind == "static" else task["r1"]
    if post is None:
        return {
            "task_index": task["index"], "true_kind": true_kind,
            "map_kind_correct": False, "map_final_rule_correct": False,
            "true_final_rule_posterior": 0.0, "true_hypothesis_posterior": 0.0,
            "map_change_point_correct": False, "queries_used": queries_used,
            "static_falsified": static_falsified,
        }
    idx, map_h = map_hypothesis(post)
    map_kind = map_h[0]
    map_final = final_rule_of(map_h)
    true_final_post = 0.0
    for h, w in zip(HYPOTHESES, post):
        if w > 0.0 and final_rule_of(h) == true_final:
            true_final_post += w
    if true_kind == "static":
        true_h = ("static", None, task["r0"], None)
        change_ok = None
    else:
        true_h = ("switch", task["c"], task["r0"], task["r1"])
        change_ok = (map_kind == "switch" and map_h[1] == task["c"])
    true_h_idx = H_INDEX[true_h]
    return {
        "task_index": task["index"], "true_kind": true_kind,
        "map_kind_correct": map_kind == true_kind,
        "map_final_rule_correct": map_final == true_final,
        "true_final_rule_posterior": round(true_final_post, 6),
        "true_hypothesis_posterior": round(post[true_h_idx], 6),
        "map_change_point_correct": change_ok,
        "queries_used": queries_used,
        "static_falsified": static_falsified,
    }


def run_full_task(task, arm: str):
    post = list(PRIORS)
    action_rng = random.Random(RANDOM_ACTION_SEED_BASE + task["index"])
    for t in range(1, T + 1):
        if arm == "RandomQuery":
            action = action_rng.randrange(4)
        else:
            action = select_action(post, t)
        obs = env_output(task, t, action)
        post = update(post, t, action, obs)
        if post is None:
            raise RuntimeError("posterior collapsed unexpectedly")
    return metrics_from_post(task, post, T)


def run_static_only_task(task):
    # static hypotheses only, uniform prior; predictions RULES[r][inp]
    weights = [1.0 / 16] * 16
    for t in range(1, T + 1):
        # EIG over static rules
        def upd(w, inp, obs):
            new = [w[r] if RULES[r][inp] == obs else 0.0 for r in range(16)]
            s = sum(new)
            return None if s <= 0 else [v / s for v in new]
        def ent(w):
            return -sum(v * math.log(v) for v in w if v > 0)
        def eent(inp):
            p1 = sum(weights[r] for r in range(16) if RULES[r][inp] == 1)
            val = 0.0
            if p1 < 1.0:
                p = upd(weights, inp, 0)
                if p is not None:
                    val += (1.0 - p1) * ent(p)
            if p1 > 0.0:
                p = upd(weights, inp, 1)
                if p is not None:
                    val += p1 * ent(p)
            return val
        best_a, best_v = 0, eent(0)
        for a in range(1, 4):
            v = eent(a)
            if v < best_v - 1e-15:
                best_a, best_v = a, v
        obs = env_output(task, t, best_a)
        weights = upd(weights, best_a, obs)
        if weights is None:
            # static falsified; report no consistent model
            return {
                "task_index": task["index"], "true_kind": task["kind"],
                "map_kind_correct": False, "map_final_rule_correct": False,
                "true_final_rule_posterior": 0.0, "true_hypothesis_posterior": 0.0,
                "map_change_point_correct": False, "queries_used": t,
                "static_falsified": True,
            }
    # static consistent: metrics using static rule posterior
    true_final = task["r0"] if task["kind"] == "static" else task["r1"]
    best_r = max(range(16), key=lambda r: weights[r])
    true_final_post = sum(weights[r] for r in range(16) if r == true_final)
    true_h_post = weights[task["r0"]] if task["kind"] == "static" else 0.0
    return {
        "task_index": task["index"], "true_kind": task["kind"],
        "map_kind_correct": task["kind"] == "static",
        "map_final_rule_correct": RULES[best_r] == RULES[true_final],
        "true_final_rule_posterior": round(true_final_post, 6),
        "true_hypothesis_posterior": round(true_h_post, 6),
        "map_change_point_correct": False if task["kind"] == "switch" else None,
        "queries_used": T, "static_falsified": False,
    }


def summarize(rows):
    n = len(rows)
    out = {"n": n}
    for key in ("map_kind_correct", "map_final_rule_correct", "true_final_rule_posterior",
                "true_hypothesis_posterior", "static_falsified"):
        vals = [1.0 if r[key] is True else (0.0 if r[key] is False or r[key] is None else float(r[key])) for r in rows]
        out[key + "_mean"] = round(sum(vals) / n, 6)
    ch = [r["map_change_point_correct"] for r in rows if r["true_kind"] == "switch"]
    out["map_change_point_correct_mean_switch"] = round(sum(1.0 if x else 0.0 for x in ch) / len(ch), 6) if ch else None
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    tasks = make_tasks()
    arms = {"Full": [], "RandomQuery": [], "StaticOnly": []}
    per_task = {"Full": [], "RandomQuery": [], "StaticOnly": []}
    for task in tasks:
        for arm in ("Full", "RandomQuery"):
            row = run_full_task(task, arm)
            arms[arm].append(row)
            per_task[arm].append(row)
        row = run_static_only_task(task)
        arms["StaticOnly"].append(row)
        per_task["StaticOnly"].append(row)
    worlds = {}
    for world in ("static", "switch"):
        worlds[world] = {}
        for arm in ("Full", "RandomQuery", "StaticOnly"):
            rows = [r for r in arms[arm] if r["true_kind"] == world]
            worlds[world][arm] = summarize(rows)
    def get(world, arm, key):
        return worlds[world][arm][key]
    criteria = {
        "full_switch_map_final_rule_ge_0.90": get("switch", "Full", "map_final_rule_correct_mean") >= 0.90,
        "full_switch_true_final_post_ge_0.60": get("switch", "Full", "true_final_rule_posterior_mean") >= 0.60,
        "full_switch_map_kind_ge_0.75": get("switch", "Full", "map_kind_correct_mean") >= 0.75,
        "full_static_map_final_rule_ge_0.90": get("static", "Full", "map_final_rule_correct_mean") >= 0.90,
        "full_static_true_final_post_ge_0.80": get("static", "Full", "true_final_rule_posterior_mean") >= 0.80,
        "full_static_map_kind_ge_0.75": get("static", "Full", "map_kind_correct_mean") >= 0.75,
        "full_beats_random_switch_final_rule_by_0.10": (
            get("switch", "Full", "map_final_rule_correct_mean") - get("switch", "RandomQuery", "map_final_rule_correct_mean") >= 0.10
        ),
        "full_beats_random_switch_true_post_by_0.10": (
            get("switch", "Full", "true_final_rule_posterior_mean") - get("switch", "RandomQuery", "true_final_rule_posterior_mean") >= 0.10
        ),
        "static_only_switch_final_rule_lt_0.50": get("switch", "StaticOnly", "map_final_rule_correct_mean") < 0.50,
    }
    if all(criteria.values()):
        verdict = "SUPPORTED"
    elif any(v is False for v in criteria.values()):
        verdict = "REFUTED"
    else:
        verdict = "INCONCLUSIVE"
    record = {
        "node": "N038", "parameters": {"T": T, "tasks": N_TASKS, "cand_cs": CAND_CS,
                                       "task_seed_base": TASK_SEED_BASE, "random_action_seed_base": RANDOM_ACTION_SEED_BASE},
        "tasks": tasks, "worlds": worlds, "criteria": criteria, "verdict": verdict,
        "per_task": per_task,
        "limits": "controlled synthetic two-input Boolean tasks; not real-domain science or E6b met",
    }
    Path(args.output).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict, "worlds": worlds, "criteria": criteria}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
