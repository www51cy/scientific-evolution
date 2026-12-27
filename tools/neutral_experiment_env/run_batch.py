#!/usr/bin/env python3
"""Run a position-balanced, randomized batch of neutral isolated sessions (v2).

Design JSON schema (paths relative to the design file unless absolute):

{
  "model": "deepseek-v4.1-flash",
  "allowed_models": ["deepseek-v4.1-flash"],
  "allowed_providers": ["customEndpoint"],
  "prompt_template_file": "prompt_template.txt",
  "system_prompt_file": "system_prompt.txt",   # optional
  "repeats": 4,                                # must be a multiple of arm count
  "seed": "optional-recorded-seed",            # optional
  "timeout_s": 600,                            # optional
  "forbidden_tokens": ["optional-leak-token"],
  "allowed_input_tokens": ["optional-semantic-content-token"],
  "arms": [
    {"label": "treatment", "input": "inputs/sample-a.dat"},
    {"label": "placebo", "input": "inputs/sample-b.dat"}
  ]
}

The subject never sees arm labels, source paths, run order, output paths, or
the batch manifest. Each repeat block runs every arm exactly once; blocks are
grouped in full cycles so each arm appears equally often at every chronological
position (Latin-square position balance) with seeded random symbol/cycle
assignment. A design with repeats not divisible by arm count is rejected.
"""
from __future__ import annotations

import argparse
import json
import random
import secrets
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from neutral_runner import (  # noqa: E402
    DEFAULT_SYSTEM_PROMPT_FILE,
    PLACEHOLDER,
    REPO_ROOT,
    run_once,
    sha256_bytes,
    sha256_file,
)


def _resolve(base: Path, raw: str) -> Path:
    p = Path(raw)
    return p if p.is_absolute() else (base / p)


def _str_list(value: Any, name: str) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(v, str) and v for v in value):
        raise ValueError(f"design.{name} must be a non-empty list of non-empty strings")
    if len(set(value)) != len(value):
        raise ValueError(f"design.{name} contains duplicates")
    return list(value)


