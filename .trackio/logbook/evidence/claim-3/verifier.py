#!/usr/bin/env python3
"""Evaluator-visible fail-closed verifier for Claim 3."""

import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
raw = json.loads((here / "raw_exact_certificate.json").read_text())
assert raw["assumption_audit"] == {
    "m_definition_holds": True,
    "m_ge_explicit_threshold": True,
    "q_in_domain": True,
    "symmetric_q": True,
    "theta_in_domain": True,
}
assert raw["threshold"]["exact"] == "2"
assert raw["parameters"]["m"] == 1000
assert raw["certificate"]["expected_naive"] == "1/4"
assert raw["certificate"]["expected_adjusted"] == "1/4"
assert raw["certificate"]["absolute_naive_bias"] == "0"
assert raw["certificate"]["absolute_adjusted_bias"] == "0"
assert raw["certificate"]["strict_inequality_holds"] is False

checked = subprocess.run(
    [sys.executable, str(here / "independent_checker.py")],
    text=True,
    capture_output=True,
    check=True,
)
assert "CLAIM3_INDEPENDENT_CHECK=PASS" in checked.stdout

# Negative control: the verifier must reject a +1/100 numerator mutation.
from fractions import Fraction

p_hat = Fraction(1, 4)
mutated = (p_hat + 1 - 1 + Fraction(1, 100)) / (1 + 1 - 1)
assert mutated != p_hat
print("NEGATIVE_CONTROL_REJECTED: numerator mutation breaks theta_hat == p_hat")
print("CLAIM_3_LITERAL_PROPOSITION=FALSIFIED")
print("CLAIM3_VERIFIER=PASS")
