#!/usr/bin/env python3
"""Paper-scale, vectorized reproduction of the v4 Figure 5 Monte Carlo."""

from __future__ import annotations

import json
from math import sqrt

import numpy as np


N = 1000
M = 200
M_PILOT = 10
Q0 = 0.7
Q1 = 0.9
REPLICATIONS = 10_000
THETAS = np.linspace(0.0, 1.0, 21)
SEEDS = (20260726, 20260727)
Z = 1.959963984540054


def allocate_algorithm1(
    p_hat: np.ndarray,
    pilot_q0_success: np.ndarray,
    pilot_q1_success: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized paper Algorithm 1, matching the official implementation."""
    kappa = (
        (M_PILOT - pilot_q0_success + 1)
        / (M_PILOT - pilot_q1_success + 1)
    )
    with np.errstate(divide="ignore", invalid="ignore"):
        m1_star = np.rint(
            M / (1 + (1 / p_hat - 1) * np.sqrt(kappa))
        ).astype(np.int64)
    # Preserve the official implementation's explicit p_hat≈0 branch.
    m1_star = np.where(p_hat < 1e-6, M - M_PILOT, m1_star)
    m1 = np.clip(m1_star, M_PILOT, M - M_PILOT)
    return M - m1, m1


def adjusted_interval(
    p_hat: np.ndarray,
    q0_success: np.ndarray,
    q1_success: np.ndarray,
    m0: np.ndarray | int,
    m1: np.ndarray | int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Equation 6 with add-two adjustment, Equation 8 center shift, and clipping."""
    m0_array = np.asarray(m0)
    m1_array = np.asarray(m1)
    p_tilde = (N * p_hat + Z**2 / 2) / (N + Z**2)
    q0_tilde = (q0_success + 1) / (m0_array + 2)
    q1_tilde = (q1_success + 1) / (m1_array + 2)
    n_tilde = N + Z**2
    m0_tilde = m0_array + 2
    m1_tilde = m1_array + 2
    denominator = q0_tilde + q1_tilde - 1
    theta_tilde = (p_tilde + q0_tilde - 1) / denominator
    dtheta = 2 * Z**2 * (
        -(1 - theta_tilde)
        * q0_tilde
        * (1 - q0_tilde)
        / m0_tilde
        + theta_tilde
        * q1_tilde
        * (1 - q1_tilde)
        / m1_tilde
    )
    variance = (
        p_tilde * (1 - p_tilde) / n_tilde
        + (1 - theta_tilde) ** 2
        * q0_tilde
        * (1 - q0_tilde)
        / m0_tilde
        + theta_tilde**2
        * q1_tilde
        * (1 - q1_tilde)
        / m1_tilde
    ) / denominator**2
    standard_error = np.sqrt(variance)
    lo = np.clip(theta_tilde + dtheta - Z * standard_error, 0, 1)
    hi = np.clip(theta_tilde + dtheta + Z * standard_error, 0, 1)
    return lo, hi, theta_tilde


def point_estimator(
    p_hat: np.ndarray,
    q0_success: np.ndarray,
    q1_success: np.ndarray,
    m0: np.ndarray | int,
    m1: np.ndarray | int,
) -> np.ndarray:
    q0_hat = q0_success / np.asarray(m0)
    q1_hat = q1_success / np.asarray(m1)
    estimate = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1)
    return np.clip(estimate, 0, 1)


def rounded(value: float) -> float:
    return round(float(value), 12)


