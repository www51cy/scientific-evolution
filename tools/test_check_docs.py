import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools import check_docs


class CheckDocsTests(unittest.TestCase):
    def test_broken_link_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("[missing](b.md)\n", encoding="utf-8")
            errors = check_docs.check_links(root)
            self.assertTrue(any("broken link" in e for e in errors), errors)

    def test_hash_mismatch_and_valid_ref(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "t"], cwd=root, check=True)
            target = root / "data.txt"
            target.write_text("hello\n", encoding="utf-8")
            subprocess.run(["git", "add", "data.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=root, check=True)
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            sha = hashlib.sha256(target.read_bytes()).hexdigest()
            doc = root / "doc.md"
            doc.write_text(f"`{commit}:data.txt#sha256:{sha}`\n", encoding="utf-8")
            self.assertEqual(check_docs.check_hash_refs(root), [])
            bad_sha = "0" * 64
            doc.write_text(f"`{commit}:data.txt#sha256:{bad_sha}`\n", encoding="utf-8")
            errors = check_docs.check_hash_refs(root)
            self.assertTrue(any("sha256 mismatch" in e for e in errors), errors)

    def test_missing_node_file_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            node = root / "nodes" / "N001-test"
            node.mkdir(parents=True)
            (node / "PREREGISTRATION.md").write_text("pre\n", encoding="utf-8")
            errors = check_docs.check_nodes(root)
            self.assertTrue(any("missing RESULT.md" in e for e in errors), errors)

    def test_status_table_mismatch_and_stale_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            node = root / "nodes" / "N001-test"
            node.mkdir(parents=True)
            (node / "PREREGISTRATION.md").write_text("pre\n", encoding="utf-8")
            (node / "RESULT.md").write_text(
                "- 工程/治理验收：`PASS`（测试）\n", encoding="utf-8"
            )
            (root / "README.md").write_text(
                "| N001 test | doc | `PASS` |\n", encoding="utf-8"
            )
            (root / "CURRENT.md").write_text(
                "| N001 | `PARTIAL`；测试 |\n", encoding="utf-8"
            )
            errors = check_docs.check_status_tables(root)
            self.assertTrue(any("CURRENT.md: N001 status PARTIAL != RESULT verdict PASS" in e for e in errors), errors)
            (root / "CURRENT.md").write_text("| N001 | `PASS`；本轮处理中 |\n", encoding="utf-8")
            errors = check_docs.check_status_tables(root)
            self.assertTrue(any("stale marker" in e for e in errors), errors)

    def test_current_repository_passes(self):
        self.assertEqual(check_docs.collect_errors(check_docs.ROOT), [])


if __name__ == "__main__":
    unittest.main()
