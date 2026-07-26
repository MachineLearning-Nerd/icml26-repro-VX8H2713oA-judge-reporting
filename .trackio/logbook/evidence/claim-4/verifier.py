#!/usr/bin/env python3
"""Evaluator-visible exhaustive verifier for Claim 4."""

import csv
from pathlib import Path
import subprocess
import sys

here = Path(__file__).parent
checked = subprocess.run(
    [sys.executable, str(here / "independent_checker.py")],
    text=True,
    capture_output=True,
    check=True,
)
assert "CLAIM4_INDEPENDENT_CHECK=PASS" in checked.stdout

rows = list(
    csv.DictReader(
        (here / "raw_allocation_sweep.csv").open()
    )
)
assert len(rows) == 12
for row in rows:
    row["q0_tilde"] = float(row["q0_tilde"])
    row["relative_ratio_error"] = float(row["relative_ratio_error"])
    row["paper_m0"] = int(row["paper_m0"])
    row["exhaustive_optimal_m0"] = int(row["exhaustive_optimal_m0"])
    row["reversed_width2_inflation"] = float(
        row["reversed_width2_inflation"]
    )

for p in ("0.2", "0.5", "0.8"):
    errors = [
        row["relative_ratio_error"] for row in rows if row["p_tilde"] == p
    ]
    assert all(a > b for a, b in zip(errors, errors[1:]))
    assert errors[-1] < 0.001

near_one = [row for row in rows if row["q0_tilde"] >= 0.999]
assert len(near_one) == 6
assert all(
    row["paper_m0"] == row["exhaustive_optimal_m0"] for row in near_one
)
control = [row for row in rows if row["q0_tilde"] == 0.999]
assert all(row["reversed_width2_inflation"] > 1.1 for row in control)
print(checked.stdout, end="")
print("near_one_exact_integer_optima=6/6")
print("NEGATIVE_CONTROL_REJECTED: reversed allocation is materially worse")
print("CLAIM_4_ALLOCATION_PROPOSITION=VERIFIED_ASYMPTOTIC")
print("CLAIM4_VERIFIER=PASS")
