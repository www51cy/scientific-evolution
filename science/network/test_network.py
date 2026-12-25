import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUERY = ROOT / "science" / "network" / "query.py"


def run(*args):
    return subprocess.run([sys.executable, "-B", str(QUERY), *args], cwd=ROOT,
                          capture_output=True, text=True)


class ResearchNetworkTests(unittest.TestCase):
    def test_validate(self):
        p = run("validate")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("OK: network valid", p.stdout)

    def test_position(self):
        p = run("position")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("从空白开始，建设一个能够自主、持续实现科学演化的系统", p.stdout)
        self.assertIn("Q_E6B", p.stdout)
        self.assertIn("R_PR001", p.stdout)
        self.assertIn("CAP_CHECKER", p.stdout)

    def test_path_to_pr001(self):
        p = run("path", "--to", "R_PR001")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("ROOT --expands--> Q_DEF", p.stdout)
        self.assertIn("E_PR001 --supports--> R_PR001", p.stdout)

    def test_refuted_and_branches(self):
        p = run("refuted")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("R_PR001 [refuted]", p.stdout)
        self.assertIn("E_N030 [stopped_partial]", p.stdout)
        b = run("branches")
        self.assertIn("B_PROV [returned]", b.stdout)
        self.assertIn("B_PROTO [returned_limited]", b.stdout)
        self.assertIn("B_DOMAIN [not_started]", b.stdout)

    def test_capabilities_and_probe(self):
        p = run("capabilities")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("CAP_CHECKER [verified_available]", p.stdout)
        self.assertIn("CAP_N039 [verified_available]", p.stdout)
        self.assertIn("CAP_N034 [verified_prototype]", p.stdout)
        q = run("verify-capabilities", "--id", "CAP_N026")
        self.assertEqual(q.returncode, 0, q.stdout + q.stderr)
        self.assertIn("PASS CAP_N026", q.stdout)

    def test_node(self):
        p = run("node", "--id", "Q_E6B")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("E6b", p.stdout)
        self.assertIn("INCOMING:", p.stdout)


if __name__ == "__main__":
    unittest.main()