def load_design(design_path: Path) -> dict[str, Any]:
    design_path = design_path.resolve()
    base = design_path.parent
    raw = json.loads(design_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("design must be a JSON object")

    model = raw.get("model")
    if not isinstance(model, str) or not model.strip():
        raise ValueError("design.model must be a non-empty string")
    allowed_models = _str_list(raw.get("allowed_models"), "allowed_models")
    if model not in allowed_models:
        raise ValueError("design.model must be included in design.allowed_models")
    allowed_providers = _str_list(raw.get("allowed_providers"), "allowed_providers")

    prompt_raw = raw.get("prompt_template_file")
    if not isinstance(prompt_raw, str):
        raise ValueError("design.prompt_template_file must be a string")
    prompt_path = _resolve(base, prompt_raw)
    prompt_template = prompt_path.read_text(encoding="utf-8")
    if PLACEHOLDER not in prompt_template:
        raise ValueError(f"prompt template must contain {PLACEHOLDER}")
    if str(REPO_ROOT) in prompt_template:
        raise ValueError("prompt template contains the source repository path")

    sys_raw = raw.get("system_prompt_file")
    if sys_raw is None:
        system_prompt_text = DEFAULT_SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
        system_prompt_source = str(DEFAULT_SYSTEM_PROMPT_FILE)
    else:
        if not isinstance(sys_raw, str):
            raise ValueError("design.system_prompt_file must be a string")
        sys_path = _resolve(base, sys_raw)
        system_prompt_text = sys_path.read_text(encoding="utf-8")
        system_prompt_source = str(sys_path)
    if not system_prompt_text.strip():
        raise ValueError("system prompt is empty")
    if str(REPO_ROOT) in system_prompt_text:
        raise ValueError("system prompt contains the source repository path")

    repeats = raw.get("repeats")
    if not isinstance(repeats, int) or repeats < 1:
        raise ValueError("design.repeats must be an integer >= 1")
    timeout_s = raw.get("timeout_s", 600)
    if not isinstance(timeout_s, int) or timeout_s < 1:
        raise ValueError("design.timeout_s must be an integer >= 1")

    arms_raw = raw.get("arms")
    if not isinstance(arms_raw, list) or len(arms_raw) < 2:
        raise ValueError("design.arms must contain at least two arms")
    if repeats % len(arms_raw) != 0:
        raise ValueError(
            "design.repeats must be a multiple of len(arms) for exact position balance"
        )
    arms: list[dict[str, Any]] = []
    labels: set[str] = set()
    for i, arm in enumerate(arms_raw):
        if not isinstance(arm, dict):
            raise ValueError("each arm must be an object")
        label = arm.get("label")
        inp = arm.get("input")
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"arm {i} label must be a non-empty string")
        if len(label) < 4:
            raise ValueError(f"arm {i} label must be at least 4 characters for leak scanning")
        if not isinstance(inp, str) or not inp.strip():
            raise ValueError(f"arm {i} input must be a path string")
        if label in labels:
            raise ValueError(f"duplicate arm label: {label}")
        labels.add(label)
        inp_path = _resolve(base, inp)
        if not inp_path.is_file():
            raise FileNotFoundError(inp_path)
        arms.append(
            {
                "label": label,
                "input_path": str(inp_path.resolve()),
                "input_sha256": sha256_file(inp_path),
            }
        )

    forbidden = raw.get("forbidden_tokens", [])
    if not isinstance(forbidden, list) or not all(isinstance(t, str) and t for t in forbidden):
        raise ValueError("design.forbidden_tokens must be a list of non-empty strings")
    allowed_input = raw.get("allowed_input_tokens", [])
    if not isinstance(allowed_input, list) or not all(
        isinstance(t, str) and t for t in allowed_input
    ):
        raise ValueError("design.allowed_input_tokens must be a list of non-empty strings")
    if len(set(allowed_input)) != len(allowed_input):
        raise ValueError("design.allowed_input_tokens contains duplicates")
    if set(allowed_input) & set(forbidden):
        raise ValueError("allowed_input_tokens must be separate from forbidden_tokens")
    if set(allowed_input) & set(labels):
        raise ValueError("allowed_input_tokens must be separate from arm labels")

    seed = raw.get("seed")
    if seed is None:
        seed = secrets.token_hex(16)
    else:
        seed = str(seed)
    return {
        "raw": raw,
        "design_path": str(design_path),
        "design_sha256": sha256_file(design_path),
        "model": model,
        "allowed_models": allowed_models,
        "allowed_providers": allowed_providers,
        "prompt_template": prompt_template,
        "prompt_template_path": str(prompt_path.resolve()),
        "prompt_template_sha256": sha256_bytes(prompt_template.encode("utf-8")),
        "system_prompt_text": system_prompt_text,
        "system_prompt_source": system_prompt_source,
        "system_prompt_sha256": sha256_bytes(system_prompt_text.encode("utf-8")),
        "repeats": repeats,
        "timeout_s": timeout_s,
        "arms": arms,
        "seed": seed,
        "forbidden_tokens": forbidden,
        "allowed_input_tokens": allowed_input,
    }


def build_schedule(design: dict[str, Any]) -> list[dict[str, int]]:
    """Build exact position-balanced Latin-square schedule in cycles of n_arms."""
    rng = random.Random(design["seed"])
    n_arms = len(design["arms"])
    cycles = design["repeats"] // n_arms
    schedule: list[dict[str, int]] = []
    for cycle in range(cycles):
        permutation = list(range(n_arms))
        rng.shuffle(permutation)
        for row in range(n_arms):
            repeat = cycle * n_arms + row
            for position in range(n_arms):
                arm_index = permutation[(position + row) % n_arms]
                schedule.append(
                    {"repeat": repeat, "position": position, "arm_index": arm_index}
                )
    return schedule


def position_counts(design: dict[str, Any], schedule: list[dict[str, int]]) -> dict[str, list[int]]:
    n_arms = len(design["arms"])
    counts = {arm["label"]: [0] * n_arms for arm in design["arms"]}
    for slot in schedule:
        label = design["arms"][slot["arm_index"]]["label"]
        counts[label][slot["position"]] += 1
    return counts


