import json
import subprocess
import sys
import tempfile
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

    def test_history_migration_nodes_and_path(self):
        p = run("path", "--to", "N042")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("N040 --derives--> N041", p.stdout)
        self.assertIn("N041 --informs--> N042", p.stdout)
        n = run("node", "--id", "N036")
        self.assertEqual(n.returncode, 0, n.stderr)
        self.assertIn("N032 --derives--> N036", n.stdout)
        self.assertIn("N036 --derives--> N037", n.stdout)
        pos = run("position")
        self.assertIn("N001–N058", pos.stdout)
        self.assertIn("N015/N040/N041 工具未入能力清单", pos.stdout)

    def test_status_semantics_fields(self):
        p = run("node", "--id", "N041")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', p.stdout)
        self.assertIn('"scientific_status": "INCONCLUSIVE"', p.stdout)
        self.assertIn('"status": "completed"', p.stdout)
        p = run("node", "--id", "R_PR001")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('"engineering_status": "PASS"', p.stdout)
        self.assertIn('"scientific_status": "REFUTED"', p.stdout)
        p = run("node", "--id", "N032")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', p.stdout)
        self.assertIn('"scientific_status": "N/A"', p.stdout)

    def test_n009_migration_and_branch(self):
        p = run("path", "--to", "N009")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("C_GOV --informs--> N009", p.stdout)
        b = run("branches")
        self.assertIn("B_OPEN [returned]", b.stdout)
        node = run("node", "--id", "N009")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PASS"', node.stdout)
        self.assertIn('"scientific_status": "N/A"', node.stdout)
        self.assertIn("N009 --returns_to--> C_GOV", node.stdout)

    def test_remaining_history_migration(self):
        p = run("path", "--to", "N001")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("ROOT --expands--> N001", p.stdout)
        p = run("path", "--to", "N017")
        self.assertIn("N016 --derives--> N017", p.stdout)
        p = run("path", "--to", "N034")
        self.assertIn("N033 --derives--> N034", p.stdout)
        p = run("path", "--to", "N035")
        self.assertIn("N034 --derives--> N035", p.stdout)
        node = run("node", "--id", "N017")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn("N017 --returns_to--> C_DEF", node.stdout)
        pos = run("position")
        self.assertIn("N048–N056", pos.stdout)

    def test_recent_history_migration(self):
        p = run("path", "--to", "N043")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("N042 --derives--> N043", p.stdout)
        p = run("path", "--to", "N047")
        self.assertIn("N046 --derives--> N047", p.stdout)
        node = run("node", "--id", "N044")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
        self.assertIn('"scientific_status": "N/A"', node.stdout)

    def test_n048_n050_migration(self):
        p = run("path", "--to", "N050")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("N049 --derives--> N050", p.stdout)
        node = run("node", "--id", "N049")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
        self.assertIn('"scientific_status": "INCONCLUSIVE"', node.stdout)
        node = run("node", "--id", "N050")
        self.assertIn('"scientific_status": "SUPPORTED"', node.stdout)

    def test_n052_data_quality(self):
        raw = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        gaps = raw["meta"]["known_gaps"]
        self.assertEqual(sum("N051 自身" in g for g in gaps), 0)
        self.assertEqual(sum("lifecycle" in g for g in gaps), 2)
        refs = raw["current_position"]["source_refs"]
        self.assertTrue(any("nodes/N050-e6b-strict-open-generation-replication/RESULT.md" in r for r in refs))
        self.assertTrue(any("nodes/N051-recent-n048-n050-network-map-migration/RESULT.md" in r for r in refs))

    def test_n051_n056_migration(self):
        p = run("path", "--to", "N056")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("N050 --derives--> N051", p.stdout)
        self.assertIn("N055 --derives--> N056", p.stdout)
        for nid in ("N051", "N052", "N054"):
            node = run("node", "--id", nid)
            self.assertEqual(node.returncode, 0, node.stderr)
            self.assertIn('"engineering_status": "PASS"', node.stdout)
            self.assertIn('"scientific_status": "N/A"', node.stdout)
        for nid in ("N053", "N055", "N056"):
            node = run("node", "--id", nid)
            self.assertEqual(node.returncode, 0, node.stderr)
            self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
            self.assertIn('"scientific_status": "N/A"', node.stdout)
            self.assertIn('"status": "completed"', node.stdout)
        raw = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        self.assertEqual(raw["meta"]["version"], "1.2")
        bmain = [b for b in raw["branches"] if b["id"] == "B_MAIN"][0]
        for nid in ("N051", "N052", "N053", "N054", "N055", "N056"):
            self.assertIn(nid, bmain["node_refs"])
        refs = raw["current_position"]["source_refs"]
        self.assertTrue(any("nodes/N056-i2-package-revision/RESULT.md" in r for r in refs))
        self.assertTrue(any("nodes/N056-i2-package-revision/REVIEW.md" in r for r in refs))

    def test_n058_network_flowback(self):
        p = run("path", "--to", "N058")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("N015 --informs--> N058", p.stdout)
        node = run("node", "--id", "N058")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
        self.assertIn('"scientific_status": "REFUTED"', node.stdout)
        self.assertIn("Q_GAP04", node.stdout)
        q = run("node", "--id", "Q_GAP04")
        self.assertEqual(q.returncode, 0, q.stderr)
        self.assertIn('"status": "open_partial"', q.stdout)
        pos = run("position")
        self.assertIn("Q_GAP04", pos.stdout)
        raw = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        self.assertEqual(len(raw["nodes"]), 85)
        self.assertEqual(len(raw["edges"]), 115)
        self.assertEqual(len(raw["branches"]), 8)
        self.assertEqual(raw["meta"]["version"], "1.2")
        bmain = [b for b in raw["branches"] if b["id"] == "B_MAIN"][0]
        self.assertIn("N058", bmain["node_refs"])
        self.assertIn("Q_GAP04", bmain["node_refs"])

    def test_n060_network_flowback(self):
        p = run("path", "--to", "N060")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Q_GAP04 --derives--> N060", p.stdout)
        node = run("node", "--id", "N060")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
        self.assertIn('"scientific_status": "SUPPORTED_LIMITED"', node.stdout)
        self.assertIn("Q_GAP04", node.stdout)
        q = run("node", "--id", "Q_GAP04")
        self.assertEqual(q.returncode, 0, q.stderr)
        self.assertIn("N060", q.stdout)
        pos = run("position")
        self.assertIn("N060", pos.stdout)
        raw = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        self.assertEqual(len(raw["nodes"]), 85)
        self.assertEqual(len(raw["edges"]), 115)
        self.assertEqual(raw["meta"]["version"], "1.2")
        bmain = [b for b in raw["branches"] if b["id"] == "B_MAIN"][0]
        self.assertIn("N060", bmain["node_refs"])

    def test_n062_network_flowback(self):
        p = run("path", "--to", "N062")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Q_GAP04 --derives--> N062", p.stdout)
        node = run("node", "--id", "N062")
        self.assertEqual(node.returncode, 0, node.stderr)
        self.assertIn('"engineering_status": "PARTIAL"', node.stdout)
        self.assertIn('"scientific_status": "SUPPORTED_LIMITED"', node.stdout)
        self.assertIn("Q_GAP04", node.stdout)
        q = run("node", "--id", "Q_GAP04")
        self.assertEqual(q.returncode, 0, q.stderr)
        self.assertIn("N062", q.stdout)
        pos = run("position")
        self.assertIn("N062", pos.stdout)
        raw = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        self.assertEqual(len(raw["nodes"]), 85)
        self.assertEqual(len(raw["edges"]), 115)
        self.assertEqual(raw["meta"]["version"], "1.2")
        bmain = [b for b in raw["branches"] if b["id"] == "B_MAIN"][0]
        self.assertIn("N062", bmain["node_refs"])

    def test_validator_strict_checks(self):
        base = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        cases = []
        d = json.loads(json.dumps(base)); d["current_position"]["open_questions"].append("Q_NOSUCH")
        cases.append((d, "current_position.open_questions unknown node"))
        d = json.loads(json.dumps(base)); d["current_position"]["refuted_paths"].append("R_NOSUCH")
        cases.append((d, "current_position.refuted_paths unknown node"))
        d = json.loads(json.dumps(base)); d["edges"][0]["type"] = "bogus_type"
        cases.append((d, "bad edge type"))
        d = json.loads(json.dumps(base)); d["edges"][0].pop("reason")
        cases.append((d, "missing edge reason"))
        d = json.loads(json.dumps(base)); d["branches"][0]["status"] = "bogus_status"
        cases.append((d, "bad branch status"))
        d = json.loads(json.dumps(base)); d["nodes"][0]["kind"] = "wrongkind"
        cases.append((d, "bad node kind"))
        d = json.loads(json.dumps(base)); d["nodes"][0].pop("title")
        cases.append((d, "missing/empty node title"))
        d = json.loads(json.dumps(base)); d["edges"].append(json.loads(json.dumps(d["edges"][0])))
        cases.append((d, "duplicate edge"))
        d = json.loads(json.dumps(base)); d["meta"]["version"] = 999
        cases.append((d, "bad meta.version"))
        with tempfile.TemporaryDirectory() as tmp:
            for i, (data, message) in enumerate(cases):
                path = Path(tmp) / f"strict_{i}.json"
                path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                p = run("--network", str(path), "validate")
                self.assertNotEqual(p.returncode, 0, message)
                self.assertIn(message, p.stderr)

    def test_invalid_status_fields_rejected(self):
        base = json.loads((ROOT / "science" / "network" / "network.json").read_text(encoding="utf-8"))
        cases = [
            ("engineering_status", "BOGUS", "bad engineering_status"),
            ("scientific_status", "BOGUS", "bad scientific_status"),
            ("scope", 123, "bad scope"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for field, value, message in cases:
                data = json.loads(json.dumps(base))
                for node in data["nodes"]:
                    if node["id"] == "N041":
                        node[field] = value
                path = Path(tmp) / f"bad_{field}.json"
                path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                p = run("--network", str(path), "validate")
                self.assertNotEqual(p.returncode, 0)
                self.assertIn(message, p.stderr)

    def test_unknown_capability_fails(self):
        p = run("verify-capabilities", "--id", "NO_SUCH_CAP")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("UNKNOWN capability", p.stdout)

    def test_counterfactual_ablation(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "cf.json"
            gen = subprocess.run(
                [sys.executable, "-B", str(ROOT / "science" / "network" / "make_counterfactual.py"),
                 "--mode", "ablate_pr001", "--output", str(out)],
                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(gen.returncode, 0, gen.stderr)
            v = subprocess.run([sys.executable, "-B", str(QUERY), "--network", str(out), "validate"],
                               cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(v.returncode, 0, v.stderr)
            pos = subprocess.run([sys.executable, "-B", str(QUERY), "--network", str(out), "position"],
                                 cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(pos.returncode, 0, pos.stderr)
            self.assertNotIn("R_PR001", pos.stdout)
            self.assertIn("反事实变体", pos.stdout)


if __name__ == "__main__":
    unittest.main()
