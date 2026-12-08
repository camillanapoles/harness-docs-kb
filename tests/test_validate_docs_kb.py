"""Fixture-only regression tests for the read-only corpus validator."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_docs_kb.py"


class ValidateDocsKbTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "a.md").write_text("# A\n", encoding="utf-8")
        self.nodes = [{"path": "a.md", "chars_text": 12}]
        self.edges: list[dict[str, str]] = []
        self.write_fixture()

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write_fixture(self) -> None:
        isolated = sum(
            1
            for node in self.nodes
            if not any(
                edge.get("source") == node.get("path")
                or edge.get("target") == node.get("path")
                for edge in self.edges
            )
        )
        graph = {
            "nodes": self.nodes,
            "edges": self.edges,
            "summary": {
                "nodes": len(self.nodes),
                "edges": len(self.edges),
                "isolated_nodes": isolated,
            },
        }
        (self.root / "graph.json").write_text(
            json.dumps(graph), encoding="utf-8"
        )
        (self.root / "INDEX.md").write_text(
            "# Index\n\n- [A](docs/a.md)\n", encoding="utf-8"
        )

    def run_validator(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.root)],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_valid_graph_index_and_source_set_pass(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pages=1 nodes=1 edges=0 index_paths=1", result.stdout)
        self.assertIn("Validation passed.", result.stdout)

    def test_duplicate_graph_node_fails(self) -> None:
        self.nodes.append({"path": "a.md", "chars_text": 12})
        self.write_fixture()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate graph node path: a.md", result.stderr)

    def test_graph_node_without_source_fails(self) -> None:
        self.nodes.append({"path": "missing.md", "chars_text": 0})
        self.write_fixture()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("graph node has no docs source: docs/missing.md", result.stderr)

    def test_source_without_graph_node_fails(self) -> None:
        (self.root / "docs" / "extra.md").write_text("# Extra\n", encoding="utf-8")
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("docs source has no graph node: docs/extra.md", result.stderr)

    def test_dangling_edge_endpoint_fails(self) -> None:
        self.edges = [{"source": "a.md", "target": "missing.md"}]
        self.write_fixture()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("dangling graph edge target: missing.md", result.stderr)

    def test_index_path_without_source_fails(self) -> None:
        (self.root / "INDEX.md").write_text(
            "- [Missing](docs/missing.md)\n", encoding="utf-8"
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("INDEX.md path has no source file: docs/missing.md", result.stderr)

    def test_graph_summary_count_mismatch_fails(self) -> None:
        graph = json.loads((self.root / "graph.json").read_text(encoding="utf-8"))
        graph["summary"]["nodes"] += 1
        (self.root / "graph.json").write_text(json.dumps(graph), encoding="utf-8")
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("summary.nodes is 2, observed 1", result.stderr)

    def test_zero_text_and_isolated_node_are_metrics_not_errors(self) -> None:
        self.nodes[0]["chars_text"] = 0
        self.write_fixture()
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("chars_text_zero=1 isolated_nodes=1", result.stdout)


if __name__ == "__main__":
    unittest.main()