def batch_model_checks(
    entries: list[dict[str, Any]],
    *,
    requested_model: str,
    allowed_models: list[str],
    allowed_providers: list[str],
) -> dict[str, Any]:
    """Cross-run model/provider consistency checks; fails closed on missing data."""
    per_run_models: list[list[str]] = []
    per_run_providers: list[list[str]] = []
    fallback_count = 0
    all_launched = bool(entries)
    for entry in entries:
        obs = entry.get("observed_model") or {}
        models = sorted(
            set(obs.get("stream_assistant") or [])
            | set(obs.get("transcript_assistant") or [])
        )
        providers = sorted(set(obs.get("provider_routes") or []))
        per_run_models.append(models)
        per_run_providers.append(providers)
        fallback_count += len(obs.get("fallback_events") or [])
        if not entry.get("launched", False):
            all_launched = False

    def each_single_same(items: list[list[str]]) -> tuple[bool, list[str]]:
        if not items or any(len(x) != 1 for x in items):
            return False, []
        union = sorted({x[0] for x in items})
        return len(union) == 1, union

    models_ok, model_union = each_single_same(per_run_models)
    providers_ok, provider_union = each_single_same(per_run_providers)
    requested_ok = models_ok and model_union == [requested_model]
    allowed_model_ok = models_ok and set(model_union) <= set(allowed_models)
    provider_allowed_ok = providers_ok and set(provider_union) <= set(allowed_providers)
    no_fallback = all_launched and fallback_count == 0
    return {
        "all_launched": all_launched,
        "single_assistant_model_across_runs": models_ok,
        "assistant_model_union": model_union,
        "all_assistant_models_match_requested": requested_ok,
        "all_assistant_models_in_allowed": allowed_model_ok,
        "single_provider_route_across_runs": providers_ok,
        "provider_route_union": provider_union,
        "all_provider_routes_in_allowed": provider_allowed_ok,
        "no_fallback_events_across_runs": bool(no_fallback),
        "fallback_event_count": fallback_count,
        "ok": bool(
            all_launched
            and models_ok
            and requested_ok
            and allowed_model_ok
            and providers_ok
            and provider_allowed_ok
            and no_fallback
        ),
    }


