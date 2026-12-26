#!/usr/bin/env python3
"""Run one isolated, neutral-context Claude CLI session.

This module is infrastructure for future pre-registered counterfactual
experiments. It does not define an experimental hypothesis, arm semantics, or
judging criteria.  It only guarantees that a subject session:

- runs in a fresh neutral temporary directory containing one opaque-named input;
- gets a neutral user prompt with only the opaque relative filename substituted;
- gets a neutral system prompt and no project files, git history, CLAUDE.md,
  user settings, memory, MCP servers, or slash commands;
- has only the restricted Read tool, confined to the neutral working directory;
- uses a fresh temporary HOME and Claude config directory;
- produces archived raw stdout, stderr, session transcript, prompt text, input
  bytes, hashes, and an isolation self-check manifest.

The runner refuses to claim success if the self-check detects leakage of the
source repository path, the API key, an outside-workspace tool read, unexpected
workspace files, missing/ambiguous transcript, or a non-neutral path shape.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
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


def _parse_stream(stdout_path: Path) -> dict[str, Any]:
    init_events: list[dict[str, Any]] = []
    assistant_models: list[str] = []
    tool_uses: list[dict[str, Any]] = []
    result_events: list[dict[str, Any]] = []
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
            if etype == "system" and event.get("subtype") == "init":
                init_events.append(event)
            elif etype == "assistant":
                msg = event.get("message") or {}
                if isinstance(msg, dict):
                    model = msg.get("model")
                    if isinstance(model, str):
                        assistant_models.append(model)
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
        "malformed_stdout_lines": lines_bad,
    }


def _scan_token(paths: list[Path], token: str) -> list[str]:
    if not token:
        return []
    data = token.encode("utf-8")
    hits: list[str] = []
    for path in paths:
        if path.exists() and data in path.read_bytes():
            hits.append(path.name)
    return hits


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
    except Exception as exc:  # recorded as metadata, not fatal here
        return f"UNKNOWN: {exc}"


def run_once(
    *,
    input_path: Path,
    prompt_template_text: str,
    out_dir: Path,
    model: str,
    system_prompt_text: str | None = None,
    timeout_s: int = 600,
    cli_bin: str = "claude",
    tmp_root: Path = Path("/tmp"),
    forbidden_tokens: list[str] | None = None,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Execute one neutral isolated subject run and return its metadata manifest."""
    input_path = input_path.resolve()
    out_dir = out_dir.resolve()
    if out_dir.exists() and any(out_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {out_dir}")
    _assert_outside_repo(tmp_root)
    if not input_path.exists():
        raise FileNotFoundError(input_path)
    if not input_path.is_file():
        raise ValueError(f"input is not a file: {input_path}")

    if system_prompt_text is None:
        system_prompt_text = DEFAULT_SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
    if not system_prompt_text.strip():
        raise ValueError("system prompt is empty")
    if str(REPO_ROOT) in prompt_template_text or str(REPO_ROOT) in system_prompt_text:
        raise ValueError("prompt/system prompt contains the source repository path")

    run_id = run_id or secrets.token_hex(NEUTRAL_TOKEN_BYTES)
    if len(run_id) < 8 or any(c not in "0123456789abcdef" for c in run_id):
        raise ValueError("run_id must be at least 8 lowercase hex characters")

    out_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp_root = tmp_root.resolve()
    t0 = time.monotonic()
    started_at = datetime.now(timezone.utc).isoformat()

    ws = home = config = None
    workspace_input_name = None
    try:
        ws = _mk_neutral_dir(tmp_root)
        home = _mk_neutral_dir(tmp_root)
        config = _mk_neutral_dir(tmp_root)

        neutral_name = f"item-{secrets.token_hex(NEUTRAL_TOKEN_BYTES)}"
        workspace_input_name = neutral_name
        ws_input = ws / neutral_name
        input_bytes = input_path.read_bytes()
        ws_input.write_bytes(input_bytes)
        os.chmod(ws_input, 0o400)

        rendered_prompt = _render_prompt(prompt_template_text, neutral_name)
        if str(REPO_ROOT) in rendered_prompt:
            raise ValueError("rendered prompt contains the source repository path")

        prompt_text_path = out_dir / "prompt.txt"
        system_prompt_path = out_dir / "system_prompt.txt"
        input_copy_path = out_dir / "input.bin"
        stdout_path = out_dir / "stdout.stream.jsonl"
        stderr_path = out_dir / "stderr.txt"
        transcript_path = out_dir / "transcript.session.jsonl"
        prompt_text_path.write_text(rendered_prompt, encoding="utf-8")
        system_prompt_path.write_text(system_prompt_text, encoding="utf-8")
        input_copy_path.write_bytes(input_bytes)

        env = _minimal_env(home, config)
        cli_version = _claude_version(cli_bin, env, ws)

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
        session_lines = 0
        session_parse_errors = 0
        if transcript_present:
            for line in transcript_path.read_text(encoding="utf-8", errors="replace").splitlines():
                if not line.strip():
                    continue
                session_lines += 1
                try:
                    json.loads(line)
                except json.JSONDecodeError:
                    session_parse_errors += 1

        subject_visible = [
            prompt_text_path,
            system_prompt_path,
            stdout_path,
            stderr_path,
        ]
        if transcript_present:
            subject_visible.append(transcript_path)

        api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        repo_hits = _scan_token(subject_visible, str(REPO_ROOT))
        key_hits = _scan_token(subject_visible, api_key)
        forbidden = [t for t in (forbidden_tokens or []) if t]
        forbidden_hits = {t: _scan_token(subject_visible, t) for t in forbidden}
        forbidden_hits = {t: hits for t, hits in forbidden_hits.items() if hits}

        init_cwd = init.get("cwd") if isinstance(init, dict) else None
        init_tools = init.get("tools") if isinstance(init, dict) else None
        init_mcp = init.get("mcp_servers") if isinstance(init, dict) else None
        tools_ok = init_tools == ["Read"]
        mcp_ok = init_mcp == []
        cwd_ok = bool(init_cwd) and Path(str(init_cwd)).resolve() == ws.resolve()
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

        extra_ws_files = sorted(
            p.name for p in ws.iterdir() if p.name != neutral_name
        )
        workspace_only_input_ok = extra_ws_files == []

        # Protocol-shape checks (not scientific outcome checks).
        result_ok = len(parsed["result_events"]) == 1
        init_ok = len(parsed["init_events"]) == 1
        malformed_ok = parsed["malformed_stdout_lines"] == 0 and session_parse_errors == 0
        observed_models = parsed["assistant_models"]
        requested_vs_observed = {
            "requested": model,
            "init_reported": init.get("model") if isinstance(init, dict) else None,
            "assistant_messages": observed_models,
        }

        checks = {
            "workspace_under_tmp_and_outside_repo": bool(ws_under_tmp_ok),
            "init_cwd_matches_workspace": bool(cwd_ok),
            "init_tools_only_read": bool(tools_ok),
            "init_mcp_servers_empty": bool(mcp_ok),
            "tool_uses_only_read_inside_workspace": bool(
                not outside_tool_reads and not bad_tool_names
            ),
            "workspace_contains_only_neutral_input": bool(workspace_only_input_ok),
            "single_init_event": bool(init_ok),
            "single_result_event": bool(result_ok),
            "stdout_and_transcript_parseable": bool(malformed_ok),
            "transcript_captured": bool(transcript_present and session_lines > 0),
            "no_api_key_in_subject_artifacts": not key_hits,
            "repo_path_absent_from_subject_artifacts": not repo_hits,
            "no_forbidden_tokens_in_subject_artifacts": not forbidden_hits,
            "process_exit_zero": rc == 0 and not timed_out,
        }
        errors: list[str] = []
        for key, passed in checks.items():
            if not passed:
                errors.append(key)
        if forbidden_hits:
            errors.append("forbidden_token_hits")
        if repo_hits:
            errors.append("repo_path_hits")
        if key_hits:
            errors.append("api_key_hits")
        if outside_tool_reads:
            errors.append("outside_tool_reads")
        if bad_tool_names:
            errors.append("bad_tool_names")
        if extra_ws_files:
            errors.append("extra_workspace_files")

        artifacts = {}
        for path in sorted(out_dir.iterdir()):
            if path.is_file():
                artifacts[path.name] = {
                    "sha256": sha256_file(path),
                    "bytes": path.stat().st_size,
                }

        meta: dict[str, Any] = {
            "schema": "neutral-isolated-run-v1",
            "run_id": run_id,
            "started_at_utc": started_at,
            "finished_at_utc": datetime.now(timezone.utc).isoformat(),
            "duration_s": round(time.monotonic() - t0, 3),
            "timeout_s": timeout_s,
            "timed_out": timed_out,
            "exit_code": rc,
            "claude_cli_version": cli_version,
            "requested_model": model,
            "observed_model": requested_vs_observed,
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
                "cwd": init.get("cwd"),
                "tools": init.get("tools"),
                "mcp_servers": init.get("mcp_servers"),
                "model": init.get("model"),
                "claude_code_version": init.get("claude_code_version"),
                "output_style": init.get("output_style"),
            },
            "tool_uses": parsed["tool_uses"],
            "session_transcript": {
                "found_files": len(sessions),
                "lines": session_lines,
                "parse_errors": session_parse_errors,
            },
            "isolation_checks": checks,
            "isolation_errors": errors,
            "leak_scan": {
                "repo_path_hits": repo_hits,
                "api_key_hits": key_hits,
                "forbidden_token_hits": forbidden_hits,
            },
            "outside_tool_reads": outside_tool_reads,
            "bad_tool_names": bad_tool_names,
            "extra_workspace_files": extra_ws_files,
            "ok": not errors,
            "artifacts": artifacts,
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
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--system-prompt-file", type=Path, default=None)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--claude-bin", default="claude")
    parser.add_argument("--tmp-root", type=Path, default=Path("/tmp"))
    parser.add_argument("--forbidden-token", action="append", default=[])
    args = parser.parse_args(argv)

    system_prompt_text = None
    if args.system_prompt_file is not None:
        system_prompt_text = args.system_prompt_file.read_text(encoding="utf-8")
    meta = run_once(
        input_path=args.input,
        prompt_template_text=args.prompt_file.read_text(encoding="utf-8"),
        out_dir=args.out_dir,
        model=args.model,
        system_prompt_text=system_prompt_text,
        timeout_s=args.timeout,
        cli_bin=args.claude_bin,
        tmp_root=args.tmp_root,
        forbidden_tokens=args.forbidden_token,
    )
    print(json.dumps({"ok": meta["ok"], "errors": meta["isolation_errors"],
                      "out_dir": str(args.out_dir.resolve())}, ensure_ascii=False))
    return 0 if meta["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
