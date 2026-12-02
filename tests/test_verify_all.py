from __future__ import annotations

import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import verify_all  # noqa: E402


class TestVerifyAll(unittest.TestCase):
    def test_combined_runner_human_output_pass(self) -> None:
        parity_report = {"ok": True, "pairs_checked": 5, "pairs_passed": 5, "total_errors": 0}
        doctor_report = {
            "ok": True,
            "summary": {
                "tools_available": 6,
                "tools_total": 9,
                "sibling_skills_present": 23,
                "sibling_skills_total": 23,
            },
        }

        buf = io.StringIO()
        with mock.patch(
            "verify_all.run_json_script",
            side_effect=[(0, parity_report), (0, doctor_report)],
        ), redirect_stdout(buf):
            rc = verify_all.main([])

        out = buf.getvalue()
        self.assertEqual(rc, 0)
        self.assertIn("[PASS] check_parity.py", out)
        self.assertIn("[PASS] doctor.py", out)
        self.assertIn("Overall: PASS", out)

    def test_combined_runner_json_output(self) -> None:
        parity_report = {"ok": True, "pairs_checked": 5, "pairs_passed": 5, "total_errors": 0}
        doctor_report = {"ok": True, "summary": {"tools_available": 9, "tools_total": 9}}

        buf = io.StringIO()
        with mock.patch(
            "verify_all.run_json_script",
            side_effect=[(0, parity_report), (0, doctor_report)],
        ), redirect_stdout(buf):
            rc = verify_all.main(["--json"])

        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertTrue(payload["ok"])
        self.assertFalse(payload["strict"])
        self.assertTrue(payload["checks"]["parity"]["ok"])
        self.assertTrue(payload["checks"]["doctor"]["ok"])
        self.assertEqual(payload["checks"]["parity"]["exit_code"], 0)
        self.assertEqual(payload["checks"]["doctor"]["exit_code"], 0)

    def test_nonzero_exit_when_subcheck_fails(self) -> None:
        parity_report = {"ok": False, "pairs_checked": 5, "pairs_passed": 4, "total_errors": 1}
        doctor_report = {"ok": True, "summary": {"tools_available": 9, "tools_total": 9}}

        buf = io.StringIO()
        with mock.patch(
            "verify_all.run_json_script",
            side_effect=[(1, parity_report), (0, doctor_report)],
        ), redirect_stdout(buf):
            rc = verify_all.main(["--json"])

        self.assertEqual(rc, 1)
        payload = json.loads(buf.getvalue())
        self.assertFalse(payload["ok"])
        self.assertFalse(payload["checks"]["parity"]["ok"])
        self.assertTrue(payload["checks"]["doctor"]["ok"])

    def test_strict_flag_forwarded_to_doctor(self) -> None:
        calls: list[tuple[str, list[str] | None]] = []

        def fake_run(script_name: str, extra_args: list[str] | None = None):
            calls.append((script_name, extra_args))
            return (0, {"ok": True})

        buf = io.StringIO()
        with mock.patch("verify_all.run_json_script", side_effect=fake_run), redirect_stdout(buf):
            rc = verify_all.main(["--strict", "--json"])

        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertTrue(payload["strict"])
        self.assertEqual(calls, [("check_parity.py", None), ("doctor.py", ["--strict"])])


if __name__ == "__main__":
    unittest.main()