def simulate_seed(seed: int) -> list[dict[str, float | int]]:
    rng = np.random.default_rng(seed)
    rows: list[dict[str, float | int]] = []
    for theta in THETAS:
        # Match the authors' two-stage true-label then noisy-judge generator.
        true_success = rng.binomial(N, theta, REPLICATIONS)
        judged_false_positive = rng.binomial(
            N - true_success, 1 - Q0
        )
        judged_true_positive = rng.binomial(true_success, Q1)
        p_hat = (judged_false_positive + judged_true_positive) / N

        # Equal split uses an independent calibration sample.
        equal_m0 = equal_m1 = M // 2
        equal_q0_success = rng.binomial(equal_m0, Q0, REPLICATIONS)
        equal_q1_success = rng.binomial(equal_m1, Q1, REPLICATIONS)
        equal_lo, equal_hi, _ = adjusted_interval(
            p_hat,
            equal_q0_success,
            equal_q1_success,
            equal_m0,
            equal_m1,
        )
        equal_length = equal_hi - equal_lo
        adjusted = point_estimator(
            p_hat,
            equal_q0_success,
            equal_q1_success,
            equal_m0,
            equal_m1,
        )

        # Algorithm 1: ten pilot examples per label, add-one/add-two pilot
        # smoothing, paper ratio, nearest-integer allocation, and pilot clamp.
        pilot_q0_success = rng.binomial(M_PILOT, Q0, REPLICATIONS)
        pilot_q1_success = rng.binomial(M_PILOT, Q1, REPLICATIONS)
        adaptive_m0, adaptive_m1 = allocate_algorithm1(
            p_hat, pilot_q0_success, pilot_q1_success
        )
        adaptive_q0_success = pilot_q0_success + rng.binomial(
            adaptive_m0 - M_PILOT, Q0
        )
        adaptive_q1_success = pilot_q1_success + rng.binomial(
            adaptive_m1 - M_PILOT, Q1
        )
        adaptive_lo, adaptive_hi, _ = adjusted_interval(
            p_hat,
            adaptive_q0_success,
            adaptive_q1_success,
            adaptive_m0,
            adaptive_m1,
        )
        adaptive_length = adaptive_hi - adaptive_lo

        # Negative control: reverse m0 and m1 while retaining the same pilot.
        reversed_m0, reversed_m1 = adaptive_m1, adaptive_m0
        reversed_q0_success = pilot_q0_success + rng.binomial(
            reversed_m0 - M_PILOT, Q0
        )
        reversed_q1_success = pilot_q1_success + rng.binomial(
            reversed_m1 - M_PILOT, Q1
        )
        reversed_lo, reversed_hi, _ = adjusted_interval(
            p_hat,
            reversed_q0_success,
            reversed_q1_success,
            reversed_m0,
            reversed_m1,
        )
        reversed_length = reversed_hi - reversed_lo

        difference = adaptive_length - equal_length
        difference_se = difference.std(ddof=1) / sqrt(REPLICATIONS)
        adaptive_vs_reversed = adaptive_length - reversed_length
        reverse_se = adaptive_vs_reversed.std(ddof=1) / sqrt(REPLICATIONS)
        naive_bias = p_hat.mean() - theta
        adjusted_bias = adjusted.mean() - theta

        rows.append(
            {
                "seed": seed,
                "theta": rounded(theta),
                "naive_bias": rounded(naive_bias),
                "adjusted_bias": rounded(adjusted_bias),
                "equal_coverage": rounded(
                    np.mean((equal_lo <= theta) & (theta <= equal_hi))
                ),
                "adaptive_coverage": rounded(
                    np.mean(
                        (adaptive_lo <= theta) & (theta <= adaptive_hi)
                    )
                ),
                "equal_mean_length": rounded(equal_length.mean()),
                "adaptive_mean_length": rounded(adaptive_length.mean()),
                "adaptive_minus_equal": rounded(difference.mean()),
                "difference_se": rounded(difference_se),
                "difference_ci_low": rounded(
                    difference.mean() - Z * difference_se
                ),
                "difference_ci_high": rounded(
                    difference.mean() + Z * difference_se
                ),
                "fraction_adaptive_shorter": rounded(
                    np.mean(adaptive_length < equal_length)
                ),
                "mean_adaptive_m0": rounded(adaptive_m0.mean()),
                "mean_adaptive_m1": rounded(adaptive_m1.mean()),
                "reversed_mean_length": rounded(reversed_length.mean()),
                "adaptive_minus_reversed": rounded(
                    adaptive_vs_reversed.mean()
                ),
                "adaptive_vs_reversed_ci_high": rounded(
                    adaptive_vs_reversed.mean() + Z * reverse_se
                ),
            }
        )
    return rows


def summarize(rows: list[dict[str, float | int]]) -> dict[str, float | int]:
    return {
        "row_count": len(rows),
        "max_abs_naive_bias": rounded(
            max(abs(float(row["naive_bias"])) for row in rows)
        ),
        "max_abs_adjusted_bias": rounded(
            max(abs(float(row["adjusted_bias"])) for row in rows)
        ),
        "min_equal_coverage": rounded(
            min(float(row["equal_coverage"]) for row in rows)
        ),
        "max_equal_coverage": rounded(
            max(float(row["equal_coverage"]) for row in rows)
        ),
        "mean_equal_length": rounded(
            np.mean([float(row["equal_mean_length"]) for row in rows])
        ),
        "mean_adaptive_length": rounded(
            np.mean([float(row["adaptive_mean_length"]) for row in rows])
        ),
        "mean_relative_length_reduction": rounded(
            1
            - np.mean(
                [float(row["adaptive_mean_length"]) for row in rows]
            )
            / np.mean([float(row["equal_mean_length"]) for row in rows])
        ),
        "theta_seed_rows_adaptive_shorter": sum(
            float(row["adaptive_minus_equal"]) < 0 for row in rows
        ),
        "theta_seed_rows_significantly_shorter": sum(
            float(row["difference_ci_high"]) < 0 for row in rows
        ),
        "theta_seed_rows_significantly_longer": sum(
            float(row["difference_ci_low"]) > 0 for row in rows
        ),
        "negative_control_rows_rejected": sum(
            float(row["adaptive_vs_reversed_ci_high"]) < 0 for row in rows
        ),
    }


def generate() -> dict[str, object]:
    rows = []
    for seed in SEEDS:
        rows.extend(simulate_seed(seed))
    return {
        "contract": {
            "paper": "arXiv:2511.21140v4",
            "source_anchor": "Section 6.1 and Figure 5",
            "n": N,
            "m": M,
            "m_pilot_per_label": M_PILOT,
            "q0": Q0,
            "q1": Q1,
            "replications_per_theta_per_seed": REPLICATIONS,
            "theta_grid": [rounded(theta) for theta in THETAS],
            "seeds": list(SEEDS),
            "interval": (
                "Equation 6 add-two adjusted Wald, Equation 8 center shift, "
                "and [0,1] clipping"
            ),
        },
        "summary": summarize(rows),
        "rows": rows,
    }


def main() -> int:
    result = generate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
