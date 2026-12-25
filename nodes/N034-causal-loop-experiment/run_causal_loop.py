#!/usr/bin/env python3
"""N034 controlled causal closed-loop mechanism experiment (stdlib only)."""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

HYPOTHESES = ("H0", "H1", "H2", "H3")
# probabilities[hypothesis][action] for outcome=1
PROBS = {
    "H0": [0.5] * 8,
    "H1": [0.5, 0.7, 0.3, 0.5, 0.5, 0.5, 0.5, 0.5],
    "H2": [0.5, 0.3, 0.7, 0.5, 0.5, 0.5, 0.5, 0.5],
    "H3": [0.5, 0.5, 0.5, 0.7, 0.5, 0.5, 0.5, 0.5],
}
BUDGET = 20
N_TASKS = 80
SEED_START = 1000
ENV_SEED_BASE = 1_000_000
ACTION_SEED_BASE = 2_000_000


def entropy(post: list[float]) -> float:
    total = 0.0
    for p in post:
        if p > 0.0:
            total -= p * math.log(p)
    return total


def update(post: list[float], action: int, outcome: int) -> list[float]:
    unnorm = []
    for i, h in enumerate(HYPOTHESES):
        p1 = PROBS[h][action]
        lik = p1 if outcome == 1 else (1.0 - p1)
        unnorm.append(post[i] * lik)
    s = sum(unnorm)
    if s <= 0.0:
        raise ValueError("zero likelihood")
    return [x / s for x in unnorm]


def expected_entropy_after(post: list[float], action: int) -> float:
    expected = 0.0
    for outcome in (0, 1):
        p_out = 0.0
        for i, h in enumerate(HYPOTHESES):
            p1 = PROBS[h][action]
            p_out += post[i] * (p1 if outcome == 1 else 1.0 - p1)
        if p_out > 0.0:
            expected += p_out * entropy(update(post, action, outcome))
    return expected


def select_eig_action(post: list[float]) -> int:
    best_action = 0
    best_value = expected_entropy_after(post, 0)
    for action in range(1, 8):
        value = expected_entropy_after(post, action)
        if value < best_value - 1e-15:
            best_value = value
            best_action = action
    return best_action


def run_task(arm: str, task_seed: int, collect_sensitivity: bool = False) -> dict:
    task_index = task_seed - SEED_START
    true_idx = task_index % len(HYPOTHESES)
    true_h = HYPOTHESES[true_idx]
    env = random.Random(ENV_SEED_BASE + task_seed)
    action_rng = random.Random(ACTION_SEED_BASE + task_seed)
    post = [1.0 / len(HYPOTHESES)] * len(HYPOTHESES)
    steps_to_09 = BUDGET + 1
    sens_changed = 0
    sens_total = 0
    l1_diffs = []
    for t in range(BUDGET):
        if arm in ("A", "D"):
            action = select_eig_action(post)
        elif arm == "B":
            action = action_rng.randrange(8)
        elif arm == "C":
            action = t % 8
        else:
            raise ValueError(f"unknown arm {arm}")
        if collect_sensitivity and arm == "A":
            next_if_0 = select_eig_action(update(post, action, 0))
            next_if_1 = select_eig_action(update(post, action, 1))
            sens_total += 1
            if next_if_0 != next_if_1:
                sens_changed += 1
            l1_diffs.append(abs(update(post, action, 0)[true_idx] - update(post, action, 1)[true_idx]))
        outcome = 1 if env.random() < PROBS[true_h][action] else 0
        post = update(post, action, outcome)
        if steps_to_09 == BUDGET + 1 and post[true_idx] >= 0.9:
            steps_to_09 = t + 1
    map_correct = int(max(range(len(post)), key=lambda i: post[i]) == true_idx)
    result = {
        "task_seed": task_seed,
        "true_hypothesis": true_h,
        "final_entropy": entropy(post),
        "true_post": post[true_idx],
        "map_correct": map_correct,
        "steps_to_0.9": steps_to_09,
    }
    if collect_sensitivity and arm == "A":
        result["sensitivity_changed"] = sens_changed
        result["sensitivity_total"] = sens_total
        result["sensitivity_l1_mean"] = sum(l1_diffs) / len(l1_diffs) if l1_diffs else 0.0
    return result


