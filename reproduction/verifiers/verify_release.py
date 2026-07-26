#!/usr/bin/env python3
"""Run the evaluator-visible release gate inside the fixed cumulative job."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
subprocess.run(
    [sys.executable, "reproduction/release/validate_release.py"],
    cwd=ROOT,
    check=True,
)
print("RELEASE_GATE=PASS")
