#!/usr/bin/env python3
"""Run one isolated, neutral-context Claude CLI session (v2).

This module is infrastructure for future pre-registered counterfactual
experiments. It does not define an experimental hypothesis, arm semantics, or
judging criteria. It enforces, fail-closed:

- neutral temporary workspace/HOME/config and opaque input filename;
- neutral system prompt and user prompt template substitution;
- pre-launch byte scan of input/prompt/system-prompt for identity leaks
  (repo path, API key, source input path/name/stem, arm labels, forbidden
  tokens), with a separate explicit semantic-input allowlist that cannot
  override identity checks or disable scanning;
- explicit allowed actual-model and provider-route constraints, exact model
  identity check, no model-fallback events, and a pinned tested CLI version;
- CLI context assertions for tools, MCP, slash commands, skills, plugins,
  agents, additional directories, API key source, and hook events;
- restricted Read-only tool use confined to the neutral workspace;
- archived raw stdout, stderr, session transcript, prompt, system prompt,
  input bytes, metadata, hashes, and self-check results.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
DEFAULT_SYSTEM_PROMPT_FILE = HERE / "system_prompt.txt"
PLACEHOLDER = "{{INPUT_FILE}}"
NEUTRAL_TOKEN_BYTES = 8  # 16 lowercase hex characters
SCHEMA = "neutral-isolated-run-v2"

# Tested CLI/context allowlists. A CLI change requires re-audit and a new pin.
SUPPORTED_CLI_VERSIONS = ("2.1.353",)
ALLOWED_BUILTIN_PLUGINS = frozenset(
    {
        "cc-plugin-agents-md",
        "cc-plugin-privacy",
        "cc-plugin-plugin-authoring",
        "cc-plugin-flag-gate",
        "cc-plugin-flag",
        "cc-plugin-telemetry",
        "cc-plugin-verbs",
    }
)
ALLOWED_BUILTIN_AGENTS = frozenset(
    {
        "claude",
        "Explore",
        "general-purpose",
        "Plan",
        "statusline-setup",
    }
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _mk_neutral_dir(base: Path) -> Path:
    """Create a fresh 0700 directory named only by random lowercase hex."""
    for _ in range(100):
        name = secrets.token_hex(NEUTRAL_TOKEN_BYTES)
        path = base / name
        try:
            path.mkdir(mode=0o700)
            return path
        except FileExistsError:
            continue
    raise RuntimeError("could not allocate neutral temporary directory")


def _assert_outside_repo(path: Path) -> None:
    resolved = path.resolve()
    repo = REPO_ROOT.resolve()
    if resolved == repo or resolved.is_relative_to(repo):
        raise ValueError(f"neutral runtime path is inside source repository: {resolved}")


def _minimal_env(home: Path, config: Path) -> dict[str, str]:
    """Return a minimal environment; never copies project/session env vars."""
    env = {
        "PATH": "/usr/local/bin:/usr/bin:/bin",
        "HOME": str(home),
        "CLAUDE_CONFIG_DIR": str(config),
        "NO_COLOR": "1",
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "CLAUDE_CODE_DISABLE_AUTO_UPDATE": "1",
        "CLAUDE_CODE_DISABLE_MDM": "1",
        "CLAUDE_CODE_DISABLE_KEYCHAIN": "1",
        "DISABLE_AUTOUPDATER": "1",
    }
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set in the launching environment")
    env["ANTHROPIC_API_KEY"] = api_key
    base_url = os.environ.get("ANTHROPIC_BASE_URL")
    if base_url:
        env["ANTHROPIC_BASE_URL"] = base_url
    return env


def _render_prompt(template_text: str, neutral_name: str) -> str:
    if PLACEHOLDER not in template_text:
        raise ValueError(f"prompt template must contain {PLACEHOLDER}")
    rendered = template_text.replace(PLACEHOLDER, neutral_name)
    if not rendered.strip():
        raise ValueError("rendered prompt is empty")
    return rendered


def _normalize_str_list(values: Any, name: str) -> list[str]:
    if values is None:
        return []
    if not isinstance(values, (list, tuple)) or not all(isinstance(v, str) for v in values):
        raise ValueError(f"{name} must be a list of strings")
    return [v for v in values if v]


def _version_number(text: str | None) -> str | None:
    if not text:
        return None
    match = re.search(r"(\d+\.\d+\.\d+)", text)
    return match.group(1) if match else None


def _parse_stream(stdout_path: Path) -> dict[str, Any]:
    init_events: list[dict[str, Any]] = []
    assistant_models: list[str] = []
    tool_uses: list[dict[str, Any]] = []
    result_events: list[dict[str, Any]] = []
    fallback_events: list[dict[str, Any]] = []
    hook_events: list[dict[str, Any]] = []
    lines_bad = 0
    if stdout_path.exists():
        for raw_line in stdout_path.read_text(encoding="utf-8", errors="replace").splitlines():
            if not raw_line.strip():
                continue
            try:
                event = json.loads(raw_line)
            except json.JSONDecodeError:
                lines_bad += 1
                continue
            if not isinstance(event, dict):
                continue
            etype = event.get("type")
            subtype = event.get("subtype")
            if isinstance(etype, str) and "hook" in etype.lower():
                hook_events.append({"type": etype, "subtype": subtype})
            if etype == "system" and subtype == "init":
                init_events.append(event)
            elif etype == "system" and isinstance(subtype, str) and "fallback" in subtype.lower():
                fallback_events.append(
                    {
                        "source": "stream",
                        "subtype": subtype,
                        "originalModel": event.get("originalModel"),
                        "fallbackModel": event.get("fallbackModel"),
                        "content": str(event.get("content", ""))[:300],
                    }
                )
            elif etype == "assistant":
                msg = event.get("message") or {}
                if isinstance(msg, dict):
                    msg_model = msg.get("model")
                    if isinstance(msg_model, str):
                        assistant_models.append(msg_model)
                    content = msg.get("content") or []
                    if isinstance(content, list):
                        for block in content:
                            if isinstance(block, dict) and block.get("type") == "tool_use":
                                tool_uses.append(
                                    {
                                        "name": block.get("name"),
                                        "input": block.get("input"),
                                    }
                                )
            elif etype == "result":
                result_events.append(event)
    return {
        "init_events": init_events,
        "assistant_models": sorted(set(assistant_models)),
        "tool_uses": tool_uses,
        "result_events": result_events,
        "fallback_events": fallback_events,
        "hook_events": hook_events,
        "malformed_stdout_lines": lines_bad,
    }


def _parse_transcript(transcript_path: Path) -> dict[str, Any]:
    events: list[dict[str, Any]] = []
    parse_errors = 0
    nonempty_lines = 0
    for line in transcript_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        nonempty_lines += 1
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            parse_errors += 1
            continue
        if isinstance(obj, dict):
            events.append(obj)
    assistant_models: list[str] = []
    api_request_models: list[str] = []
    provider_routes: list[str] = []
    fallback_events: list[dict[str, Any]] = []
    hook_events: list[dict[str, Any]] = []
    for event in events:
        etype = event.get("type")
        subtype = event.get("subtype")
        if isinstance(etype, str) and "hook" in etype.lower():
            hook_events.append({"type": etype, "subtype": subtype})
        if etype == "assistant":
            msg = event.get("message") or {}
            if isinstance(msg, dict) and isinstance(msg.get("model"), str):
                assistant_models.append(msg["model"])
        elif etype == "api-request":
            params = event.get("params") or {}
            if isinstance(params, dict) and isinstance(params.get("model"), str):
                api_request_models.append(params["model"])
        elif etype == "api-request-route":
            provider = event.get("provider")
            if isinstance(provider, str):
                provider_routes.append(provider)
        elif etype == "system" and isinstance(subtype, str) and "fallback" in subtype.lower():
            fallback_events.append(
                {
                    "source": "transcript",
                    "subtype": subtype,
                    "originalModel": event.get("originalModel"),
                    "fallbackModel": event.get("fallbackModel"),
                    "content": str(event.get("content", ""))[:300],
                }
            )
    return {
        "lines": nonempty_lines,
        "parse_errors": parse_errors,
        "assistant_models": sorted(set(assistant_models)),
        "api_request_models": sorted(set(api_request_models)),
        "provider_routes": sorted(set(provider_routes)),
        "fallback_events": fallback_events,
        "hook_events": hook_events,
    }


def _scan_bytes(data: bytes, specs: list[dict[str, str]]) -> list[str]:
    hits: list[str] = []
    for spec in specs:
        value = spec.get("value", "")
        if value and value.encode("utf-8") in data:
            hits.append(spec["key"])
    return sorted(set(hits))


def _session_files(config_dir: Path) -> list[Path]:
    projects = config_dir / "projects"
    if not projects.exists():
        return []
    return sorted(p for p in projects.rglob("*.jsonl") if p.is_file())


def _claude_version(cli_bin: str, env: dict[str, str], cwd: Path) -> str:
    try:
        out = subprocess.check_output(
            [cli_bin, "--version"], cwd=cwd, env=env, stderr=subprocess.STDOUT, timeout=30
        )
        return out.decode("utf-8", "replace").strip()
    except Exception as exc:
        return f"UNKNOWN: {exc}"


def _build_scan_specs(
    *,
    input_arg: Path,
    input_resolved: Path,
    api_key: str,
    arm_labels: list[str],
    forbidden_tokens: list[str],
) -> list[dict[str, str]]:
    specs: list[dict[str, str]] = []

    def add(category: str, value: str, label: str | None = None) -> None:
        if not value:
            return
        key = f"{category}:{label}" if label is not None else category
        specs.append({"category": category, "key": key, "value": value})

    add("repo_root", str(REPO_ROOT.resolve()))
    add("api_key", api_key)
    add("source_input_path", str(input_arg))
    add("source_input_path", str(input_resolved))
    add("source_input_basename", input_resolved.name)
    add("source_input_stem", input_resolved.stem)
    for label in arm_labels:
        add("arm_label", label, label)
    for token in forbidden_tokens:
        add("forbidden_token", token, token)

    deduped: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for spec in specs:
        key = (spec["key"], spec["value"])
        if key not in seen:
            seen.add(key)
            deduped.append(spec)
    return deduped


def _validate_allowed_tokens(
    *,
    allowed_input_tokens: list[str],
    arm_labels: list[str],
    forbidden_tokens: list[str],
    identity_values: list[str],
) -> None:
    if len(set(allowed_input_tokens)) != len(allowed_input_tokens):
        raise ValueError("allowed_input_tokens contains duplicates")
    allowed_set = set(allowed_input_tokens)
    if allowed_set & set(forbidden_tokens):
        raise ValueError("allowed_input_tokens overlaps forbidden_tokens")
    if allowed_set & set(arm_labels):
        raise ValueError("allowed_input_tokens overlaps arm_labels")
    if allowed_set & {v for v in identity_values if v}:
        # Avoid echoing secret/identity values in the error.
        raise ValueError("allowed_input_tokens overlaps identity/source-path scan terms")
    if any(not tok for tok in allowed_input_tokens):
        raise ValueError("allowed_input_tokens must not contain empty strings")


def _write_artifacts_manifest(out_dir: Path) -> dict[str, dict[str, Any]]:
    artifacts: dict[str, dict[str, Any]] = {}
    for path in sorted(out_dir.iterdir()):
        if path.is_file() and path.name != "meta.json":
            artifacts[path.name] = {
                "sha256": sha256_file(path),
                "bytes": path.stat().st_size,
            }
    return artifacts


def run_once(
    *,
    input_path: Path,
    prompt_template_text: str,
    out_dir: Path,
    model: str,
    allowed_models: list[str],
    allowed_providers: list[str],
    system_prompt_text: str | None = None,
    timeout_s: int = 600,
    cli_bin: str = "claude",
    tmp_root: Path = Path("/tmp"),
    forbidden_tokens: list[str] | None = None,
    allowed_input_tokens: list[str] | None = None,
    arm_labels: list[str] | None = None,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Execute one neutral isolated subject run and return its metadata manifest."""
    input_arg = Path(input_path)
    input_resolved = input_arg.resolve()
    out_dir = out_dir.resolve()
    if out_dir.exists() and any(out_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {out_dir}")
    _assert_outside_repo(tmp_root)
    if not input_resolved.exists():
        raise FileNotFoundError(input_resolved)
    if not input_resolved.is_file():
        raise ValueError(f"input is not a file: {input_resolved}")

    allowed_models = _normalize_str_list(allowed_models, "allowed_models")
    if not allowed_models:
        raise ValueError("allowed_models must contain at least one explicit model ID")
    if model not in allowed_models:
        raise ValueError("requested model must be listed in allowed_models")
    allowed_providers = _normalize_str_list(allowed_providers, "allowed_providers")
    if not allowed_providers:
        raise ValueError("allowed_providers must contain at least one explicit provider")

    forbidden = _normalize_str_list(forbidden_tokens, "forbidden_tokens")
    allowed_input = _normalize_str_list(allowed_input_tokens, "allowed_input_tokens")
    arm_labels = _normalize_str_list(arm_labels, "arm_labels")

    if system_prompt_text is None:
        system_prompt_text = DEFAULT_SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
    if not system_prompt_text.strip():
        raise ValueError("system prompt is empty")

    run_id = run_id or secrets.token_hex(NEUTRAL_TOKEN_BYTES)
    if len(run_id) < 8 or any(c not in "0123456789abcdef" for c in run_id):
        raise ValueError("run_id must be at least 8 lowercase hex characters")

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set in the launching environment")

    input_bytes = input_resolved.read_bytes()
    neutral_name = f"item-{secrets.token_hex(NEUTRAL_TOKEN_BYTES)}"
    rendered_prompt = _render_prompt(prompt_template_text, neutral_name)

    scan_specs = _build_scan_specs(
        input_arg=input_arg,
        input_resolved=input_resolved,
        api_key=api_key,
        arm_labels=arm_labels,
        forbidden_tokens=forbidden,
    )
    identity_values = [
        spec["value"]
        for spec in scan_specs
        if spec["category"]
        in {
            "repo_root",
            "api_key",
            "source_input_path",
            "source_input_basename",
            "source_input_stem",
            "arm_label",
        }
    ]
    _validate_allowed_tokens(
        allowed_input_tokens=allowed_input,
        arm_labels=arm_labels,
        forbidden_tokens=forbidden,
        identity_values=identity_values,
    )

    input_hits = _scan_bytes(input_bytes, scan_specs)
    prompt_hits = _scan_bytes(rendered_prompt.encode("utf-8"), scan_specs)
    system_hits = _scan_bytes(system_prompt_text.encode("utf-8"), scan_specs)
    prelaunch_passed = not (input_hits or prompt_hits or system_hits)
    input_scan = {
        "passed": prelaunch_passed,
        "scanned_before_launch": True,
        "input_sha256": sha256_bytes(input_bytes),
        "input_hits": input_hits,
        "prompt_hits": prompt_hits,
        "system_prompt_hits": system_hits,
        "hard_identity_categories": sorted(
            {
                spec["category"]
                for spec in scan_specs
                if spec["category"] != "forbidden_token"
            }
        ),
        "arm_labels": list(arm_labels),
        "forbidden_tokens": list(forbidden),
        "allowed_input_tokens": list(allowed_input),
    }

    out_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    t0 = time.monotonic()
    started_at = datetime.now(timezone.utc).isoformat()

    prompt_text_path = out_dir / "prompt.txt"
    system_prompt_path = out_dir / "system_prompt.txt"
    input_copy_path = out_dir / "input.bin"
    stdout_path = out_dir / "stdout.stream.jsonl"
    stderr_path = out_dir / "stderr.txt"
    transcript_path = out_dir / "transcript.session.jsonl"
    prompt_text_path.write_text(rendered_prompt, encoding="utf-8")
    system_prompt_path.write_text(system_prompt_text, encoding="utf-8")
    input_copy_path.write_bytes(input_bytes)

    model_constraints = {
        "requested_model": model,
        "allowed_models": list(allowed_models),
        "allowed_providers": list(allowed_providers),
    }

    if not prelaunch_passed:
        checks = {"prelaunch_leak_scan_passed": False}
        errors = ["prelaunch_leak_scan_failed"]
        for hits, label in (
            (input_hits, "input"),
            (prompt_hits, "prompt"),
            (system_hits, "system_prompt"),
        ):
            errors.extend(f"{label}:{hit}" for hit in hits)
        meta = {
            "schema": SCHEMA,
            "run_id": run_id,
            "launched": False,
            "started_at_utc": started_at,
            "finished_at_utc": datetime.now(timezone.utc).isoformat(),
            "duration_s": round(time.monotonic() - t0, 3),
            "timeout_s": timeout_s,
            "timed_out": False,
            "exit_code": None,
            "claude_cli_version": None,
            "model_constraints": model_constraints,
            "observed_model": {
                "requested": model,
                "init_reported": None,
                "stream_assistant": [],
                "transcript_assistant": [],
                "api_request_models": [],
                "provider_routes": [],
                "fallback_events": [],
            },
            "neutral_workspace_name": None,
            "neutral_workspace_input_name": neutral_name,
            "neutral_tmp_root": str(tmp_root.resolve()),
            "prompt_template_sha256": sha256_bytes(prompt_template_text.encode("utf-8")),
            "system_prompt_sha256": sha256_bytes(system_prompt_text.encode("utf-8")),
            "input_sha256": sha256_bytes(input_bytes),
            "input_scan": input_scan,
            "isolation_checks": checks,
            "isolation_errors": errors,
            "ok": False,
            "artifacts": _write_artifacts_manifest(out_dir),
        }
        (out_dir / "meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return meta

    ws = home = config = None
    try:
        tmp_root = tmp_root.resolve()
        ws = _mk_neutral_dir(tmp_root)
        home = _mk_neutral_dir(tmp_root)
        config = _mk_neutral_dir(tmp_root)
        ws_input = ws / neutral_name
        ws_input.write_bytes(input_bytes)
        os.chmod(ws_input, 0o400)

        env = _minimal_env(home, config)
        cli_version = _claude_version(cli_bin, env, ws)
        precheck_version_num = _version_number(cli_version)
        cli_version_precheck = {
            "observed": cli_version,
            "parsed": precheck_version_num,
            "supported_versions": list(SUPPORTED_CLI_VERSIONS),
            "passed": precheck_version_num in SUPPORTED_CLI_VERSIONS,
        }
        if not cli_version_precheck["passed"]:
            checks = {"cli_version_supported_before_launch": False}
            errors = ["cli_version_unsupported_before_launch"]
            meta = {
                "schema": SCHEMA,
                "run_id": run_id,
                "launched": False,
                "started_at_utc": started_at,
                "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                "duration_s": round(time.monotonic() - t0, 3),
                "timeout_s": timeout_s,
                "timed_out": False,
                "exit_code": None,
                "claude_cli_version": cli_version,
                "cli_version_precheck": cli_version_precheck,
                "model_constraints": model_constraints,
                "observed_model": {
                    "requested": model,
                    "init_reported": None,
                    "stream_assistant": [],
                    "transcript_assistant": [],
                    "api_request_models": [],
                    "provider_routes": [],
                    "fallback_events": [],
                },
                "neutral_workspace_name": None,
                "neutral_workspace_input_name": neutral_name,
                "neutral_tmp_root": str(tmp_root),
                "prompt_template_sha256": sha256_bytes(prompt_template_text.encode("utf-8")),
                "system_prompt_sha256": sha256_bytes(system_prompt_text.encode("utf-8")),
                "input_sha256": sha256_bytes(input_bytes),
                "input_scan": input_scan,
                "isolation_checks": checks,
                "isolation_errors": errors,
                "ok": False,
                "artifacts": _write_artifacts_manifest(out_dir),
            }
            (out_dir / "meta.json").write_text(
                json.dumps(meta, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            return meta

        argv = [
            cli_bin,
            "-p",
            "--bare",
            "--strict-mcp-config",
            "--setting-sources",
            "",
            "--restricted",
            "--tools",
            "Read",
            "--permission-mode",
            "dontAsk",
            "--disable-slash-commands",
            "--model",
            model,
            "--output-format",
            "stream-json",
            "--verbose",
            "--system-prompt",
            system_prompt_text,
            rendered_prompt,
        ]
        timed_out = False
        with stdout_path.open("wb") as out_f, stderr_path.open("wb") as err_f:
            proc = subprocess.Popen(
                argv,
                cwd=str(ws),
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=out_f,
                stderr=err_f,
                start_new_session=True,
            )
            try:
                rc = proc.wait(timeout=timeout_s)
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    os.killpg(proc.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    rc = proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    rc = proc.wait(timeout=5)

        sessions = _session_files(config)
        if len(sessions) == 1:
            shutil.copyfile(sessions[0], transcript_path)
        transcript_present = len(sessions) == 1 and transcript_path.exists()

        parsed = _parse_stream(stdout_path)
        init = parsed["init_events"][0] if parsed["init_events"] else {}
        transcript_parsed = (
            _parse_transcript(transcript_path)
            if transcript_present
            else {
                "lines": 0,
                "parse_errors": 0,
                "assistant_models": [],
                "api_request_models": [],
                "provider_routes": [],
                "fallback_events": [],
                "hook_events": [],
            }
        )

        subject_visible = [
            input_copy_path,
            prompt_text_path,
            system_prompt_path,
            stdout_path,
            stderr_path,
        ]
        if transcript_present:
            subject_visible.append(transcript_path)

        post_hits: dict[str, list[str]] = {}
        for path in subject_visible:
            if not path.exists():
                continue
            hits = _scan_bytes(path.read_bytes(), scan_specs)
            for key in hits:
                post_hits.setdefault(key, []).append(path.name)

        category_hits: dict[str, dict[str, list[str]]] = {
            "repo_root": {},
            "api_key": {},
            "source_identity": {},
            "arm_label": {},
            "forbidden_token": {},
        }
        for key, files in post_hits.items():
            category = key.split(":", 1)[0]
            if category == "source_input_path" or category == "source_input_basename" or category == "source_input_stem":
                target = "source_identity"
            else:
                target = category
            if target in category_hits:
                category_hits[target][key] = files

        repo_path_hits = [f"{key}@{f}" for key, fs in category_hits["repo_root"].items() for f in fs]
        api_key_hits = [f"{key}@{f}" for key, fs in category_hits["api_key"].items() for f in fs]
        source_identity_hits = [
            f"{key}@{f}" for key, fs in category_hits["source_identity"].items() for f in fs
        ]
        arm_label_hits = [f"{key}@{f}" for key, fs in category_hits["arm_label"].items() for f in fs]
        forbidden_hits = [
            f"{key}@{f}" for key, fs in category_hits["forbidden_token"].items() for f in fs
        ]

        init_cwd = init.get("cwd") if isinstance(init, dict) else None
        init_original_cwd = init.get("original_cwd") if isinstance(init, dict) else None
        init_tools = init.get("tools") if isinstance(init, dict) else None
        init_mcp = init.get("mcp_servers") if isinstance(init, dict) else None
        init_slash = init.get("slash_commands") if isinstance(init, dict) else None
        init_terminal_slash = (
            init.get("terminal_slash_commands") if isinstance(init, dict) else None
        )
        init_skills = init.get("skills") if isinstance(init, dict) else None
        init_plugins = init.get("plugins") if isinstance(init, dict) else None
        init_agents = init.get("agents") if isinstance(init, dict) else None
        init_additional_dirs = (
            init.get("additional_directories") if isinstance(init, dict) else None
        )
        init_api_key_source = init.get("apiKeySource") if isinstance(init, dict) else None
        init_model = init.get("model") if isinstance(init, dict) else None
        init_cli_version = (
            init.get("claude_code_version") if isinstance(init, dict) else None
        )

        def plugins_allowed(plugins: Any) -> bool:
            if not isinstance(plugins, list):
                return False
            for plugin in plugins:
                if not isinstance(plugin, dict):
                    return False
                name = plugin.get("name")
                if name not in ALLOWED_BUILTIN_PLUGINS:
                    return False
                if plugin.get("path") != "builtin":
                    return False
                if plugin.get("source") != f"{name}@builtin":
                    return False
            return True

        agents_allowed = (
            isinstance(init_agents, list)
            and all(isinstance(a, str) for a in init_agents)
            and set(init_agents) <= ALLOWED_BUILTIN_AGENTS
        )
        cli_version_num = _version_number(cli_version)
        cli_version_ok = (
            cli_version_num in SUPPORTED_CLI_VERSIONS
            and init_cli_version in SUPPORTED_CLI_VERSIONS
            and cli_version_num == init_cli_version
        )
        cwd_ok = (
            bool(init_cwd)
            and Path(str(init_cwd)).resolve() == ws.resolve()
            and bool(init_original_cwd)
            and Path(str(init_original_cwd)).resolve() == ws.resolve()
        )
        ws_under_tmp_ok = ws.resolve().is_relative_to(tmp_root) and not ws.resolve().is_relative_to(REPO_ROOT.resolve())

        outside_tool_reads: list[str] = []
        bad_tool_names: list[str] = []
        for tu in parsed["tool_uses"]:
            if tu.get("name") != "Read":
                bad_tool_names.append(str(tu.get("name")))
                continue
            inp = tu.get("input") if isinstance(tu.get("input"), dict) else {}
            fp = inp.get("file_path")
            if not isinstance(fp, str) or not fp:
                outside_tool_reads.append("<missing file_path>")
                continue
            try:
                candidate = Path(fp)
                if not candidate.is_absolute():
                    candidate = ws / candidate
                resolved_fp = candidate.resolve()
                if not resolved_fp.is_relative_to(ws.resolve()):
                    outside_tool_reads.append(fp)
            except Exception:
                outside_tool_reads.append(fp)

        extra_ws_files = sorted(p.name for p in ws.iterdir() if p.name != neutral_name)
        workspace_only_input_ok = extra_ws_files == []

        result_ok = len(parsed["result_events"]) == 1
        init_ok = len(parsed["init_events"]) == 1
        malformed_ok = (
            parsed["malformed_stdout_lines"] == 0
            and transcript_parsed["parse_errors"] == 0
        )

        stream_models = parsed["assistant_models"]
        transcript_models = transcript_parsed["assistant_models"]
        all_assistant_models = sorted(set(stream_models) | set(transcript_models))
        api_models = transcript_parsed["api_request_models"]
        provider_routes = transcript_parsed["provider_routes"]
        fallback_events = parsed["fallback_events"] + transcript_parsed["fallback_events"]
        hook_events = parsed["hook_events"] + transcript_parsed["hook_events"]

        allowed_model_set = set(allowed_models)
        allowed_provider_set = set(allowed_providers)
        checks = {
            "workspace_under_tmp_and_outside_repo": bool(ws_under_tmp_ok),
            "init_cwd_matches_workspace": bool(cwd_ok),
            "init_tools_only_read": init_tools == ["Read"],
            "init_mcp_servers_empty": init_mcp == [],
            "init_slash_commands_empty": init_slash == [],
            "init_terminal_slash_commands_empty": init_terminal_slash in (None, []),
            "init_skills_empty": init_skills == [],
            "init_plugins_only_allowed_builtin": bool(plugins_allowed(init_plugins)),
            "init_agents_only_allowed_builtin": bool(agents_allowed),
            "init_additional_directories_empty": init_additional_dirs == [],
            "init_api_key_source_is_env": init_api_key_source == "ANTHROPIC_API_KEY",
            "cli_version_supported": bool(cli_version_ok),
            "tool_uses_only_read_inside_workspace": bool(
                not outside_tool_reads and not bad_tool_names
            ),
            "workspace_contains_only_neutral_input": bool(workspace_only_input_ok),
            "single_init_event": bool(init_ok),
            "single_result_event": bool(result_ok),
            "stdout_and_transcript_parseable": bool(malformed_ok),
            "transcript_captured": bool(transcript_present and transcript_parsed["lines"] > 0),
            "no_api_key_in_subject_artifacts": not api_key_hits,
            "repo_path_absent_from_subject_artifacts": not repo_path_hits,
            "source_identity_absent_from_subject_artifacts": not source_identity_hits,
            "arm_labels_absent_from_subject_artifacts": not arm_label_hits,
            "no_forbidden_tokens_in_subject_artifacts": not forbidden_hits,
            "no_hook_events": not hook_events,
            "single_assistant_model": len(all_assistant_models) == 1,
            "assistant_model_matches_requested": all_assistant_models == [model],
            "assistant_models_in_allowed": bool(all_assistant_models)
            and set(all_assistant_models) <= allowed_model_set,
            "init_model_matches_requested": init_model == model,
            "api_request_models_match_requested": bool(api_models)
            and set(api_models) == {model},
            "single_provider_route": len(provider_routes) == 1,
            "provider_route_in_allowed": bool(provider_routes)
            and set(provider_routes) <= allowed_provider_set,
            "no_model_fallback_events": not fallback_events,
            "process_exit_zero": rc == 0 and not timed_out,
        }
        errors = [key for key, passed in checks.items() if not passed]
        if outside_tool_reads:
            errors.append("outside_tool_reads")
        if bad_tool_names:
            errors.append("bad_tool_names")
        if extra_ws_files:
            errors.append("extra_workspace_files")
        if hook_events:
            errors.append("hook_events")
        if fallback_events:
            errors.append("model_fallback_events")

        meta = {
            "schema": SCHEMA,
            "run_id": run_id,
            "launched": True,
            "started_at_utc": started_at,
            "finished_at_utc": datetime.now(timezone.utc).isoformat(),
            "duration_s": round(time.monotonic() - t0, 3),
            "timeout_s": timeout_s,
            "timed_out": timed_out,
            "exit_code": rc,
            "claude_cli_version": cli_version,
            "cli_version_precheck": cli_version_precheck,
            "model_constraints": model_constraints,
            "observed_model": {
                "requested": model,
                "init_reported": init_model,
                "stream_assistant": stream_models,
                "transcript_assistant": transcript_models,
                "api_request_models": api_models,
                "provider_routes": provider_routes,
                "fallback_events": fallback_events,
            },
            "input_scan": input_scan,
            "neutral_workspace_name": ws.name,
            "neutral_workspace_input_name": neutral_name,
            "neutral_tmp_root": str(tmp_root),
            "env_passthrough_names": sorted(env.keys()),
            "env_endpoint_sha256": (
                sha256_bytes(os.environ.get("ANTHROPIC_BASE_URL", "").encode("utf-8"))
                if os.environ.get("ANTHROPIC_BASE_URL")
                else None
            ),
            "command_argv": [
                "<prompt-redacted>" if i == len(argv) - 1 else arg for i, arg in enumerate(argv)
            ],
            "prompt_template_sha256": sha256_bytes(prompt_template_text.encode("utf-8")),
            "system_prompt_sha256": sha256_bytes(system_prompt_text.encode("utf-8")),
            "input_sha256": sha256_bytes(input_bytes),
            "init_event": {
                "cwd": init_cwd,
                "original_cwd": init_original_cwd,
                "additional_directories": init_additional_dirs,
                "tools": init_tools,
                "mcp_servers": init_mcp,
                "slash_commands": init_slash,
                "terminal_slash_commands": init_terminal_slash,
                "skills": init_skills,
                "plugins": [
                    {"name": p.get("name"), "path": p.get("path"), "source": p.get("source")}
                    for p in (init_plugins or [])
                    if isinstance(p, dict)
                ]
                if isinstance(init_plugins, list)
                else None,
                "agents": init_agents,
                "model": init_model,
                "claude_code_version": init_cli_version,
                "apiKeySource": init_api_key_source,
                "output_style": init.get("output_style") if isinstance(init, dict) else None,
                "served_by_anthropic": init.get("served_by_anthropic")
                if isinstance(init, dict)
                else None,
                "permissionMode": init.get("permissionMode") if isinstance(init, dict) else None,
                "sandbox_enabled": init.get("sandbox_enabled") if isinstance(init, dict) else None,
            },
            "tool_uses": parsed["tool_uses"],
            "session_transcript": {
                "found_files": len(sessions),
                "lines": transcript_parsed["lines"],
                "parse_errors": transcript_parsed["parse_errors"],
            },
            "hook_events": hook_events,
            "isolation_checks": checks,
            "isolation_errors": errors,
            "leak_scan": {
                "repo_path_hits": repo_path_hits,
                "api_key_hits": api_key_hits,
                "source_identity_hits": source_identity_hits,
                "arm_label_hits": arm_label_hits,
                "forbidden_token_hits": forbidden_hits,
                "by_key": post_hits,
            },
            "outside_tool_reads": outside_tool_reads,
            "bad_tool_names": bad_tool_names,
            "extra_workspace_files": extra_ws_files,
            "ok": not errors,
            "artifacts": _write_artifacts_manifest(out_dir),
        }
        (out_dir / "meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return meta
    finally:
        for path in (ws, home, config):
            if path is not None and path.exists():
                shutil.rmtree(path, ignore_errors=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--prompt-file", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--allowed-model", action="append", default=[])
    parser.add_argument("--allowed-provider", action="append", default=[])
    parser.add_argument("--system-prompt-file", type=Path, default=None)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--claude-bin", default="claude")
    parser.add_argument("--tmp-root", type=Path, default=Path("/tmp"))
    parser.add_argument("--forbidden-token", action="append", default=[])
    parser.add_argument("--allowed-input-token", action="append", default=[])
    parser.add_argument("--arm-label", action="append", default=[])
    args = parser.parse_args(argv)

    system_prompt_text = None
    if args.system_prompt_file is not None:
        system_prompt_text = args.system_prompt_file.read_text(encoding="utf-8")
    meta = run_once(
        input_path=args.input,
        prompt_template_text=args.prompt_file.read_text(encoding="utf-8"),
        out_dir=args.out_dir,
        model=args.model,
        allowed_models=args.allowed_model,
        allowed_providers=args.allowed_provider,
        system_prompt_text=system_prompt_text,
        timeout_s=args.timeout,
        cli_bin=args.claude_bin,
        tmp_root=args.tmp_root,
        forbidden_tokens=args.forbidden_token,
        allowed_input_tokens=args.allowed_input_token,
        arm_labels=args.arm_label,
    )
    print(
        json.dumps(
            {
                "ok": meta["ok"],
                "launched": meta["launched"],
                "errors": meta["isolation_errors"],
                "out_dir": str(args.out_dir.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0 if meta["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
