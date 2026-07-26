#!/usr/bin/env python3
"""Build dependency-free SVG figures from frozen reproduction evidence."""

from __future__ import annotations

import argparse
import csv
from html import escape
import json
from math import log10
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CLAIM5 = (
    ROOT
    / ".openresearch"
    / "artifacts"
    / "claim-5"
    / "raw_paper_scale_results.json"
)
CLAIM4 = (
    ROOT
    / ".openresearch"
    / "artifacts"
    / "claim-4"
    / "raw_allocation_sweep.csv"
)
COLORS = ("#2563eb", "#dc2626", "#059669")


def grouped_claim5() -> list[dict[str, float]]:
    rows = json.loads(CLAIM5.read_text())["rows"]
    result = []
    for theta in sorted({row["theta"] for row in rows}):
        selected = [row for row in rows if row["theta"] == theta]
        result.append(
            {
                "theta": theta,
                **{
                    key: sum(row[key] for row in selected) / len(selected)
                    for key in (
                        "naive_bias",
                        "adjusted_bias",
                        "equal_coverage",
                        "adaptive_coverage",
                        "equal_mean_length",
                        "adaptive_mean_length",
                        "adaptive_minus_equal",
                        "mean_adaptive_m0",
                        "mean_adaptive_m1",
                    )
                },
            }
        )
    return result


