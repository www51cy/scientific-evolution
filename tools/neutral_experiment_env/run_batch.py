#!/usr/bin/env python3
"""Run a balanced, randomized batch of neutral isolated subject sessions.

Design JSON schema (paths relative to the design file unless absolute):

{
  "model": "sonnet",
  "prompt_template_file": "prompt_template.txt",
  "system_prompt_file": "system_prompt.txt",   # optional
  "repeats": 2,                                # each arm appears once per repeat block
  "seed": "optional-string-or-int",           # optional; recorded
  "timeout_s": 600,                            # optional
  "forbidden_tokens": ["optional semantic arm label"],
  "arms": [
    {"label": "treatment", "input": "inputs/treatment.json"},
    {"label": "placebo", "input": "inputs/placebo.json"}
  ]
}

The subject never sees arm labels, source paths, run order, output paths, or the
batch manifest. Each run receives only a fresh neutral workspace containing one
randomly named input file and the rendered prompt. The batch manifest (kept at
the output root, outside subject workspaces) maps opaque run IDs to arms only
after execution and records seed/order/input hashes/self-check results.
"""
from __future__ import annotations

import argparse
import hashlib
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


def load_design(design_path: Path) -> dict[str, Any]:
    design_path = design_path.resolve()
    base = design_path.parent
    raw = json.loads(design_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("design must be a JSON object")
    model = raw.get("model")
    if not isinstance(model, str) or not model.strip():
        raise ValueError("design.model must be a non-empty string")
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
    arms: list[dict[str, Any]] = []
    labels: set[str] = set()
    for i, arm in enumerate(arms_raw):
        if not isinstance(arm, dict):
            raise ValueError("each arm must be an object")
        label = arm.get("label")
        inp = arm.get("input")
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"arm {i} label must be a non-empty string")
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

    seed = raw.get("seed")
    if seed is None:
        seed = secrets.token_hex(16)
    else:
        seed = str(seed)
    forbidden = raw.get("forbidden_tokens", [])
    if not isinstance(forbidden, list) or not all(isinstance(t, str) for t in forbidden):
        raise ValueError("design.forbidden_tokens must be a list of strings")
    return {
        "raw": raw,
        "design_path": str(design_path),
        "design_sha256": sha256_file(design_path),
        "model": model,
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
    }


def build_schedule(design: dict[str, Any]) -> list[dict[str, int]]:
    rng = random.Random(design["seed"])
    schedule: list[dict[str, int]] = []
    n_arms = len(design["arms"])
    for repeat in range(design["repeats"]):
        order = list(range(n_arms))
        rng.shuffle(order)
        for arm_index in order:
            schedule.append({"repeat": repeat, "arm_index": arm_index})
    return schedule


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

    tokens = list(design["forbidden_tokens"])
    for arm in design["arms"]:
        if len(arm["label"]) >= 4:
            tokens.append(arm["label"])
        input_path = Path(arm["input_path"])
        for candidate in (arm["input_path"], input_path.name, input_path.stem):
            if len(candidate) >= 4:
                tokens.append(candidate)
    tokens = sorted(set(tokens))

    schedule = build_schedule(design)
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
                system_prompt_text=design["system_prompt_text"],
                timeout_s=design["timeout_s"],
                cli_bin=cli_bin,
                tmp_root=tmp_root,
                forbidden_tokens=tokens,
                run_id=run_id,
            )
            entry = {
                "order_index": order_index,
                "run_id": run_id,
                "arm": arm["label"],
                "repeat": slot["repeat"],
                "input_sha256": arm["input_sha256"],
                "artifact_dir": f"runs/{run_id}",
                "ok": bool(meta["ok"]),
                "isolation_errors": meta["isolation_errors"],
                "exit_code": meta["exit_code"],
                "observed_model": meta["observed_model"],
            }
        except Exception as exc:  # keep batch evidence and failure visible
            entry = {
                "order_index": order_index,
                "run_id": run_id,
                "arm": arm["label"],
                "repeat": slot["repeat"],
                "input_sha256": arm["input_sha256"],
                "artifact_dir": f"runs/{run_id}",
                "ok": False,
                "error": f"{type(exc).__name__}: {exc}",
            }
        manifest_runs.append(entry)

    manifest: dict[str, Any] = {
        "schema": "neutral-isolated-batch-v1",
        "started_at_utc": started_at,
        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
        "design_path": design["design_path"],
        "design_sha256": design["design_sha256"],
        "model": design["model"],
        "prompt_template_sha256": design["prompt_template_sha256"],
        "system_prompt_sha256": design["system_prompt_sha256"],
        "repeats": design["repeats"],
        "seed": design["seed"],
        "schedule_policy": "each repeat block shuffles all arms without replacement; opaque run_id random",
        "arms": [
            {
                "label": arm["label"],
                "input_path": arm["input_path"],
                "input_sha256": arm["input_sha256"],
            }
            for arm in design["arms"]
        ],
        "forbidden_tokens": tokens,
        "runs": manifest_runs,
        "ok": all(r.get("ok") for r in manifest_runs),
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
                "out_dir": str(args.out_dir.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0 if manifest["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
