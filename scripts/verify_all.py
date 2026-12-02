#!/usr/bin/env python3
"""Unified verification entrypoint (BUILD_CMD) for Skill_Video_Audio.

Runs `check_parity.py` and `doctor.py` and reports a combined summary.
Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

SCRIPTS_DIR = Path(__file__).resolve().parent


def run_json_script(script_name: str, extra_args: list[str] | None = None) -> tuple[int, dict[str, Any]]:
    cmd = [sys.executable, str(SCRIPTS_DIR / script_name), "--json"]
    if extra_args:
        cmd.extend(extra_args)
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    payload: dict[str, Any]
    try:
        payload = json.loads(proc.stdout)
    except json.JSONDecodeError:
        payload = {
            "ok": False,
            "error": "Failed to parse JSON output",
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        }
    return proc.returncode, payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run all Skill_Video_Audio checks (parity + doctor)."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit combined JSON report.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Pass --strict to doctor.py (fails if required runtime tools are missing).",
    )
    args = parser.parse_args(argv)

    parity_rc, parity_data = run_json_script("check_parity.py")
    doctor_args = ["--strict"] if args.strict else []
    doctor_rc, doctor_data = run_json_script("doctor.py", doctor_args)

    all_ok = parity_rc == 0 and doctor_rc == 0
    combined = {
        "ok": all_ok,
        "strict": args.strict,
        "checks": {
            "parity": {"exit_code": parity_rc, "ok": parity_rc == 0, "report": parity_data},
            "doctor": {"exit_code": doctor_rc, "ok": doctor_rc == 0, "report": doctor_data},
        },
    }

    if args.json:
        print(json.dumps(combined, indent=2, ensure_ascii=False))
    else:
        print("Skill_Video_Audio Verification Suite (BUILD_CMD)")
        print("=" * 60)
        p_status = "PASS" if parity_rc == 0 else "FAIL"
        d_status = "PASS" if doctor_rc == 0 else "FAIL"
        p_passed = parity_data.get("pairs_passed", "?")
        p_total = parity_data.get("pairs_checked", "?")
        p_errs = parity_data.get("total_errors", "?")
        d_sum = doctor_data.get("summary", {})
        print(f"  [{p_status}] check_parity.py : {p_passed}/{p_total} pairs passed ({p_errs} errors)")
        print(
            f"  [{d_status}] doctor.py       : "
            f"{d_sum.get('tools_available', '?')}/{d_sum.get('tools_total', '?')} tools, "
            f"{d_sum.get('sibling_skills_present', '?')}/{d_sum.get('sibling_skills_total', '?')} sibling skills"
        )
        print()
        print(f"Overall: {'PASS' if all_ok else 'FAIL'}")

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
