#!/usr/bin/env python3
"""Generation-stage verifier for the paper-scale Claim 5 experiment."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from reproduction.experiments.claim5_monte_carlo import generate  # noqa: E402


CHECKER = ROOT / "reproduction" / "checkers" / "check_claim5.py"


def load_checker():
    spec = importlib.util.spec_from_file_location("claim5_checker", CHECKER)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load independent checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def negative_control() -> int:
    expected = (
        ROOT
        / ".openresearch"
        / "artifacts"
        / "claim-5"
        / "raw_paper_scale_results.json"
    )
    rows = json.loads(expected.read_text())["rows"]
    if all(row["adaptive_vs_reversed_ci_high"] < 0 for row in rows):
        print(
            "NEGATIVE_CONTROL_REJECTED: reversed allocation is "
            "significantly longer in all 42 theta-seed rows"
        )
        return 25
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 0


def verify() -> int:
    result = generate()
    contract = result["contract"]
    summary = result["summary"]
    rows = result["rows"]
    assert contract["n"] == 1000
    assert contract["m"] == 200
    assert contract["m_pilot_per_label"] == 10
    assert contract["replications_per_theta_per_seed"] == 10_000
    assert contract["q0"] == 0.7 and contract["q1"] == 0.9
    assert len(contract["theta_grid"]) == 21
    assert len(rows) == 42
    assert summary["row_count"] == 42
    assert summary["max_abs_adjusted_bias"] < summary["max_abs_naive_bias"]
    assert 0.85 < summary["min_equal_coverage"] <= 1

    expected = (
        ROOT
        / ".openresearch"
        / "artifacts"
        / "claim-5"
        / "raw_paper_scale_results.json"
    )
    visible = (
        ROOT
        / ".trackio"
        / "logbook"
        / "evidence"
        / "claim-5"
        / "raw_paper_scale_results.json"
    )
    encoded = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    if expected.exists():
        assert expected.read_bytes() == encoded
        assert visible.read_bytes() == encoded
        print("CLAIM5_FROZEN_RAW_MATCH=PASS")
        checker = load_checker()
        evidence = checker.pooled_evidence()
        checker.validate(evidence)
        control = subprocess.run(
            [sys.executable, __file__, "--negative-control"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        assert control.returncode == 25, control.stdout + control.stderr
        assert "NEGATIVE_CONTROL_REJECTED" in control.stdout
        print(json.dumps(evidence, indent=2, sort_keys=True))
        print(control.stdout.strip())
        print("CLAIM_5_PAPER_SCALE_MONTE_CARLO=VERIFIED")
    else:
        print("CLAIM5_GENERATION_NODE=true")

    print("CLAIM5_RAW_RESULTS_BEGIN")
    print(encoded.decode(), end="")
    print("CLAIM5_RAW_RESULTS_END")
    print(json.dumps(summary, indent=2, sort_keys=True))
    print("CLAIM5_GENERATION_VERIFIER=PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    return negative_control() if args.negative_control else verify()


if __name__ == "__main__":
    raise SystemExit(main())
