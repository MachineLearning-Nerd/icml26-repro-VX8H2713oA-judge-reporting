#!/usr/bin/env python3
"""Independent allocation calculations for Proposition 5.2."""

from __future__ import annotations

import csv
import io
from math import sqrt


BUDGET = 200
P_VALUES = (0.2, 0.5, 0.8)
Q_PATH = (
    (0.9, 0.95),
    (0.99, 0.995),
    (0.999, 0.9995),
    (0.9999, 0.99995),
)
FIELDS = (
    "p_tilde",
    "q0_tilde",
    "q1_tilde",
    "theta_tilde",
    "exact_ratio",
    "paper_ratio",
    "relative_ratio_error",
    "paper_m0",
    "exhaustive_optimal_m0",
    "paper_width2_inflation",
    "reversed_m0",
    "reversed_width2_inflation",
)


def theta_tilde(p: float, q0: float, q1: float) -> float:
    return (p + q0 - 1) / (q0 + q1 - 1)


def exact_continuous_ratio(p: float, q0: float, q1: float) -> float:
    theta = theta_tilde(p, q0, q1)
    return (1 - theta) / theta * sqrt(
        q0 * (1 - q0) / (q1 * (1 - q1))
    )


def paper_ratio(p: float, q0: float, q1: float) -> float:
    return (1 / p - 1) * sqrt((1 - q0) / (1 - q1))


def integer_allocation(ratio: float, budget: int = BUDGET) -> int:
    # Proposition is expressed using m_tilde_i=m_i+2. Their fixed sum is m+4.
    m0 = round((budget + 4) * ratio / (1 + ratio) - 2)
    return max(1, min(budget - 1, m0))


def width2_objective(
    m0: int, p: float, q0: float, q1: float, budget: int = BUDGET
) -> float:
    """Allocation-dependent squared-width factor in Equation 8."""
    m1 = budget - m0
    theta = theta_tilde(p, q0, q1)
    numerator = (
        (1 - theta) ** 2 * q0 * (1 - q0) / (m0 + 2)
        + theta**2 * q1 * (1 - q1) / (m1 + 2)
    )
    return numerator / (q0 + q1 - 1) ** 2


def exhaustive_optimum(p: float, q0: float, q1: float) -> int:
    return min(
        range(1, BUDGET),
        key=lambda m0: width2_objective(m0, p, q0, q1),
    )


def rows() -> list[dict[str, float | int]]:
    result = []
    for p in P_VALUES:
        for q0, q1 in Q_PATH:
            exact = exact_continuous_ratio(p, q0, q1)
            proposed = paper_ratio(p, q0, q1)
            paper_m0 = integer_allocation(proposed)
            optimal_m0 = exhaustive_optimum(p, q0, q1)
            reversed_m0 = integer_allocation(1 / proposed)
            optimum = width2_objective(optimal_m0, p, q0, q1)
            result.append(
                {
                    "p_tilde": p,
                    "q0_tilde": q0,
                    "q1_tilde": q1,
                    "theta_tilde": theta_tilde(p, q0, q1),
                    "exact_ratio": exact,
                    "paper_ratio": proposed,
                    "relative_ratio_error": abs(exact / proposed - 1),
                    "paper_m0": paper_m0,
                    "exhaustive_optimal_m0": optimal_m0,
                    "paper_width2_inflation": (
                        width2_objective(paper_m0, p, q0, q1) / optimum
                    ),
                    "reversed_m0": reversed_m0,
                    "reversed_width2_inflation": (
                        width2_objective(reversed_m0, p, q0, q1) / optimum
                    ),
                }
            )
    return result


def csv_text() -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    for row in rows():
        writer.writerow(
            {
                key: (
                    f"{value:.12g}" if isinstance(value, float) else value
                )
                for key, value in row.items()
            }
        )
    return buffer.getvalue()


def validate() -> None:
    computed = rows()
    for p in P_VALUES:
        errors = [
            row["relative_ratio_error"]
            for row in computed
            if row["p_tilde"] == p
        ]
        assert all(a > b for a, b in zip(errors, errors[1:]))
        assert errors[-1] < 0.001

    near_one = [
        row for row in computed if row["q0_tilde"] >= 0.999
    ]
    assert len(near_one) == 6
    assert all(
        row["paper_m0"] == row["exhaustive_optimal_m0"]
        for row in near_one
    )

    control = [
        row
        for row in computed
        if row["q0_tilde"] == 0.999
    ]
    assert len(control) == 3
    assert all(row["reversed_width2_inflation"] > 1.1 for row in control)


def main() -> int:
    validate()
    print(csv_text(), end="")
    print("CLAIM4_INDEPENDENT_CHECK=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
