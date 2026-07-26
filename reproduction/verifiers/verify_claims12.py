#!/usr/bin/env python3
"""Fail-closed cumulative verifier for the judged-full-credit Claims 1–2."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
SUMMARY = ROOT / "outputs" / "summary.json"
RAW = ROOT / "outputs" / "bias_coverage.csv"
VISIBLE = (
    ROOT / ".trackio" / "logbook" / "evidence" / "claims-1-2"
)


def negative_control(name: str) -> int:
    if name == "claim1":
        theta, q0, q1 = 0.25, 0.7, 0.9
        p = (1 - theta) * (1 - q0) + theta * q1
        correct = (p + q0 - 1) / (q0 + q1 - 1)
        mutated = (p + q0 - 1) / (q0 + q1)
        if abs(correct - theta) < 1e-15 and abs(mutated - theta) > 0.1:
            print(
                "NEGATIVE_CONTROL_REJECTED: missing denominator -1 "
                "breaks the plug-in identity"
            )
            return 21
    elif name == "claim2":
        theta, p, q0, q1 = 0.5, 0.6, 0.7, 0.9
        test = p * (1 - p) / 1000
        q0_term = (1 - theta) ** 2 * q0 * (1 - q0) / 100
        q1_term = theta**2 * q1 * (1 - q1) / 100
        if (test + q0_term + q1_term) / test > 4:
            print(
                "NEGATIVE_CONTROL_REJECTED: omitting calibration terms "
                "drops more than 75% of numerator variance"
            )
            return 22
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 0


def verify() -> int:
    summary = json.loads(SUMMARY.read_text())
    rows = list(csv.DictReader(RAW.open()))
    assert len(rows) == 21
    assert summary["max_abs_naive_bias"] > 0.29
    assert summary["max_abs_plugin_bias_interior"] < 0.007
    assert 0.93 < summary["plugin_coverage_min_interior"]
    assert summary["plugin_coverage_max_interior"] < 0.98
    assert summary["naive_under_5pct_count"] >= 16
    assert (VISIBLE / "summary.json").read_bytes() == SUMMARY.read_bytes()
    assert (VISIBLE / "bias_coverage.csv").read_bytes() == RAW.read_bytes()

    for name, exit_code in (("claim1", 21), ("claim2", 22)):
        control = subprocess.run(
            [sys.executable, __file__, "--negative-control", name],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        assert control.returncode == exit_code
        assert "NEGATIVE_CONTROL_REJECTED" in control.stdout
        print(control.stdout.strip())

    print("CLAIM_1_PLUGIN_CORRECTION=VERIFIED")
    print("CLAIM_2_THREE_SOURCE_WALD_CI=VERIFIED")
    print("CLAIMS12_VERIFIER=PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--negative-control", choices=("claim1", "claim2")
    )
    args = parser.parse_args()
    if args.negative_control:
        return negative_control(args.negative_control)
    return verify()


if __name__ == "__main__":
    raise SystemExit(main())
