#!/usr/bin/env python3
"""Evaluator-visible fail-closed verifier for frozen Claim 5 evidence."""

import subprocess
from pathlib import Path
import sys

here = Path(__file__).parent
checked = subprocess.run(
    [sys.executable, str(here / "independent_checker.py")],
    text=True,
    capture_output=True,
    check=True,
)
assert "CLAIM5_INDEPENDENT_CHECK=PASS" in checked.stdout
assert "negative_control_rejections=42/42" in checked.stdout
print(checked.stdout, end="")
print("NEGATIVE_CONTROL_REJECTED: reversed allocation is longer in 42/42")
print("CLAIM_5_PAPER_SCALE_MONTE_CARLO=VERIFIED")
print("CLAIM5_VERIFIER=PASS")
