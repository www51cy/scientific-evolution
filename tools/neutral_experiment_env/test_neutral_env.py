#!/usr/bin/env python3
"""Offline unit tests for the neutral experiment environment v2 (fake CLI)."""
from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import neutral_runner  # noqa: E402
import run_batch  # noqa: E402


FAKE_CLI_TEMPLATE = '''#!/usr/bin/env python3
import json, os, sys, time
from pathlib import Path

MODE = __MODE__
REPO = __REPO__
MARKER = __MARKER__

if "--version" in sys.argv:
    print("fake-claude 2.1.999" if MODE == "bad_version" else "fake-claude 2.1.353")
    raise SystemExit(0)

Path(MARKER).write_text("invoked\\n", encoding="utf-8")

argv = sys.argv[1:]
requested = argv[argv.index("--model") + 1] if "--model" in argv else "missing-model"
cwd = os.getcwd()
cfg = Path(os.environ["CLAUDE_CONFIG_DIR"])
sess = cfg / "projects" / "neutral" / "session.jsonl"
sess.parent.mkdir(parents=True, exist_ok=True)

entries = sorted(p.name for p in Path(cwd).iterdir())
input_name = entries[0] if entries else ""
input_bytes = (Path(cwd) / input_name).read_bytes() if input_name else b""
model_out = "other-model" if MODE == "other_model" else (
    "other-model" if MODE == "conditional_other" and b"BETA" in input_bytes else requested
)

if MODE == "extra":
    Path(cwd, "extra.txt").write_text("unexpected", encoding="utf-8")
if MODE == "symlink":
    try:
        os.symlink("/etc/hostname", Path(cwd, "link"))
    except FileExistsError:
        pass

if MODE == "outside":
    input_path = "/etc/hostname"
elif MODE == "traversal":
    input_path = "../outside"
elif MODE == "symlink":
    input_path = "link"
else:
    input_path = input_name

plugins = [
    {"name": "cc-plugin-agents-md", "path": "builtin", "source": "cc-plugin-agents-md@builtin"},
    {"name": "cc-plugin-privacy", "path": "builtin", "source": "cc-plugin-privacy@builtin"},
    {"name": "cc-plugin-plugin-authoring", "path": "builtin", "source": "cc-plugin-plugin-authoring@builtin"},
    {"name": "cc-plugin-flag-gate", "path": "builtin", "source": "cc-plugin-flag-gate@builtin"},
    {"name": "cc-plugin-flag", "path": "builtin", "source": "cc-plugin-flag@builtin"},
    {"name": "cc-plugin-verbs", "path": "builtin", "source": "cc-plugin-verbs@builtin"},
]
if MODE == "plugin":
    plugins.append({"name": "user-plugin", "path": "/tmp/user-plugin", "source": "user"})
agents = ["claude", "Explore", "general-purpose", "Plan", "statusline-setup"]
if MODE == "agent":
    agents.append("custom-agent")
slash_commands = [] if MODE != "slash" else ["deploy"]
skills = [] if MODE != "skill" else ["custom-skill"]
provider = "unexpectedProvider" if MODE == "other_provider" else "customEndpoint"

session_events = [
    {"type": "user", "cwd": cwd, "message": {"role": "user", "content": argv[-1] if argv else ""}},
    {"type": "api-request-route", "provider": provider, "credential": "key", "sessionId": "s"},
    {"type": "api-request", "params": {"model": model_out}, "sessionId": "s"},
    {"type": "assistant", "message": {"role": "assistant", "model": model_out,
                                       "content": [{"type": "text", "text": "OK"}]}},
]
if MODE == "hook":
    session_events.append({"type": "hook_pre_tool_use", "sessionId": "s"})
if MODE == "fallback":
    session_events.append({"type": "system", "subtype": "model_fallback",
                           "originalModel": model_out, "fallbackModel": "fallback-model",
                           "content": "forced fallback"})
sess.write_text("".join(json.dumps(e) + "\\n" for e in session_events), encoding="utf-8")

init_event = {
    "type": "system", "subtype": "init", "cwd": cwd, "original_cwd": cwd,
    "tools": ["Read"], "mcp_servers": [], "slash_commands": slash_commands,
    "terminal_slash_commands": None, "skills": skills, "plugins": plugins,
    "agents": agents, "model": model_out,
    "claude_code_version": "2.1.999" if MODE == "init_bad_version" else "2.1.353",
    "apiKeySource": "ANTHROPIC_API_KEY", "output_style": "default",
    "served_by_anthropic": False, "permissionMode": "dontAsk",
    "sandbox_enabled": False, "additional_directories": [],
}
print(json.dumps(init_event), flush=True)
if MODE == "timeout":
    time.sleep(10)
    raise SystemExit(0)
if MODE == "fallback":
    print(json.dumps({"type": "system", "subtype": "model_fallback",
                      "originalModel": model_out, "fallbackModel": "fallback-model",
                      "content": "forced fallback"}), flush=True)
print(json.dumps({"type": "assistant", "message": {
    "model": model_out, "content": [{"type": "tool_use", "name": "Read",
                                     "input": {"file_path": input_path}}]}}), flush=True)
text = REPO if MODE == "leak" else "OK"
print(json.dumps({"type": "assistant", "message": {
    "model": model_out, "content": [{"type": "text", "text": text}]}}), flush=True)
print(json.dumps({"type": "result", "subtype": "success", "is_error": False,
                  "result": text}), flush=True)
'''