def run_batch(
    *,
    design_path: Path,
    out_dir: Path,
    cli_bin: str = "claude",
    tmp_root: Path = Path("/tmp"),
) -> dict[str, Any]:
    design = load_design(design_path)
    out_dir = out_dir.resolve()
    if out_dir.exists() and any(out_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {out_dir}")
    out_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    runs_dir = out_dir / "runs"
    runs_dir.mkdir(mode=0o700)

    all_labels = [arm["label"] for arm in design["arms"]]
    schedule = build_schedule(design)
    counts = position_counts(design, schedule)
    cycles = design["repeats"] // len(design["arms"])
    balance_exact = all(
        all(count == cycles for count in position_list)
        for position_list in counts.values()
    )

    manifest_runs: list[dict[str, Any]] = []
    started_at = datetime.now(timezone.utc).isoformat()

    for order_index, slot in enumerate(schedule):
        run_id = secrets.token_hex(8)
        arm = design["arms"][slot["arm_index"]]
        run_out = runs_dir / run_id
        try:
            meta = run_once(
                input_path=Path(arm["input_path"]),
                prompt_template_text=design["prompt_template"],
                out_dir=run_out,
                model=design["model"],
                allowed_models=design["allowed_models"],
                allowed_providers=design["allowed_providers"],
                system_prompt_text=design["system_prompt_text"],
                timeout_s=design["timeout_s"],
                cli_bin=cli_bin,
                tmp_root=tmp_root,
                forbidden_tokens=design["forbidden_tokens"],
                allowed_input_tokens=design["allowed_input_tokens"],
                arm_labels=all_labels,
                run_id=run_id,
            )
            entry = {
                "order_index": order_index,
                "repeat": slot["repeat"],
                "position": slot["position"],
                "run_id": run_id,
                "arm": arm["label"],
                "input_sha256": arm["input_sha256"],
                "artifact_dir": f"runs/{run_id}",
                "launched": meta.get("launched", False),
                "ok": bool(meta["ok"]),
                "isolation_errors": meta["isolation_errors"],
                "exit_code": meta["exit_code"],
                "observed_model": meta.get("observed_model"),
                "input_scan": {
                    "passed": meta.get("input_scan", {}).get("passed"),
                    "input_hits": meta.get("input_scan", {}).get("input_hits"),
                    "prompt_hits": meta.get("input_scan", {}).get("prompt_hits"),
                    "system_prompt_hits": meta.get("input_scan", {}).get("system_prompt_hits"),
                },
            }
        except Exception as exc:
            entry = {
                "order_index": order_index,
                "repeat": slot["repeat"],
                "position": slot["position"],
                "run_id": run_id,
                "arm": arm["label"],
                "input_sha256": arm["input_sha256"],
                "artifact_dir": f"runs/{run_id}",
                "launched": False,
                "ok": False,
                "error": f"{type(exc).__name__}: {exc}",
            }
        manifest_runs.append(entry)

    model_checks = batch_model_checks(
        manifest_runs,
        requested_model=design["model"],
        allowed_models=design["allowed_models"],
        allowed_providers=design["allowed_providers"],
    )
    all_runs_ok = all(r.get("ok") for r in manifest_runs)
    input_scans_passed = all(
        bool((r.get("input_scan") or {}).get("passed")) for r in manifest_runs
    )
    batch_checks = {
        "all_runs_ok": all_runs_ok,
        "all_input_scans_passed": input_scans_passed,
        "position_balance_exact": balance_exact,
        "model_and_provider_consistency": model_checks["ok"],
    }
    batch_errors = [key for key, passed in batch_checks.items() if not passed]
    manifest: dict[str, Any] = {
        "schema": "neutral-isolated-batch-v2",
        "started_at_utc": started_at,
        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
        "design_path": design["design_path"],
        "design_sha256": design["design_sha256"],
        "model": design["model"],
        "allowed_models": design["allowed_models"],
        "allowed_providers": design["allowed_providers"],
        "prompt_template_sha256": design["prompt_template_sha256"],
        "system_prompt_sha256": design["system_prompt_sha256"],
        "repeats": design["repeats"],
        "seed": design["seed"],
        "schedule_policy": (
            "cycles of n_arms repeats; randomized Latin-square permutation per cycle; "
            "every arm appears once per block and equally often at each position"
        ),
        "cycles": cycles,
        "position_balance_exact": balance_exact,
        "position_counts": counts,
        "arms": [
            {
                "label": arm["label"],
                "input_path": arm["input_path"],
                "input_sha256": arm["input_sha256"],
            }
            for arm in design["arms"]
        ],
        "forbidden_tokens": design["forbidden_tokens"],
        "allowed_input_tokens": design["allowed_input_tokens"],
        "runs": manifest_runs,
        "batch_checks": batch_checks,
        "batch_model_checks": model_checks,
        "batch_errors": batch_errors,
        "ok": all(batch_checks.values()),
        "successful_runs": sum(1 for r in manifest_runs if r.get("ok")),
        "total_runs": len(manifest_runs),
    }
    (out_dir / "batch_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--claude-bin", default="claude")
    parser.add_argument("--tmp-root", type=Path, default=Path("/tmp"))
    args = parser.parse_args(argv)
    manifest = run_batch(
        design_path=args.design,
        out_dir=args.out_dir,
        cli_bin=args.claude_bin,
        tmp_root=args.tmp_root,
    )
    print(
        json.dumps(
            {
                "ok": manifest["ok"],
                "successful_runs": manifest["successful_runs"],
                "total_runs": manifest["total_runs"],
                "batch_errors": manifest["batch_errors"],
                "position_balance_exact": manifest["position_balance_exact"],
                "out_dir": str(args.out_dir.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0 if manifest["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
