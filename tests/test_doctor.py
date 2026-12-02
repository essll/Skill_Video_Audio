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

import doctor  # noqa: E402


class TestDoctor(unittest.TestCase):
    def test_check_tool_available(self) -> None:
        fake_proc = mock.Mock(stdout="ffmpeg version 7.0\nbuilt with gcc\n", stderr="")
        with mock.patch("doctor.shutil.which", return_value="/usr/bin/ffmpeg"), mock.patch(
            "doctor.subprocess.run", return_value=fake_proc
        ):
            result = doctor.check_tool({"name": "ffmpeg", "cmd": ["ffmpeg", "-version"], "required": True})

        self.assertTrue(result["available"])
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["path"], "/usr/bin/ffmpeg")
        self.assertEqual(result["version"], "ffmpeg version 7.0")
        self.assertTrue(result["required"])

    def test_check_tool_missing_required_and_optional(self) -> None:
        with mock.patch("doctor.shutil.which", return_value=None):
            req_res = doctor.check_tool({"name": "ffmpeg", "cmd": ["ffmpeg", "-version"], "required": True})
            opt_res = doctor.check_tool({"name": "blender", "cmd": ["blender", "--version"], "required": False})

        self.assertFalse(req_res["available"])
        self.assertEqual(req_res["status"], "missing")
        self.assertIsNone(req_res["path"])
        self.assertIsNone(req_res["version"])

        self.assertFalse(opt_res["available"])
        self.assertEqual(opt_res["status"], "optional")

    def test_check_siblings_with_temp_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "ffmpeg-skill-main").mkdir()
            (root / "blender-skill-main").mkdir()

            results = doctor.check_siblings(root)

        self.assertEqual(len(results), len(doctor.SIBLING_SKILLS))
        by_folder = {item["folder"]: item for item in results}
        self.assertTrue(by_folder["ffmpeg-skill-main"]["present"])
        self.assertEqual(by_folder["ffmpeg-skill-main"]["status"], "ok")
        self.assertTrue(by_folder["blender-skill-main"]["present"])
        self.assertEqual(by_folder["blender-skill-main"]["status"], "ok")

        self.assertFalse(by_folder["hyperframes-skill-main"]["present"])
        self.assertEqual(by_folder["hyperframes-skill-main"]["status"], "optional")
        self.assertIsNone(by_folder["hyperframes-skill-main"]["path"])

    def test_json_output_structure(self) -> None:
        def fake_check_tool(spec: dict) -> dict:
            return {
                "name": spec["name"],
                "required": bool(spec["required"]),
                "status": "ok",
                "available": True,
                "path": f"/mock/{spec['name']}",
                "version": "1.0.0",
            }

        buf = io.StringIO()
        with mock.patch("doctor.check_tool", side_effect=fake_check_tool), mock.patch(
            "doctor.check_siblings", return_value=[]
        ), redirect_stdout(buf):
            rc = doctor.main(["--json"])

        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        for key in (
            "ok",
            "strict",
            "platform",
            "repo_root",
            "workspace_root",
            "summary",
            "env",
            "tools",
            "sibling_skills",
        ):
            self.assertIn(key, payload)

        self.assertTrue(payload["ok"])
        self.assertFalse(payload["strict"])
        self.assertEqual(payload["summary"]["tools_available"], len(doctor.RUNTIME_TOOLS))
        self.assertEqual(payload["summary"]["tools_total"], len(doctor.RUNTIME_TOOLS))
        self.assertEqual(payload["summary"]["missing_required_tools"], [])

    def test_strict_exit_code_when_required_tool_missing(self) -> None:
        def fake_check_tool(spec: dict) -> dict:
            if spec["name"] == "ffmpeg":
                return {
                    "name": "ffmpeg",
                    "required": True,
                    "status": "missing",
                    "available": False,
                    "path": None,
                    "version": None,
                }
            return {
                "name": spec["name"],
                "required": bool(spec["required"]),
                "status": "ok",
                "available": True,
                "path": f"/mock/{spec['name']}",
                "version": "1.0.0",
            }

        buf_strict = io.StringIO()
        with mock.patch("doctor.check_tool", side_effect=fake_check_tool), mock.patch(
            "doctor.check_siblings", return_value=[]
        ), redirect_stdout(buf_strict):
            rc_strict = doctor.main(["--strict", "--json"])

        self.assertEqual(rc_strict, 1)
        payload = json.loads(buf_strict.getvalue())
        self.assertFalse(payload["ok"])
        self.assertTrue(payload["strict"])
        self.assertEqual(payload["summary"]["missing_required_tools"], ["ffmpeg"])

        buf_std = io.StringIO()
        with mock.patch("doctor.check_tool", side_effect=fake_check_tool), mock.patch(
            "doctor.check_siblings", return_value=[]
        ), redirect_stdout(buf_std):
            rc_std = doctor.main(["--json"])

        self.assertEqual(rc_std, 0)
        payload_std = json.loads(buf_std.getvalue())
        self.assertTrue(payload_std["ok"])


if __name__ == "__main__":
    unittest.main()
