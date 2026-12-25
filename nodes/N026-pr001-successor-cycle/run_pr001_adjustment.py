#!/usr/bin/env python3
"""N026: PR001 successor empirical cycle (C-adjusted observational association).

Reads only fixed PR001 evidence under scientific_evolution_pilot and writes a
deterministic JSON result. Does not use result.json ground_truth fields.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PILOT = ROOT / "scientific_evolution_pilot"
OBS = PILOT / "evidence" / "PR001" / "observational.csv"
RAND = PILOT / "evidence" / "PR001" / "randomized.csv"
RESULT = PILOT / "evidence" / "PR001" / "result.json"

EXPECTED = {
    "observational.csv": "77910e24d858e96f987ec379951f50738ff895bfc94baf3a40dbfe09964c041f",
    "randomized.csv": "030488ae2f9dede1a4799313395f4ada4746c306dbbfcc3fc637ca80ffd6177e",
    "result.json": "5e7d49fc84dd274c4fd25f98c809fbe78229e00adcda20374e775f1025be2d34",
}
SHRINK_THRESHOLD = 0.510904
EFFECT_THRESHOLD = 0.5
Z = 1.96


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path: Path) -> list[tuple[int, int, float]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["confounder", "treatment", "outcome"]:
            raise ValueError(f"unexpected columns in {path}: {reader.fieldnames}")
        rows: list[tuple[int, int, float]] = []
        for record in reader:
            c = int(record["confounder"])
            x = int(record["treatment"])
            y = float(record["outcome"])
            if c not in (0, 1) or x not in (0, 1) or not math.isfinite(y):
                raise ValueError(f"invalid row in {path}: {record}")
            rows.append((c, x, y))
    return rows


def mean_diff(rows: list[tuple[int, int, float]]) -> float:
    treated = [y for _, x, y in rows if x == 1]
    control = [y for _, x, y in rows if x == 0]
    if not treated or not control:
        raise ValueError("both treatment arms required")
    return sum(treated) / len(treated) - sum(control) / len(control)


def invert3(m: list[list[float]]) -> list[list[float]]:
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if abs(det) < 1e-12:
        raise ValueError("design matrix singular")
    adj = [
        [e * i - f * h, -(b * i - c * h), b * f - c * e],
        [-(d * i - f * g), a * i - c * g, -(a * f - c * d)],
        [d * h - e * g, -(a * h - b * g), a * e - b * d],
    ]
    return [[v / det for v in row] for row in adj]


def ols_adjust(rows: list[tuple[int, int, float]]) -> dict[str, float]:
    n = len(rows)
    if n <= 3:
        raise ValueError("need n > 3 for OLS residual df")
    # columns: intercept, C, X
    xtx = [[0.0] * 3 for _ in range(3)]
    xty = [0.0] * 3
    for c, x, y in rows:
        row = [1.0, float(c), float(x)]
        for i in range(3):
            xty[i] += row[i] * y
            for j in range(3):
                xtx[i][j] += row[i] * row[j]
    inv = invert3(xtx)
    beta = [sum(inv[i][j] * xty[j] for j in range(3)) for i in range(3)]
    rss = 0.0
    for c, x, y in rows:
        pred = beta[0] + beta[1] * c + beta[2] * x
        rss += (y - pred) ** 2
    sigma2 = rss / (n - 3)
    se_b = math.sqrt(sigma2 * inv[2][2])
    b = beta[2]
    return {
        "n": n,
        "intercept": beta[0],
        "coef_c": beta[1],
        "coef_x_adjusted": b,
        "se_x": se_b,
        "ci_low": b - Z * se_b,
        "ci_high": b + Z * se_b,
        "rss": rss,
        "sigma2": sigma2,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    out_path = Path(args.output)

    paths = {"observational.csv": OBS, "randomized.csv": RAND, "result.json": RESULT}
    actual = {name: sha256(p) for name, p in paths.items()}
    integrity = {name: actual[name] == EXPECTED[name] for name in paths}

    record: dict[str, object] = {
        "node": "N026",
        "inputs": {
            name: {"path": str(paths[name].relative_to(ROOT)), "sha256": actual[name], "matches_expected": integrity[name]}
            for name in paths
        },
        "thresholds": {"effect_threshold": EFFECT_THRESHOLD, "shrink_threshold": SHRINK_THRESHOLD, "z": Z},
        "notes": "ground_truth field in result.json is not read or used for adjudication",
    }

    if not all(integrity.values()):
        record["verdict"] = "INCONCLUSIVE"
        record["reason"] = "input hash mismatch"
        out_path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 0

    try:
        obs_rows = read_rows(OBS)
        rand_rows = read_rows(RAND)
        result = json.loads(RESULT.read_text(encoding="utf-8"))
        if len(obs_rows) != 200 or len(rand_rows) != 400:
            raise ValueError(f"unexpected sizes obs={len(obs_rows)} rand={len(rand_rows)}")
        crude_obs = mean_diff(obs_rows)
        crude_rand = mean_diff(rand_rows)
        json_obs = float(result["observational"]["difference"])
        json_rand = float(result["randomized"]["difference"])
        if round(crude_obs, 6) != round(json_obs, 6) or round(crude_rand, 6) != round(json_rand, 6):
            raise ValueError("recomputed crude differences disagree with fixed result.json")
        adj = ols_adjust(obs_rows)
        d_rand = json_rand
        abs_diff = abs(adj["coef_x_adjusted"] - d_rand)
        cond_ci = adj["ci_high"] < EFFECT_THRESHOLD
        cond_shrink = abs_diff <= SHRINK_THRESHOLD
        verdict = "SUPPORTED" if (cond_ci and cond_shrink) else "REFUTED"
        record.update(
            {
                "observational_n": len(obs_rows),
                "randomized_n": len(rand_rows),
                "crude_obs_diff_recomputed": round(crude_obs, 6),
                "crude_obs_diff_fixed_json": json_obs,
                "randomized_diff_recomputed": round(crude_rand, 6),
                "randomized_diff_fixed_json": json_rand,
                "adjusted": {k: round(v, 6) for k, v in adj.items()},
                "abs_diff_to_randomized": round(abs_diff, 6),
                "conditions": {"ci_high_below_0_5": cond_ci, "shrink_within_threshold": cond_shrink},
                "verdict": verdict,
                "reason": "pre-registered N026 rule applied",
            }
        )
    except Exception as exc:  # preserve failure evidence
        record["verdict"] = "INCONCLUSIVE"
        record["reason"] = f"{type(exc).__name__}: {exc}"

    out_path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": record["verdict"], "adjusted": record.get("adjusted"), "conditions": record.get("conditions")}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
