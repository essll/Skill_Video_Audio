from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_parity  # noqa: E402


class TestCheckParity(unittest.TestCase):
    def _write(self, root: Path, rel: str, content: str) -> Path:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def test_valid_en_es_pair_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "docs/guide.md", "# Guide\n")
            self._write(
                root,
                "SKILL.md",
                "---\nname: sample-skill\n---\n\n# Title\n\n## Section\n\nSee [guide](docs/guide.md).\n\n```bash\n# ignored heading\n```\n",
            )
            self._write(
                root,
                "SKILL.es.md",
                "---\nname: sample-skill\n---\n\n# Título\n\n## Sección\n\nVer [guía](docs/guide.md).\n\n```bash\n# comentario ignorado\n```\n",
            )

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertTrue(result["ok"])
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["name_en"], "sample-skill")
        self.assertEqual(result["name_es"], "sample-skill")
        self.assertEqual(result["headings_en"], 2)
        self.assertEqual(result["headings_es"], 2)

    def test_missing_es_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "SKILL.md", "---\nname: sample-skill\n---\n\n# Title\n")

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertFalse(result["ok"])
        self.assertTrue(any("Missing file" in e for e in result["errors"]))

    def test_frontmatter_name_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "SKILL.md", "---\nname: skill-en\n---\n\n# Title\n")
            self._write(root, "SKILL.es.md", "---\nname: skill-es\n---\n\n# Título\n")

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertFalse(result["ok"])
        self.assertTrue(any("Frontmatter `name` mismatch" in e for e in result["errors"]))

    def test_heading_count_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "SKILL.md", "---\nname: sample\n---\n\n# Title\n\n## One\n\n## Two\n")
            self._write(root, "SKILL.es.md", "---\nname: sample\n---\n\n# Título\n\n## Uno\n")

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertFalse(result["ok"])
        self.assertTrue(any("Heading count mismatch" in e for e in result["errors"]))

    def test_heading_level_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "SKILL.md", "---\nname: sample\n---\n\n# Title\n\n## Sub\n")
            self._write(root, "SKILL.es.md", "---\nname: sample\n---\n\n# Título\n\n### Sub\n")

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertFalse(result["ok"])
        self.assertTrue(any("level mismatch" in e for e in result["errors"]))

    def test_broken_relative_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(
                root,
                "SKILL.md",
                "---\nname: sample\n---\n\n# Title\n\nSee [missing](missing/file.md).\n",
            )
            self._write(
                root,
                "SKILL.es.md",
                "---\nname: sample\n---\n\n# Título\n",
            )

            with mock.patch.object(check_parity, "REPO_ROOT", root):
                result = check_parity.validate_pair("root", "SKILL.md", "SKILL.es.md")

        self.assertFalse(result["ok"])
        self.assertEqual(len(result["broken_links"]), 1)
        self.assertTrue(any("Broken relative link" in e for e in result["errors"]))

    def test_main_json_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self._write(root, "SKILL.md", "---\nname: sample\n---\n\n# Title\n")
            self._write(root, "SKILL.es.md", "---\nname: sample\n---\n\n# Título\n")

            buf = io.StringIO()
            with mock.patch.object(check_parity, "REPO_ROOT", root), mock.patch.object(
                check_parity, "PAIRS", [("root", "SKILL.md", "SKILL.es.md")]
            ), redirect_stdout(buf):
                rc = check_parity.main(["--json"])

        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["pairs_checked"], 1)
        self.assertEqual(payload["pairs_passed"], 1)
        self.assertEqual(payload["total_errors"], 0)
        self.assertEqual(len(payload["results"]), 1)


if __name__ == "__main__":
    unittest.main()
