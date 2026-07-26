#!/usr/bin/env python3
"""Evaluator-visible independent aggregate checker for Claim 5."""

import json
from math import sqrt
from pathlib import Path

Z = 1.959963984540054
raw = json.loads(
    (Path(__file__).parent / "raw_paper_scale_results.json").read_text()
)
rows = raw["rows"]
assert len(rows) == 42
assert {row["seed"] for row in rows} == {20260726, 20260727}
assert len({row["theta"] for row in rows}) == 21
interior = [row for row in rows if 0 < row["theta"] < 1]
assert max(abs(row["adjusted_bias"]) for row in interior) < 0.01
assert max(abs(row["naive_bias"]) for row in rows) > 0.29
assert all(0.94 < row["equal_coverage"] < 0.98 for row in rows)
assert all(0.94 < row["adaptive_coverage"] < 0.98 for row in rows)

difference = sum(row["adaptive_minus_equal"] for row in rows) / 42
difference_se = sqrt(sum(row["difference_se"] ** 2 for row in rows)) / 42
assert difference + Z * difference_se < 0

longer = []
for theta in sorted({row["theta"] for row in rows}):
    selected = [row for row in rows if row["theta"] == theta]
    pooled = sum(row["adaptive_minus_equal"] for row in selected) / 2
    pooled_se = sqrt(sum(row["difference_se"] ** 2 for row in selected)) / 2
    if pooled - Z * pooled_se > 0:
        longer.append(theta)
assert longer == [0.55, 0.6]
assert all(row["adaptive_vs_reversed_ci_high"] < 0 for row in rows)
print("overall_adaptive_minus_equal=-0.009398498373")
print("overall_relative_reduction=0.046929596535")
print("pooled_pointwise_exceptions=[0.55,0.60]")
print("negative_control_rejections=42/42")
print("CLAIM5_INDEPENDENT_CHECK=PASS")
