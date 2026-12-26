#!/usr/bin/env python3
"""Offline unit tests for the neutral experiment environment using a fake CLI."""
from __future__ import annotations

import json
import os
import stat
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import neutral_runner  # noqa: E402
import run_batch  # noqa: E402


FAKE_CLI_TEMPLATE = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path

MODE = {mode!r}
EXTRA = {extra!r}

if "--version" in sys.argv:
    print("fake-claude 0.0")
    raise SystemExit(0)

cwd = os.getcwd()
cfg = Path(os.environ["CLAUDE_CONFIG_DIR"])
sess = cfg / "projects" / "neutral" / "session.jsonl"
sess.parent.mkdir(parents=True, exist_ok=True)
session_line = {{"type": "user", "cwd": cwd, "message": {{"role": "user", "content": sys.argv[-1]}}}}
sess.write_text(json.dumps(session_line) + "\\n", encoding="utf-8")

if MODE == "extra":
    Path(cwd, "extra.txt").write_text("unexpected", encoding="utf-8")

items = os.listdir(cwd)
input_name = items[0] if items else ""
if MODE == "leak":
    input_name = {repo!r}
if MODE == "outside":
    input_path = "/etc/hostname"
else:
    input_path = str(Path(cwd) / input_name)

events = [
    {{"type": "system", "subtype": "init", "cwd": cwd, "tools": ["Read"],
      "mcp_servers": [], "model": "fake-init-model", "claude_code_version": "fake"}},
    {{"type": "assistant", "message": {{"model": "fake-observed-model",
      "content": [{{"type": "tool_use", "name": "Read", "input": {{"file_path": input_path}}}}]}}}},
    {{"type": "assistant", "message": {{"model": "fake-observed-model",
      "content": [{{"type": "text", "text": "OK"}}]}}}},
    {{"type": "result", "subtype": "success", "is_error": False, "result": "OK"}},
]
for event in events:
    print(json.dumps(event))
