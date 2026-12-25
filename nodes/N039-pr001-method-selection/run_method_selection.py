#!/usr/bin/env python3
"""N039: PR001 fixed-data observational-CV method selection with randomized holdout."""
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
METHODS = ["crude", "ols_add", "ols_interact", "stratified"]
EXPECTED = {
    "observational.csv": "77910e24d858e96f987ec379951f50738ff895bfc94baf3a40dbfe09964c041f",
    "randomized.csv": "030488ae2f9dede1a4799313395f4ada4746c306dbbfcc3fc637ca80ffd6177e",
    "result.json": "5e7d49fc84dd274c4fd25f98c809fbe78229e00adcda20374e775f1025be2d34",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path: Path):
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != ["confounder", "treatment", "outcome"]:
            raise ValueError(f"bad columns {reader.fieldnames}")
        rows = []
        for r in reader:
            c, x, y = int(r["confounder"]), int(r["treatment"]), float(r["outcome"])
            if c not in (0, 1) or x not in (0, 1) or not math.isfinite(y):
                raise ValueError("bad row")
            rows.append((c, x, y))
    return rows


def solve_linear(a, b):
    n = len(b)
    m = [list(map(float, a[i])) + [float(b[i])] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ValueError("singular")
        m[col], m[pivot] = m[pivot], m[col]
        p = m[col][col]
        for j in range(col, n + 1):
            m[col][j] /= p
        for r in range(n):
            if r != col:
                fac = m[r][col]
                for j in range(col, n + 1):
                    m[r][j] -= fac * m[col][j]
    return [m[i][n] for i in range(n)]


def ols_fit(rows, features):
    # features list of functions (c,x)->value including intercept 1
    k = len(features)
    xtx = [[0.0] * k for _ in range(k)]
    xty = [0.0] * k
    for c, x, y in rows:
        v = [f(c, x) for f in features]
        for i in range(k):
            xty[i] += v[i] * y
            for j in range(k):
                xtx[i][j] += v[i] * v[j]
    return solve_linear(xtx, xty)


def fit_predict(method: str, train, test):
    """Return (predictions on test, ate estimate)."""
    if method == "crude":
        means = {}
        for c, x, y in train:
            means.setdefault(x, []).append(y)
        g = sum(y for _, _, y in train) / len(train)
        mx = {x: (sum(v) / len(v) if v else g) for x, v in means.items()}
        pred = [mx.get(x, g) for c, x, y in test]
        # ATE from train
        if 1 not in mx or 0 not in mx:
            raise ValueError("crude missing arm")
        return pred, mx[1] - mx[0]
    if method == "ols_add":
        beta = ols_fit(train, [lambda c, x: 1.0, lambda c, x: float(c), lambda c, x: float(x)])
        pred = [beta[0] + beta[1] * c + beta[2] * x for c, x, y in test]
        return pred, beta[2]
    if method == "ols_interact":
        beta = ols_fit(train, [lambda c, x: 1.0, lambda c, x: float(c), lambda c, x: float(x),
                               lambda c, x: float(c * x)])
        pred = [beta[0] + beta[1] * c + beta[2] * x + beta[3] * c * x for c, x, y in test]
        mc = sum(c for c, _, _ in train) / len(train)
        return pred, beta[2] + beta[3] * mc
    if method == "stratified":
        cells = {}
        x_means = {}
        for c, x, y in train:
            cells.setdefault((c, x), []).append(y)
            x_means.setdefault(x, []).append(y)
        g = sum(y for _, _, y in train) / len(train)
        cell_mean = {k: sum(v) / len(v) for k, v in cells.items()}
        x_mean = {k: sum(v) / len(v) for k, v in x_means.items()}

        def pred_one(c, x):
            if (c, x) in cell_mean:
                return cell_mean[(c, x)]
            if x in x_mean:
                return x_mean[x]
            return g

        pred = [pred_one(c, x) for c, x, y in test]
        pc = sum(c for c, _, _ in train) / len(train)
        ate = 0.0
        for c_val, weight in ((0, 1.0 - pc), (1, pc)):
            ate += weight * (pred_one(c_val, 1) - pred_one(c_val, 0))
        return pred, ate
    raise ValueError(method)


def fit_full_ate(method: str, rows) -> float:
    # fit_predict on same rows returns ATE; ignore predictions
    _, ate = fit_predict(method, rows, rows)
    return ate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    paths = {"observational.csv": OBS, "randomized.csv": RAND, "result.json": RESULT}
    actual = {name: sha256(p) for name, p in paths.items()}
    integrity = {name: actual[name] == EXPECTED[name] for name in paths}
    if not all(integrity.values()):
        raise SystemExit("input hash mismatch")
    obs = read_rows(OBS)
    rand = read_rows(RAND)
    fixed_result = json.loads(RESULT.read_text(encoding="utf-8"))
    rand_diff = (sum(y for _, x, y in rand if x == 1) / sum(1 for _, x, _ in rand if x == 1)
                 - sum(y for _, x, y in rand if x == 0) / sum(1 for _, x, _ in rand if x == 0))
    if round(rand_diff, 6) != round(float(fixed_result["randomized"]["difference"]), 6):
        raise SystemExit("randomized difference mismatch")

    cv = {}
    full_ate = {}
    for m in METHODS:
        sq = 0.0
        for fold in range(5):
            train = [row for i, row in enumerate(obs) if i % 5 != fold]
            test = [row for i, row in enumerate(obs) if i % 5 == fold]
            preds, _ = fit_predict(m, train, test)
            sq += sum((p - y) ** 2 for p, (_, _, y) in zip(preds, test))
        cv[m] = sq / len(obs)
        full_ate[m] = fit_full_ate(m, obs)

    selected = min(METHODS, key=lambda m: (cv[m], METHODS.index(m)))
    d_rand = rand_diff
    abs_err = {m: abs(full_ate[m] - d_rand) for m in METHODS}
    criteria = {
        "selected_not_crude": selected != "crude",
        "selected_cv_mse_lt_crude": cv[selected] < cv["crude"],
        "selected_abs_err_lt_crude": abs_err[selected] < abs_err["crude"],
    }
    if all(criteria.values()):
        verdict = "SUPPORTED"
    elif any(v is False for v in criteria.values()):
        verdict = "REFUTED"
    else:
        verdict = "INCONCLUSIVE"
    record = {
        "node": "N039",
        "inputs": {name: {"path": str(paths[name].relative_to(ROOT)), "sha256": actual[name],
                          "matches_expected": integrity[name]} for name in paths},
        "randomized_holdout_difference": round(d_rand, 6),
        "methods": {
            m: {"cv_mse": round(cv[m], 6), "full_obs_ate": round(full_ate[m], 6),
                "abs_err_vs_randomized": round(abs_err[m], 6)}
            for m in METHODS
        },
        "selected": selected,
        "criteria": criteria,
        "verdict": verdict,
        "notes": "method selection uses observational 5-fold CV only; randomized arm only evaluated; ground_truth not used",
    }
    Path(args.output).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
