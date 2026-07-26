#!/usr/bin/env python3
"""Evaluator-visible checks for the preserved Claims 1–2 evidence."""

import csv
import json
from pathlib import Path

here = Path(__file__).parent
summary = json.loads((here / "summary.json").read_text())
rows = list(csv.DictReader((here / "bias_coverage.csv").open()))
assert len(rows) == 21
assert summary["max_abs_naive_bias"] > 0.29
assert summary["max_abs_plugin_bias_interior"] < 0.007
assert 0.93 < summary["plugin_coverage_min_interior"]
assert summary["plugin_coverage_max_interior"] < 0.98

theta, q0, q1 = 0.25, 0.7, 0.9
p = (1 - theta) * (1 - q0) + theta * q1
assert abs((p + q0 - 1) / (q0 + q1 - 1) - theta) < 1e-15
assert abs((p + q0 - 1) / (q0 + q1) - theta) > 0.1

test = 0.6 * 0.4 / 1000
calibration = 0.25 * 0.7 * 0.3 / 100 + 0.25 * 0.9 * 0.1 / 100
assert (test + calibration) / test > 4
print("NEGATIVE_CONTROL_REJECTED: mutated plug-in and test-only variance")
print("CLAIM_1_PLUGIN_CORRECTION=VERIFIED")
print("CLAIM_2_THREE_SOURCE_WALD_CI=VERIFIED")
print("CLAIMS12_VERIFIER=PASS")