def line_chart(
    title: str,
    subtitle: str,
    x_values: list[float],
    series: list[tuple[str, list[float], str]],
    y_min: float,
    y_max: float,
    y_ticks: list[float],
    y_label: str,
    reference: float | None = None,
    annotations: list[tuple[float, float, str]] | None = None,
    x_tick_labels: list[str] | None = None,
) -> str:
    width, height = 920, 520
    left, right, top, bottom = 92, 34, 92, 72
    plot_w, plot_h = width - left - right, height - top - bottom
    x_min, x_max = min(x_values), max(x_values)

    def sx(value: float) -> float:
        return left + (value - x_min) / (x_max - x_min) * plot_w

    def sy(value: float) -> float:
        return top + (y_max - value) / (y_max - y_min) * plot_h

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}" '
        'role="img">',
        f"<title>{escape(title)}</title>",
        "<style>"
        "text{font-family:Inter,system-ui,sans-serif;fill:#172033}"
        ".grid{stroke:#d9e0ea;stroke-width:1}"
        ".axis{stroke:#536174;stroke-width:1.4}"
        ".tick{font-size:13px;fill:#536174}"
        ".legend{font-size:14px;font-weight:600}"
        "</style>",
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{left}" y="34" font-size="24" font-weight="700">'
        f"{escape(title)}</text>",
        f'<text x="{left}" y="59" font-size="14" fill="#536174">'
        f"{escape(subtitle)}</text>",
    ]
    for tick in y_ticks:
        y = sy(tick)
        parts.extend(
            [
                f'<line class="grid" x1="{left}" y1="{y:.2f}" '
                f'x2="{left + plot_w}" y2="{y:.2f}"/>',
                f'<text class="tick" x="{left - 12}" y="{y + 4:.2f}" '
                f'text-anchor="end">{tick:g}</text>',
            ]
        )
    tick_step = 1 if x_tick_labels is not None else 2
    for index in range(0, len(x_values), tick_step):
        x = sx(x_values[index])
        label = (
            x_tick_labels[index]
            if x_tick_labels is not None
            else f"{x_values[index]:g}"
        )
        parts.append(
            f'<text class="tick" x="{x:.2f}" y="{top + plot_h + 25}" '
            f'text-anchor="middle">{escape(label)}</text>'
        )
    parts.extend(
        [
            f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" '
            f'y2="{top + plot_h}"/>',
            f'<line class="axis" x1="{left}" y1="{top + plot_h}" '
            f'x2="{left + plot_w}" y2="{top + plot_h}"/>',
            f'<text x="{left + plot_w / 2}" y="{height - 20}" '
            'font-size="14" text-anchor="middle">true accuracy θ</text>',
            f'<text x="22" y="{top + plot_h / 2}" font-size="14" '
            f'text-anchor="middle" transform="rotate(-90 22 '
            f'{top + plot_h / 2})">{escape(y_label)}</text>',
        ]
    )
    if reference is not None:
        y = sy(reference)
        parts.append(
            f'<line x1="{left}" y1="{y:.2f}" x2="{left + plot_w}" '
            f'y2="{y:.2f}" stroke="#111827" stroke-dasharray="7 6"/>'
        )
    for series_index, (label, values, color) in enumerate(series):
        points = " ".join(
            f"{sx(x):.2f},{sy(y):.2f}" for x, y in zip(x_values, values)
        )
        parts.append(
            f'<polyline points="{points}" fill="none" stroke="{color}" '
            'stroke-width="3" stroke-linejoin="round"/>'
        )
        for x, y in zip(x_values, values):
            parts.append(
                f'<circle cx="{sx(x):.2f}" cy="{sy(y):.2f}" r="3.5" '
                f'fill="{color}"/>'
            )
        legend_x = left + series_index * 245
        parts.extend(
            [
                f'<line x1="{legend_x}" y1="78" x2="{legend_x + 32}" '
                f'y2="78" stroke="{color}" stroke-width="3"/>',
                f'<text class="legend" x="{legend_x + 40}" y="83">'
                f"{escape(label)}</text>",
            ]
        )
    for x, y, label in annotations or []:
        parts.extend(
            [
                f'<circle cx="{sx(x):.2f}" cy="{sy(y):.2f}" r="7" '
                'fill="none" stroke="#7c3aed" stroke-width="2"/>',
                f'<text x="{sx(x) + 9:.2f}" y="{sy(y) - 9:.2f}" '
                'font-size="12" fill="#7c3aed">'
                f"{escape(label)}</text>",
            ]
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def theorem_chart() -> str:
    rows = list(csv.DictReader(CLAIM4.open()))
    q_labels = ["0.9", "0.99", "0.999", "0.9999"]
    x_values = [0, 1, 2, 3]
    series = []
    for color, p in zip(COLORS, ("0.2", "0.5", "0.8")):
        selected = [row for row in rows if row["p_tilde"] == p]
        values = [-log10(float(row["relative_ratio_error"])) for row in selected]
        series.append((f"p̃={p}", values, color))
    return line_chart(
        "Proposition 5.2 converges to the exact optimum",
        "Higher is better: −log10(relative ratio error); 6/6 near-one integer optima matched",
        x_values,
        series,
        0,
        4.5,
        [0, 1, 2, 3, 4],
        "digits of ratio agreement",
        x_tick_labels=q_labels,
    )


def build() -> dict[str, str]:
    rows = grouped_claim5()
    theta = [row["theta"] for row in rows]
    return {
        "01_headline_interval_length.svg": line_chart(
            "Adaptive allocation shortens intervals overall",
            "Two seeds × 10,000 replications per θ; complete-grid mean reduction 4.693%",
            theta,
            [
                (
                    "Equal m₀=m₁=100",
                    [row["equal_mean_length"] for row in rows],
                    COLORS[0],
                ),
                (
                    "Algorithm 1 adaptive",
                    [row["adaptive_mean_length"] for row in rows],
                    COLORS[1],
                ),
            ],
            0.05,
            0.28,
            [0.05, 0.1, 0.15, 0.2, 0.25],
            "mean 95% interval length",
        ),
        "02_bias_correction.svg": line_chart(
            "Bias correction removes the large interior trend",
            "Boundary clipping is retained; adjusted interior max |bias| = 0.009805",
            theta,
            [
                ("Naive p̂ bias", [row["naive_bias"] for row in rows], COLORS[0]),
                (
                    "Adjusted θ̂ bias",
                    [row["adjusted_bias"] for row in rows],
                    COLORS[1],
                ),
            ],
            -0.12,
            0.32,
            [-0.1, 0, 0.1, 0.2, 0.3],
            "estimator bias",
            reference=0,
        ),
        "03_coverage.svg": line_chart(
            "Adjusted intervals stay near nominal coverage",
            "Every θ–seed row lies between 0.9474 and 0.9715",
            theta,
            [
                (
                    "Equal calibration",
                    [row["equal_coverage"] for row in rows],
                    COLORS[0],
                ),
                (
                    "Adaptive calibration",
                    [row["adaptive_coverage"] for row in rows],
                    COLORS[1],
                ),
            ],
            0.93,
            0.98,
            [0.93, 0.94, 0.95, 0.96, 0.97, 0.98],
            "empirical coverage",
            reference=0.95,
        ),
        "04_allocation_and_exceptions.svg": line_chart(
            "Algorithm 1 shifts calibration toward sensitivity",
            "Purple rings mark θ where pooled adaptive intervals are significantly longer",
            theta,
            [
                (
                    "Mean adaptive m₀",
                    [row["mean_adaptive_m0"] for row in rows],
                    COLORS[0],
                ),
                (
                    "Mean adaptive m₁",
                    [row["mean_adaptive_m1"] for row in rows],
                    COLORS[1],
                ),
            ],
            20,
            180,
            [20, 60, 100, 140, 180],
            "allocated calibration examples",
            annotations=[
                (0.55, next(row["mean_adaptive_m0"] for row in rows if row["theta"] == 0.55), "longer"),
                (0.6, next(row["mean_adaptive_m0"] for row in rows if row["theta"] == 0.6), "longer"),
            ],
        ),
        "05_proposition_convergence.svg": theorem_chart(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdout-json", action="store_true")
    args = parser.parse_args()
    figures = build()
    if args.stdout_json:
        print(json.dumps(figures, sort_keys=True))
    else:
        print("\n".join(figures))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
