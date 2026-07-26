#!/usr/bin/env python3
"""Generation-stage verifier for the paper-scale Claim 5 experiment."""

from __future__ import annotations

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from reproduction.experiments.claim5_monte_carlo import generate  # noqa: E402


def main() -> int:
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
    else:
        print("CLAIM5_GENERATION_NODE=true")

    print("CLAIM5_RAW_RESULTS_BEGIN")
    print(encoded.decode(), end="")
    print("CLAIM5_RAW_RESULTS_END")
    print(json.dumps(summary, indent=2, sort_keys=True))
    print("CLAIM5_GENERATION_VERIFIER=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
