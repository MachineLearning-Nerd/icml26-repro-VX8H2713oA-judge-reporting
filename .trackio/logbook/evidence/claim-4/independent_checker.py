#!/usr/bin/env python3
"""Evaluator-visible independent allocation checker for Proposition 5.2."""

from __future__ import annotations

import csv
from math import sqrt
from pathlib import Path


BUDGET = 200
P_VALUES = (0.2, 0.5, 0.8)
Q_PATH = (
    (0.9, 0.95),
    (0.99, 0.995),
    (0.999, 0.9995),
    (0.9999, 0.99995),
)


def theta_tilde(p: float, q0: float, q1: float) -> float:
    return (p + q0 - 1) / (q0 + q1 - 1)


def exact_ratio(p: float, q0: float, q1: float) -> float:
    theta = theta_tilde(p, q0, q1)
    return (1 - theta) / theta * sqrt(
        q0 * (1 - q0) / (q1 * (1 - q1))
    )


def paper_ratio(p: float, q0: float, q1: float) -> float:
    return (1 / p - 1) * sqrt((1 - q0) / (1 - q1))


def integer_allocation(ratio: float) -> int:
    m0 = round((BUDGET + 4) * ratio / (1 + ratio) - 2)
    return max(1, min(BUDGET - 1, m0))


def width2(m0: int, p: float, q0: float, q1: float) -> float:
    m1 = BUDGET - m0
    theta = theta_tilde(p, q0, q1)
    numerator = (
        (1 - theta) ** 2 * q0 * (1 - q0) / (m0 + 2)
        + theta**2 * q1 * (1 - q1) / (m1 + 2)
    )
    return numerator / (q0 + q1 - 1) ** 2


def exhaustive_optimum(p: float, q0: float, q1: float) -> int:
    return min(
        range(1, BUDGET),
        key=lambda m0: width2(m0, p, q0, q1),
    )


rows = list(
    csv.DictReader(
        (Path(__file__).parent / "raw_allocation_sweep.csv").open()
    )
)
assert len(rows) == 12
recomputed = []
for p in P_VALUES:
    for q0, q1 in Q_PATH:
        exact = exact_ratio(p, q0, q1)
        proposed = paper_ratio(p, q0, q1)
        proposed_m0 = integer_allocation(proposed)
        optimum_m0 = exhaustive_optimum(p, q0, q1)
        reversed_m0 = integer_allocation(1 / proposed)
        optimum = width2(optimum_m0, p, q0, q1)
        recomputed.append(
            {
                "p_tilde": p,
                "q0_tilde": q0,
                "relative_ratio_error": abs(exact / proposed - 1),
                "paper_m0": proposed_m0,
                "exhaustive_optimal_m0": optimum_m0,
                "reversed_width2_inflation": (
                    width2(reversed_m0, p, q0, q1) / optimum
                ),
            }
        )

for expected, observed in zip(rows, recomputed, strict=True):
    assert float(expected["p_tilde"]) == observed["p_tilde"]
    assert float(expected["q0_tilde"]) == observed["q0_tilde"]
    assert abs(
        float(expected["relative_ratio_error"])
        - observed["relative_ratio_error"]
    ) < 1e-11
    assert int(expected["paper_m0"]) == observed["paper_m0"]
    assert (
        int(expected["exhaustive_optimal_m0"])
        == observed["exhaustive_optimal_m0"]
    )

for p in P_VALUES:
    errors = [
        row["relative_ratio_error"]
        for row in recomputed
        if row["p_tilde"] == p
    ]
    assert all(a > b for a, b in zip(errors, errors[1:]))
    assert errors[-1] < 0.001

near_one = [row for row in recomputed if row["q0_tilde"] >= 0.999]
assert len(near_one) == 6
assert all(
    row["paper_m0"] == row["exhaustive_optimal_m0"]
    for row in near_one
)

control = [row for row in recomputed if row["q0_tilde"] == 0.999]
assert len(control) == 3
assert all(row["reversed_width2_inflation"] > 1.1 for row in control)
print("near_one_integer_matches=6/6")
print("NEGATIVE_CONTROL_REJECTED: reversed allocation inflates width")
print("CLAIM4_INDEPENDENT_CHECK=PASS")