'''


class NeutralEnvTests(unittest.TestCase):
    def setUp(self):
        self._old_key = os.environ.get("ANTHROPIC_API_KEY")
        os.environ["ANTHROPIC_API_KEY"] = "test-secret-key-should-not-appear"
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.input = self.root / "source-with-semantic-label.json"
        self.input.write_text('{"value": 1}\n', encoding="utf-8")
        self.prompt = self.root / "prompt.txt"
        self.prompt.write_text("Read {{INPUT_FILE}} and reply OK.\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()
        if self._old_key is None:
            os.environ.pop("ANTHROPIC_API_KEY", None)
        else:
            os.environ["ANTHROPIC_API_KEY"] = self._old_key

    def _fake_cli(self, mode: str = "ok", extra: str = "") -> Path:
        script = self.root / f"fake-claude-{mode}.py"
        script.write_text(
            FAKE_CLI_TEMPLATE.format(
                mode=mode,
                extra=extra,
                repo=str(neutral_runner.REPO_ROOT),
            ),
            encoding="utf-8",
        )
        script.chmod(script.stat().st_mode | stat.S_IXUSR)
        return script

    def test_run_once_ok_and_neutral_artifacts(self):
        cli = self._fake_cli("ok")
        out = self.root / "out"
        meta = neutral_runner.run_once(
            input_path=self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=out,
            model="fake-model",
            cli_bin=str(cli),
            forbidden_tokens=["source-with-semantic-label", "semantic-label"],
        )
        self.assertTrue(meta["ok"], meta["isolation_errors"])
        self.assertEqual(meta["isolation_errors"], [])
        self.assertEqual(meta["init_event"]["tools"], ["Read"])
        self.assertIn("fake-observed-model", meta["observed_model"]["assistant_messages"])
        self.assertTrue((out / "transcript.session.jsonl").is_file())
        self.assertTrue((out / "stdout.stream.jsonl").is_file())
        self.assertNotIn("source-with-semantic-label", (out / "prompt.txt").read_text())
        rendered = (out / "prompt.txt").read_text()
        neutral_name = meta["neutral_workspace_input_name"]
        self.assertIn(neutral_name, rendered)
        self.assertTrue(neutral_name.startswith("item-"))
        self.assertRegex(meta["neutral_workspace_name"], r"^[0-9a-f]{16}$")
        self.assertFalse(Path("/tmp", meta["neutral_workspace_name"]).exists())

    def test_relative_read_tool_path_resolved_against_workspace(self):
        cli = self._fake_cli("ok")
        # fake CLI already emits absolute path; add a dedicated variant by making
        # the fake script rewrite /tmp workspace to a bare relative filename.
        rel_cli = self.root / "fake-claude-relative.py"
        rel_cli.write_text(
            FAKE_CLI_TEMPLATE.format(
                mode="ok", extra="", repo=str(neutral_runner.REPO_ROOT)
            ).replace("input_path = str(Path(cwd) / input_name)", 'input_path = input_name'),
            encoding="utf-8",
        )
        rel_cli.chmod(rel_cli.stat().st_mode | stat.S_IXUSR)
        meta = neutral_runner.run_once(
            input_path=self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=self.root / "out-relative",
            model="fake-model",
            cli_bin=str(rel_cli),
        )
        self.assertTrue(meta["ok"], meta["isolation_errors"])
        self.assertEqual(meta["tool_uses"][0]["input"]["file_path"], meta["neutral_workspace_input_name"])
        self.assertEqual(meta["outside_tool_reads"], [])

    def test_repo_path_leak_detected(self):
        cli = self._fake_cli("leak")
        meta = neutral_runner.run_once(
            input_path=self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=self.root / "out-leak",
            model="fake-model",
            cli_bin=str(cli),
        )
        self.assertFalse(meta["ok"])
        self.assertIn("repo_path_absent_from_subject_artifacts", meta["isolation_errors"])
        self.assertTrue(meta["leak_scan"]["repo_path_hits"])

    def test_outside_tool_read_flagged(self):
        cli = self._fake_cli("outside")
        meta = neutral_runner.run_once(
            input_path=self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=self.root / "out-outside",
            model="fake-model",
            cli_bin=str(cli),
        )
        self.assertFalse(meta["ok"])
        self.assertIn("tool_uses_only_read_inside_workspace", meta["isolation_errors"])
        self.assertTrue(meta["outside_tool_reads"])

    def test_extra_workspace_file_flagged(self):
        cli = self._fake_cli("extra")
        meta = neutral_runner.run_once(
            input_path=self.input,
            prompt_template_text=self.prompt.read_text(encoding="utf-8"),
            out_dir=self.root / "out-extra",
            model="fake-model",
            cli_bin=str(cli),
        )
        self.assertFalse(meta["ok"])
        self.assertIn("workspace_contains_only_neutral_input", meta["isolation_errors"])
        self.assertEqual(meta["extra_workspace_files"], ["extra.txt"])

    def test_batch_randomized_balanced_and_opaque(self):
        cli = self._fake_cli("ok")
        arm_a = self.root / "inputs" / "treatment_label.json"
        arm_b = self.root / "inputs" / "placebo_label.json"
        arm_a.parent.mkdir()
        arm_a.write_text('{"arm": "a"}\n', encoding="utf-8")
        arm_b.write_text('{"arm": "b"}\n', encoding="utf-8")
        design = self.root / "design.json"
        design.write_text(
            json.dumps(
                {
                    "model": "fake-model",
                    "prompt_template_file": "prompt.txt",
                    "system_prompt_file": str(HERE / "system_prompt.txt"),
                    "repeats": 2,
                    "seed": "test-seed",
                    "arms": [
                        {"label": "treatment_label", "input": "inputs/treatment_label.json"},
                        {"label": "placebo_label", "input": "inputs/placebo_label.json"},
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
        self.assertTrue(manifest["ok"])
        self.assertEqual(manifest["successful_runs"], 4)
        labels = [r["arm"] for r in manifest["runs"]]
        self.assertEqual(labels.count("treatment_label"), 2)
        self.assertEqual(labels.count("placebo_label"), 2)
        for block in (manifest["runs"][:2], manifest["runs"][2:]):
            self.assertEqual({r["arm"] for r in block}, {"treatment_label", "placebo_label"})
        for run in manifest["runs"]:
            self.assertRegex(run["run_id"], r"^[0-9a-f]{16}$")
            run_dir = out / "runs" / run["run_id"]
            self.assertTrue(run_dir.is_dir())
            self.assertNotIn("treatment_label", str(run_dir))
            self.assertNotIn("placebo_label", str(run_dir))
            prompt = (run_dir / "prompt.txt").read_text()
            self.assertNotIn("treatment_label", prompt)
            self.assertNotIn("placebo_label", prompt)


if __name__ == "__main__":
    unittest.main()