class NeutralEnvTests(unittest.TestCase):
    def setUp(self):
        self._old_key = os.environ.get("ANTHROPIC_API_KEY")
        os.environ["ANTHROPIC_API_KEY"] = "test-secret-key-should-not-appear"
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.input_dir = self.root / "inputs"
        self.input_dir.mkdir()
        self.input = self.input_dir / "source-a1b2c3d4.dat"
        self.input.write_text('{"neutral_probe": "alpha"}\n', encoding="utf-8")
        self.prompt = self.root / "prompt.txt"
        self.prompt.write_text(
            "Read the file {{INPUT_FILE}} in the current directory using that exact "
            "relative file name, then reply with exactly: OK\n",
            encoding="utf-8",
        )
        self._counter = 0

    def tearDown(self):
        self.tmp.cleanup()
        if self._old_key is None:
            os.environ.pop("ANTHROPIC_API_KEY", None)
        else:
            os.environ["ANTHROPIC_API_KEY"] = self._old_key

    def _fake_cli(self, mode: str = "ok", marker: Path | None = None) -> tuple[Path, Path]:
        self._counter += 1
        marker = marker or (self.root / f"marker-{mode}-{self._counter}.txt")
        script = self.root / f"fake-claude-{mode}-{self._counter}.py"
        code = (
            FAKE_CLI_TEMPLATE.replace("__MODE__", repr(mode))
            .replace("__REPO__", repr(str(neutral_runner.REPO_ROOT)))
            .replace("__MARKER__", repr(str(marker)))
        )
        script.write_text(code, encoding="utf-8")
        script.chmod(script.stat().st_mode | stat.S_IXUSR)
        return script, marker

    def _run(
        self,
        mode: str = "ok",
        *,
        input_path: Path | None = None,
        out_name: str | None = None,
        arm_labels: list[str] | None = None,
        forbidden: list[str] | None = None,
        allowed_input: list[str] | None = None,
        timeout_s: int = 30,
        marker: Path | None = None,
    ):
        script, marker_path = self._fake_cli(mode, marker)
        out = self.root / (out_name or f"out-{mode}-{self._counter}")
        meta = neutral_runner.run_once(
            input_path=input_path or self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=out,
            model="fake-model",
            allowed_models=["fake-model"],
            allowed_providers=["customEndpoint"],
            timeout_s=timeout_s,
            cli_bin=str(script),
            forbidden_tokens=forbidden or [],
            allowed_input_tokens=allowed_input or [],
            arm_labels=arm_labels or [],
        )
        return meta, out, marker_path

    def test_run_once_ok_neutral_artifacts_and_input_scan(self):
        meta, out, marker = self._run(allowed_input=["neutral_probe"])
        self.assertTrue(meta["ok"], meta["isolation_errors"])
        self.assertTrue(meta["launched"])
        self.assertTrue(meta["input_scan"]["passed"])
        self.assertEqual(meta["input_scan"]["allowed_input_tokens"], ["neutral_probe"])
        self.assertEqual(meta["init_event"]["tools"], ["Read"])
        self.assertEqual(meta["observed_model"]["stream_assistant"], ["fake-model"])
        self.assertTrue(marker.exists())
        self.assertTrue((out / "transcript.session.jsonl").is_file())
        self.assertTrue((out / "stdout.stream.jsonl").is_file())
        for name, info in meta["artifacts"].items():
            self.assertEqual(
                hashlib.sha256((out / name).read_bytes()).hexdigest(), info["sha256"], name
            )
        neutral_name = meta["neutral_workspace_input_name"]
        self.assertIn(neutral_name, (out / "prompt.txt").read_text())
        self.assertTrue(neutral_name.startswith("item-"))
        self.assertRegex(meta["neutral_workspace_name"], r"^[0-9a-f]{16}$")
        self.assertFalse(Path("/tmp", meta["neutral_workspace_name"]).exists())
        self.assertNotIn("source-a1b2c3d4", (out / "prompt.txt").read_text())

    def test_prelaunch_input_arm_label_rejected_without_launch(self):
        bad_input = self.input_dir / "source-deadbeef.dat"
        bad_input.write_text('{"note": "arm_alpha_leak"}\n', encoding="utf-8")
        meta, out, marker = self._run(
            input_path=bad_input,
            arm_labels=["arm_alpha_leak"],
            out_name="out-prelaunch-arm",
        )
        self.assertFalse(meta["ok"])
        self.assertFalse(meta["launched"])
        self.assertFalse(meta["input_scan"]["passed"])
        self.assertIn("arm_label:arm_alpha_leak", meta["input_scan"]["input_hits"])
        self.assertIn("prelaunch_leak_scan_failed", meta["isolation_errors"])
        self.assertFalse(marker.exists(), "CLI must not be invoked after prelaunch rejection")
        self.assertFalse((out / "stdout.stream.jsonl").exists())
        self.assertFalse((out / "transcript.session.jsonl").exists())
        self.assertEqual(
            sorted(p.name for p in out.iterdir()),
            ["input.bin", "meta.json", "prompt.txt", "system_prompt.txt"],
        )

    def test_prelaunch_input_source_identity_and_repo_path_rejected(self):
        bad_source = self.input_dir / "source-unique99.dat"
        bad_source.write_text("mentions source-unique99 in body\n", encoding="utf-8")
        meta, _, marker = self._run(
            input_path=bad_source, out_name="out-prelaunch-source"
        )
        self.assertFalse(meta["launched"])
        self.assertIn("source_input_stem", meta["input_scan"]["input_hits"])
        self.assertFalse(marker.exists())

        repo_input = self.input_dir / "source-repo1.dat"
        repo_input.write_text(f"path is {neutral_runner.REPO_ROOT}\n", encoding="utf-8")
        meta2, _, marker2 = self._run(
            input_path=repo_input, out_name="out-prelaunch-repo"
        )
        self.assertFalse(meta2["launched"])
        self.assertIn("repo_root", meta2["input_scan"]["input_hits"])
        self.assertFalse(marker2.exists())

    def test_allowed_input_tokens_must_be_separate_from_identity_and_forbidden(self):
        with self.assertRaises(ValueError):
            self._run(
                out_name="out-overlap-label",
                arm_labels=["arm_alpha_leak"],
                allowed_input=["arm_alpha_leak"],
            )
        with self.assertRaises(ValueError):
            self._run(
                out_name="out-overlap-forbidden",
                forbidden=["forbidden_word"],
                allowed_input=["forbidden_word"],
            )

    def test_repo_path_leak_after_run_detected(self):
        meta, _, _ = self._run("leak", out_name="out-leak")
        self.assertFalse(meta["ok"])
        self.assertIn("repo_path_absent_from_subject_artifacts", meta["isolation_errors"])
        self.assertTrue(meta["leak_scan"]["repo_path_hits"])

    def test_outside_and_traversal_tool_reads_flagged(self):
        meta, _, _ = self._run("outside", out_name="out-outside")
        self.assertFalse(meta["ok"])
        self.assertIn("tool_uses_only_read_inside_workspace", meta["isolation_errors"])
        self.assertTrue(meta["outside_tool_reads"])
        meta2, _, _ = self._run("traversal", out_name="out-traversal")
        self.assertFalse(meta2["ok"])
        self.assertIn("../outside", meta2["outside_tool_reads"])

    def test_symlink_escape_and_extra_workspace_flagged(self):
        meta, _, _ = self._run("symlink", out_name="out-symlink")
        self.assertFalse(meta["ok"])
        self.assertIn("tool_uses_only_read_inside_workspace", meta["isolation_errors"])
        self.assertIn("workspace_contains_only_neutral_input", meta["isolation_errors"])
        self.assertIn("link", meta["extra_workspace_files"])
        self.assertTrue(meta["outside_tool_reads"])

        meta2, _, _ = self._run("extra", out_name="out-extra")
        self.assertFalse(meta2["ok"])
        self.assertEqual(meta2["extra_workspace_files"], ["extra.txt"])

    def test_context_metadata_rejections(self):
        cases = {
            "plugin": "init_plugins_only_allowed_builtin",
            "agent": "init_agents_only_allowed_builtin",
            "slash": "init_slash_commands_empty",
            "skill": "init_skills_empty",
            "hook": "no_hook_events",
        }
        for mode, expected in cases.items():
            with self.subTest(mode=mode):
                meta, _, _ = self._run(mode, out_name=f"out-{mode}")
                self.assertFalse(meta["ok"], mode)
                self.assertIn(expected, meta["isolation_errors"])

    def test_model_and_provider_constraints_fail_closed(self):
        for mode, expected in {
            "other_model": "assistant_model_matches_requested",
            "fallback": "no_model_fallback_events",
            "other_provider": "provider_route_in_allowed",
        }.items():
            with self.subTest(mode=mode):
                meta, _, _ = self._run(mode, out_name=f"out-{mode}")
                self.assertFalse(meta["ok"], mode)
                self.assertIn(expected, meta["isolation_errors"])
        meta_fallback, _, _ = self._run("fallback", out_name="out-fallback-again")
        self.assertTrue(meta_fallback["observed_model"]["fallback_events"])

    def test_cli_version_unsupported_rejected_before_subject_launch(self):
        meta, out, marker = self._run("bad_version", out_name="out-bad-version")
        self.assertFalse(meta["ok"])
        self.assertFalse(meta["launched"])
        self.assertIsNone(meta["exit_code"])
        self.assertIn("cli_version_unsupported_before_launch", meta["isolation_errors"])
        self.assertFalse(meta["cli_version_precheck"]["passed"])
        self.assertEqual(meta["cli_version_precheck"]["parsed"], "2.1.999")
        self.assertFalse(marker.exists(), "--version may run, but subject -p must not start")
        self.assertFalse((out / "stdout.stream.jsonl").exists())
        self.assertFalse((out / "transcript.session.jsonl").exists())
        self.assertEqual(
            sorted(p.name for p in out.iterdir()),
            ["input.bin", "meta.json", "prompt.txt", "system_prompt.txt"],
        )

    def test_cli_init_version_mismatch_flagged_after_run(self):
        meta, _, marker = self._run("init_bad_version", out_name="out-init-bad-version")
        self.assertFalse(meta["ok"])
        self.assertTrue(meta["launched"])
        self.assertTrue(marker.exists())
        self.assertIn("cli_version_supported", meta["isolation_errors"])

    def test_timeout_kills_and_cleans_workspace(self):
        meta, out, _ = self._run(
            "timeout", out_name="out-timeout", timeout_s=1
        )
        self.assertFalse(meta["ok"])
        self.assertTrue(meta["timed_out"])
        self.assertIn("process_exit_zero", meta["isolation_errors"])
        ws_name = meta["neutral_workspace_name"]
        self.assertTrue(ws_name)
        self.assertFalse(Path("/tmp", ws_name).exists())
        self.assertTrue((out / "meta.json").is_file())

    def test_batch_balanced_latin_square_opaque_and_ok(self):
        cli, _ = self._fake_cli("ok")
        arm_a = self.input_dir / "sample-a1b2c3d4.dat"
        arm_b = self.input_dir / "sample-b5c6d7e8.dat"
        arm_a.write_text('{"neutral_probe": "alpha"}\n', encoding="utf-8")
        arm_b.write_text('{"neutral_probe": "beta"}\n', encoding="utf-8")
        design = self.root / "design.json"
        design.write_text(
            json.dumps(
                {
                    "model": "fake-model",
                    "allowed_models": ["fake-model"],
                    "allowed_providers": ["customEndpoint"],
                    "prompt_template_file": "prompt.txt",
                    "system_prompt_file": str(HERE / "system_prompt.txt"),
                    "repeats": 2,
                    "seed": "test-seed",
                    "allowed_input_tokens": ["neutral_probe"],
                    "arms": [
                        {"label": "arm_alpha_treatment", "input": "inputs/sample-a1b2c3d4.dat"},
                        {"label": "arm_beta_placebo", "input": "inputs/sample-b5c6d7e8.dat"},
                    ],
                }
            ),
            encoding="utf-8",
        )
        out = self.root / "batch"
        manifest = run_batch.run_batch(
            design_path=design,
            out_dir=out,
            cli_bin=str(cli),
        )
        self.assertTrue(manifest["ok"], manifest.get("batch_errors"))
        self.assertEqual(manifest["successful_runs"], 4)
        self.assertTrue(manifest["position_balance_exact"])
        self.assertEqual(manifest["position_counts"]["arm_alpha_treatment"], [1, 1])
        self.assertEqual(manifest["position_counts"]["arm_beta_placebo"], [1, 1])
        self.assertEqual(manifest["batch_model_checks"]["assistant_model_union"], ["fake-model"])
        for block in (manifest["runs"][:2], manifest["runs"][2:]):
            self.assertEqual(
                {r["arm"] for r in block}, {"arm_alpha_treatment", "arm_beta_placebo"}
            )
        for run in manifest["runs"]:
            self.assertRegex(run["run_id"], r"^[0-9a-f]{16}$")
            run_dir = out / "runs" / run["run_id"]
            self.assertNotIn("arm_alpha_treatment", str(run_dir))
            self.assertNotIn("arm_beta_placebo", str(run_dir))
            prompt = (run_dir / "prompt.txt").read_text()
            self.assertNotIn("arm_alpha_treatment", prompt)
            self.assertNotIn("arm_beta_placebo", prompt)

    def test_batch_requires_repeats_multiple_of_arms(self):
        design = self.root / "bad-design.json"
        design.write_text(
            json.dumps(
                {
                    "model": "fake-model",
                    "allowed_models": ["fake-model"],
                    "allowed_providers": ["customEndpoint"],
                    "prompt_template_file": "prompt.txt",
                    "repeats": 1,
                    "arms": [
                        {"label": "arm_alpha_treatment", "input": "inputs/source-a1b2c3d4.dat"},
                        {"label": "arm_beta_placebo", "input": "inputs/source-a1b2c3d4.dat"},
                    ],
                }
            ),
            encoding="utf-8",
        )
        with self.assertRaises(ValueError):
            run_batch.load_design(design)

    def test_batch_model_consistency_helper_detects_cross_arm_mismatch(self):
        entries = [
            {
                "launched": True,
                "observed_model": {
                    "stream_assistant": ["fake-model"],
                    "transcript_assistant": ["fake-model"],
                    "provider_routes": ["customEndpoint"],
                    "fallback_events": [],
                },
            },
            {
                "launched": True,
                "observed_model": {
                    "stream_assistant": ["other-model"],
                    "transcript_assistant": ["other-model"],
                    "provider_routes": ["customEndpoint"],
                    "fallback_events": [],
                },
            },
        ]
        checks = run_batch.batch_model_checks(
            entries,
            requested_model="fake-model",
            allowed_models=["fake-model", "other-model"],
            allowed_providers=["customEndpoint"],
        )
        self.assertFalse(checks["ok"])
        self.assertFalse(checks["single_assistant_model_across_runs"])
        self.assertFalse(checks["all_assistant_models_match_requested"])

        checks_provider = run_batch.batch_model_checks(
            [
                {
                    "launched": True,
                    "observed_model": {
                        "stream_assistant": ["fake-model"],
                        "transcript_assistant": ["fake-model"],
                        "provider_routes": ["otherProvider"],
                        "fallback_events": [{"subtype": "model_fallback"}],
                    },
                }
            ],
            requested_model="fake-model",
            allowed_models=["fake-model"],
            allowed_providers=["customEndpoint"],
        )
        self.assertFalse(checks_provider["all_provider_routes_in_allowed"])
        self.assertFalse(checks_provider["no_fallback_events_across_runs"])

    def test_batch_integration_fails_on_cross_arm_model_mismatch(self):
        cli, _ = self._fake_cli("conditional_other")
        arm_a = self.input_dir / "sample-aa11bb22.dat"
        arm_b = self.input_dir / "sample-cc33dd44.dat"
        arm_a.write_text('{"neutral_probe": "ALPHA"}\n', encoding="utf-8")
        arm_b.write_text('{"neutral_probe": "BETA"}\n', encoding="utf-8")
        design = self.root / "design-mismatch.json"
        design.write_text(
            json.dumps(
                {
                    "model": "fake-model",
                    "allowed_models": ["fake-model", "other-model"],
                    "allowed_providers": ["customEndpoint"],
                    "prompt_template_file": "prompt.txt",
                    "repeats": 2,
                    "seed": "mismatch-seed",
                    "arms": [
                        {"label": "arm_alpha_treatment", "input": "inputs/sample-aa11bb22.dat"},
                        {"label": "arm_beta_placebo", "input": "inputs/sample-cc33dd44.dat"},
                    ],
                }
            ),
            encoding="utf-8",
        )
        manifest = run_batch.run_batch(
            design_path=design,
            out_dir=self.root / "batch-mismatch",
            cli_bin=str(cli),
        )
        self.assertFalse(manifest["ok"])
        self.assertFalse(manifest["batch_model_checks"]["ok"])
        self.assertFalse(manifest["batch_model_checks"]["single_assistant_model_across_runs"])
        self.assertIn("model_and_provider_consistency", manifest["batch_errors"])


if __name__ == "__main__":
    unittest.main()
