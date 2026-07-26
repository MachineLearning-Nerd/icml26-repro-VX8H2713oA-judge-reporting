#!/usr/bin/env python3
"""Independent aggregate checker for frozen Claim 5 HF results."""

from __future__ import annotations

import json
from math import sqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW = (
    ROOT
    / ".openresearch"
    / "artifacts"
    / "claim-5"
    / "raw_paper_scale_results.json"
)
Z = 1.959963984540054


def pooled_evidence() -> dict[str, object]:
    result = json.loads(RAW.read_text())
    rows = result["rows"]
    assert len(rows) == 42
    assert {row["seed"] for row in rows} == {20260726, 20260727}
    assert sorted({row["theta"] for row in rows}) == [
        round(index * 0.05, 2) for index in range(21)
    ]

    interior = [row for row in rows if 0 < row["theta"] < 1]
    mean_difference = sum(
        row["adaptive_minus_equal"] for row in rows
    ) / len(rows)
    mean_difference_se = sqrt(
        sum(row["difference_se"] ** 2 for row in rows)
    ) / len(rows)
    overall_ci = (
        mean_difference - Z * mean_difference_se,
        mean_difference + Z * mean_difference_se,
    )

    pooled_theta = []
    for theta in sorted({row["theta"] for row in rows}):
        theta_rows = [row for row in rows if row["theta"] == theta]
        assert len(theta_rows) == 2
        difference = sum(
            row["adaptive_minus_equal"] for row in theta_rows
        ) / 2
        difference_se = sqrt(
            sum(row["difference_se"] ** 2 for row in theta_rows)
        ) / 2
        pooled_theta.append(
            {
                "theta": theta,
                "difference": difference,
                "ci_low": difference - Z * difference_se,
                "ci_high": difference + Z * difference_se,
            }
        )

    return {
        "max_abs_naive_bias": max(
            abs(row["naive_bias"]) for row in rows
        ),
        "max_abs_adjusted_bias_all": max(
            abs(row["adjusted_bias"]) for row in rows
        ),
        "max_abs_adjusted_bias_interior": max(
            abs(row["adjusted_bias"]) for row in interior
        ),
        "equal_coverage_range": [
            min(row["equal_coverage"] for row in rows),
            max(row["equal_coverage"] for row in rows),
        ],
        "adaptive_coverage_range": [
            min(row["adaptive_coverage"] for row in rows),
            max(row["adaptive_coverage"] for row in rows),
        ],
        "overall_adaptive_minus_equal": mean_difference,
        "overall_difference_ci": list(overall_ci),
        "overall_relative_reduction": (
            result["summary"]["mean_relative_length_reduction"]
        ),
        "pooled_theta_significantly_longer": [
            row["theta"] for row in pooled_theta if row["ci_low"] > 0
        ],
        "pooled_theta_significantly_shorter": [
            row["theta"] for row in pooled_theta if row["ci_high"] < 0
        ],
        "negative_control_rejections": sum(
            row["adaptive_vs_reversed_ci_high"] < 0 for row in rows
        ),
    }


def validate(evidence: dict[str, object]) -> None:
    assert evidence["max_abs_adjusted_bias_interior"] < 0.01
    assert evidence["max_abs_naive_bias"] > 0.29
    equal_low, equal_high = evidence["equal_coverage_range"]
    adaptive_low, adaptive_high = evidence["adaptive_coverage_range"]
    assert 0.94 < equal_low <= equal_high < 0.98
    assert 0.94 < adaptive_low <= adaptive_high < 0.98
    assert evidence["overall_relative_reduction"] > 0.04
    assert evidence["overall_difference_ci"][1] < 0
    assert evidence["pooled_theta_significantly_longer"] == [0.55, 0.6]
    assert len(evidence["pooled_theta_significantly_shorter"]) == 18
    assert evidence["negative_control_rejections"] == 42


def main() -> int:
    evidence = pooled_evidence()
    validate(evidence)
    print(json.dumps(evidence, indent=2, sort_keys=True))
    print("CLAIM5_INDEPENDENT_CHECK=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
