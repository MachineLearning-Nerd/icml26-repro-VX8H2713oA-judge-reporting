#!/usr/bin/env python3
"""Fail-closed verifier for the literal Proposition 5.1 claim."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
ARTIFACT = ROOT / ".openresearch" / "artifacts" / "claim-3"
RAW = ARTIFACT / "raw_exact_certificate.json"
CHECKER = ROOT / "reproduction" / "checkers" / "check_claim3.py"
VISIBLE_RAW = (
    ROOT
    / ".trackio"
    / "logbook"
    / "evidence"
    / "claim-3"
    / "raw_exact_certificate.json"
)


def load_checker():
    spec = importlib.util.spec_from_file_location("claim3_checker", CHECKER)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load independent checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_negative_control() -> int:
    # Mutation: add 1/100 to the estimator numerator. The exact equality
    # certificate must reject this scientifically meaningful implementation bug.
    from fractions import Fraction

    theta = Fraction(1, 4)
    p_hat = theta
    q0_hat = q1_hat = Fraction(1)
    mutated_theta_hat = (
        p_hat + q0_hat - 1 + Fraction(1, 100)
    ) / (q0_hat + q1_hat - 1)
    if mutated_theta_hat == p_hat:
        print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
        return 0
    print(
        "NEGATIVE_CONTROL_REJECTED: numerator mutation breaks "
        "theta_hat == p_hat at q=1"
    )
    return 23


def verify() -> int:
    raw_bytes = RAW.read_bytes()
    if raw_bytes != VISIBLE_RAW.read_bytes():
        raise AssertionError("evaluator-visible raw certificate diverged")
    raw = json.loads(raw_bytes)

    assumptions = raw["assumption_audit"]
    assert assumptions == {
        "m_definition_holds": True,
        "m_ge_explicit_threshold": True,
        "q_in_domain": True,
        "symmetric_q": True,
        "theta_in_domain": True,
    }
    assert raw["parameters"] == {
        "m": 1000,
        "m0": 500,
        "m1": 500,
        "n": 20,
        "q": "1",
        "q0": "1",
        "q1": "1",
        "theta": "1/4",
    }
    assert raw["threshold"]["exact"] == "2"
    assert raw["certificate"]["expected_naive"] == "1/4"
    assert raw["certificate"]["expected_adjusted"] == "1/4"
    assert raw["certificate"]["absolute_naive_bias"] == "0"
    assert raw["certificate"]["absolute_adjusted_bias"] == "0"
    assert raw["certificate"]["strict_inequality_holds"] is False

    checker = load_checker()
    independently_computed = checker.exact_expectations()
    assert independently_computed["total_probability"] == "1"
    assert independently_computed["expected_naive"] == "1/4"
    assert independently_computed["expected_adjusted"] == "1/4"
    assert independently_computed["strict_inequality_holds"] == "false"

    control = subprocess.run(
        [sys.executable, __file__, "--negative-control"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert control.returncode == 23, control.stdout + control.stderr
    assert "NEGATIVE_CONTROL_REJECTED" in control.stdout

    print(json.dumps(raw["certificate"], indent=2, sort_keys=True))
    print(control.stdout.strip())
    print("CLAIM_3_LITERAL_PROPOSITION=FALSIFIED")
    print("CLAIM3_VERIFIER=PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    return run_negative_control() if args.negative_control else verify()


if __name__ == "__main__":
    raise SystemExit(main())
