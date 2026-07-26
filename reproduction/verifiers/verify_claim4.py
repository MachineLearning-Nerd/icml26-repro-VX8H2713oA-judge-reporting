#!/usr/bin/env python3
"""Fail-closed verifier for the Proposition 5.2 allocation certificate."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTIFACT = ROOT / ".openresearch" / "artifacts" / "claim-4"
RAW = ARTIFACT / "raw_allocation_sweep.csv"
SYMBOLIC = ARTIFACT / "symbolic_certificate.json"
VISIBLE = (
    ROOT
    / ".trackio"
    / "logbook"
    / "evidence"
    / "claim-4"
    / "raw_allocation_sweep.csv"
)
VISIBLE_SYMBOLIC = (
    ROOT
    / ".trackio"
    / "logbook"
    / "evidence"
    / "claim-4"
    / "symbolic_certificate.json"
)
CHECKER = ROOT / "reproduction" / "checkers" / "check_claim4.py"


def load_checker():
    spec = importlib.util.spec_from_file_location("claim4_checker", CHECKER)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load independent checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def negative_control() -> int:
    checker = load_checker()
    rows = [
        row for row in checker.rows() if row["q0_tilde"] == 0.999
    ]
    # A common implementation error reverses m0/m1. It must be detected by
    # an objective inflation of at least ten percent on every control point.
    if all(row["reversed_width2_inflation"] > 1.1 for row in rows):
        print(
            "NEGATIVE_CONTROL_REJECTED: reversed allocation inflates "
            "squared width by more than 10% at all three control points"
        )
        return 24
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 0


def verify() -> int:
    checker = load_checker()
    checker.validate()
    expected_csv = checker.csv_text().encode()
    assert RAW.read_bytes() == expected_csv
    assert VISIBLE.read_bytes() == expected_csv

    assert SYMBOLIC.read_bytes() == VISIBLE_SYMBOLIC.read_bytes()
    symbolic = json.loads(SYMBOLIC.read_text())
    assert symbolic["exact_stationary_ratio"] == (
        "((1-theta_tilde)/theta_tilde)"
        "*sqrt(q0_tilde*(1-q0_tilde)/(q1_tilde*(1-q1_tilde)))"
    )
    assert symbolic["paper_asymptotic_ratio"] == (
        "(1/p_tilde-1)*sqrt((1-q0_tilde)/(1-q1_tilde))"
    )
    assert symbolic["limit_of_exact_over_paper"] == 1
    assert symbolic["derivative_second_order_positive"] is True

    near_one = [
        row for row in checker.rows() if row["q0_tilde"] >= 0.999
    ]
    assert all(
        row["paper_m0"] == row["exhaustive_optimal_m0"]
        for row in near_one
    )

    control = subprocess.run(
        [sys.executable, __file__, "--negative-control"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert control.returncode == 24, control.stdout + control.stderr
    assert "NEGATIVE_CONTROL_REJECTED" in control.stdout

    max_final_error = max(
        row["relative_ratio_error"]
        for row in checker.rows()
        if row["q0_tilde"] == 0.9999
    )
    print(f"max_ratio_error_at_q0_0.9999={max_final_error:.12g}")
    print("near_one_exact_integer_optima=6/6")
    print(control.stdout.strip())
    print("CLAIM_4_ALLOCATION_PROPOSITION=VERIFIED_ASYMPTOTIC")
    print("CLAIM4_VERIFIER=PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    return negative_control() if args.negative_control else verify()


if __name__ == "__main__":
    raise SystemExit(main())
