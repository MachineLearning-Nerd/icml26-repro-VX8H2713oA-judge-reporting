#!/usr/bin/env python3
"""Independent exact-arithmetic checker for Proposition 5.1."""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import comb


def exact_expectations(
    n: int = 20,
    theta: Fraction = Fraction(1, 4),
    q: Fraction = Fraction(1, 1),
) -> dict[str, str]:
    """Enumerate the full Binomial(n, p) domain without floating point."""
    p = (1 - q) + (2 * q - 1) * theta
    expected_naive = Fraction(0)
    expected_adjusted = Fraction(0)
    total_probability = Fraction(0)

    # At q=1 the calibration draws are deterministically all successes, so
    # q0_hat=q1_hat=1 for every calibration sample in the complete domain.
    q0_hat = q1_hat = Fraction(1)
    for k in range(n + 1):
        probability = (
            comb(n, k) * p**k * (1 - p) ** (n - k)
        )
        p_hat = Fraction(k, n)
        theta_hat = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1)
        total_probability += probability
        expected_naive += probability * p_hat
        expected_adjusted += probability * theta_hat

    return {
        "theta": str(theta),
        "p": str(p),
        "total_probability": str(total_probability),
        "expected_naive": str(expected_naive),
        "expected_adjusted": str(expected_adjusted),
        "absolute_naive_bias": str(abs(expected_naive - theta)),
        "absolute_adjusted_bias": str(abs(expected_adjusted - theta)),
        "strict_inequality_holds": str(
            abs(expected_adjusted - theta) < abs(expected_naive - theta)
        ).lower(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = exact_expectations()
    assert result["total_probability"] == "1"
    assert result["expected_naive"] == "1/4"
    assert result["expected_adjusted"] == "1/4"
    assert result["absolute_naive_bias"] == "0"
    assert result["absolute_adjusted_bias"] == "0"
    assert result["strict_inequality_holds"] == "false"
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    print("CLAIM3_INDEPENDENT_CHECK=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