def summarize(rows: list[dict]) -> dict:
    n = len(rows)
    out = {
        "n_tasks": n,
        "mean_final_entropy": round(sum(r["final_entropy"] for r in rows) / n, 6),
        "mean_true_post": round(sum(r["true_post"] for r in rows) / n, 6),
        "map_accuracy": round(sum(r["map_correct"] for r in rows) / n, 6),
        "mean_steps_to_0.9": round(sum(r["steps_to_0.9"] for r in rows) / n, 6),
    }
    by_h = {}
    for h in HYPOTHESES:
        sub = [r for r in rows if r["true_hypothesis"] == h]
        if sub:
            by_h[h] = {
                "n": len(sub),
                "mean_final_entropy": round(sum(r["final_entropy"] for r in sub) / len(sub), 6),
                "mean_true_post": round(sum(r["true_post"] for r in sub) / len(sub), 6),
                "map_accuracy": round(sum(r["map_correct"] for r in sub) / len(sub), 6),
                "mean_steps_to_0.9": round(sum(r["steps_to_0.9"] for r in sub) / len(sub), 6),
            }
    out["by_hypothesis"] = by_h
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    task_seeds = [SEED_START + i for i in range(N_TASKS)]

    rows_a = [run_task("A", s, collect_sensitivity=True) for s in task_seeds]
    rows_b = [run_task("B", s) for s in task_seeds]
    rows_c = [run_task("C", s) for s in task_seeds]
    sum_a, sum_b, sum_c = summarize(rows_a), summarize(rows_b), summarize(rows_c)

    sens_changed = sum(r["sensitivity_changed"] for r in rows_a)
    sens_total = sum(r["sensitivity_total"] for r in rows_a)
    policy_sensitivity = sens_changed / sens_total if sens_total else 0.0
    l1_mean = sum(r["sensitivity_l1_mean"] for r in rows_a) / len(rows_a)

    criteria = {
        "A_entropy_lower_than_B_by_0.10": sum_a["mean_final_entropy"] < sum_b["mean_final_entropy"] - 0.10,
        "A_entropy_lower_than_C_by_0.10": sum_a["mean_final_entropy"] < sum_c["mean_final_entropy"] - 0.10,
        "A_map_higher_than_B_by_0.05": sum_a["map_accuracy"] > sum_b["map_accuracy"] + 0.05,
        "A_map_higher_than_C_by_0.05": sum_a["map_accuracy"] > sum_c["map_accuracy"] + 0.05,
        "policy_sensitivity_at_least_0.05": policy_sensitivity >= 0.05,
    }
    if all(criteria.values()):
        verdict = "SUPPORTED"
    elif any(v is False for v in criteria.values()):
        verdict = "REFUTED"
    else:
        verdict = "INCONCLUSIVE"

    record = {
        "node": "N034",
        "parameters": {
            "budget": BUDGET,
            "n_tasks": N_TASKS,
            "seed_start": SEED_START,
            "env_seed_base": ENV_SEED_BASE,
            "action_seed_base": ACTION_SEED_BASE,
            "actions": 8,
            "hypotheses": list(HYPOTHESES),
            "probs": PROBS,
        },
        "arms": {"A": sum_a, "B": sum_b, "C": sum_c},
        "counterfactual_policy_sensitivity": {
            "changed_decisions": sens_changed,
            "total_decisions": sens_total,
            "policy_sensitivity": round(policy_sensitivity, 6),
            "mean_true_post_l1_diff_under_outcome_flip": round(l1_mean, 6),
        },
        "criteria": criteria,
        "verdict": verdict,
        "limits": "controlled synthetic hypothesis-selection test; not real-domain science, not E6b met",
    }
    Path(args.output).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict, "A": sum_a, "B": sum_b, "C": sum_c,
                      "policy_sensitivity": round(policy_sensitivity, 6), "criteria": criteria},
                     indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
