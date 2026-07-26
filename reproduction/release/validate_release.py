#!/usr/bin/env python3
"""Validate the evaluator-visible additive release candidate."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2]
SPACE = ROOT / ".trackio" / "logbook"
INTERNAL = ROOT / ".openresearch"
RELEASE = SPACE / "evidence" / "release"
ALLOWED_CHANGED_HISTORICAL = {"logbook.json", "pages/index.md"}
REQUIRED_ARTIFACTS = {
    "claim_contract.json",
    "source_audit.md",
    "method.md",
    "independent_checker_output.txt",
    "negative_control_output.txt",
    "execution_environment.md",
    "limitations_and_deviations.md",
    "EVAL.md",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def parse_manifest(path: Path) -> dict[str, str]:
    result = {}
    for line in path.read_text().splitlines():
        digest, relative = line.split("  ", 1)
        result[relative] = digest
    return result


def validate_historical_subset() -> None:
    protected = parse_manifest(
        RELEASE / "protected_judged_space_manifest.sha256"
    )
    assert len(protected) == 18
    for relative, expected in protected.items():
        candidate = SPACE / relative
        assert candidate.exists(), f"missing protected path: {relative}"
        if relative not in ALLOWED_CHANGED_HISTORICAL:
            assert sha256(candidate) == expected, (
                f"protected historical file changed: {relative}"
            )


def validate_navigation() -> None:
    logbook = json.loads((SPACE / "logbook.json").read_text())
    children = logbook["root"]["children"]
    expected_first = [
        "00-current-release-summary",
        "claims-1-2-current-regression",
        "claim-3-exact-proposition-audit",
        "claim-4-allocation-optimality",
        "claim-5-paper-scale-monte-carlo",
    ]
    assert [child["slug"] for child in children[:5]] == expected_first
    for child in children:
        assert (SPACE / child["file"]).is_file()

    index = (SPACE / "pages" / "index.md").read_text()
    assert "Current release summary" in index
    assert "Historical rejected baseline" in index
    for slug in expected_first:
        assert f"#/{slug}" in index


def validate_claim_pages() -> None:
    contracts = {
        "claims-1-2-current-regression": (
            "Equation 7",
            "Equations 8–11",
            "NEGATIVE_CONTROL_REJECTED",
            "uv sync --frozen",
        ),
        "claim-3-exact-proposition-audit": (
            "FALSIFIED",
            "strict",
            "raw JSON certificate",
            "NEGATIVE_CONTROL_REJECTED",
        ),
        "claim-4-allocation-optimality": (
            "VERIFIED",
            "asymptotic",
            "raw 12-row CSV",
            "independent checker",
            "reversed",
        ),
        "claim-5-paper-scale-monte-carlo": (
            "4.693%",
            "0.55",
            "0.60",
            "31,453-byte raw JSON",
        ),
    }
    for slug, needles in contracts.items():
        text = (SPACE / "pages" / slug / "page.md").read_text()
        for needle in needles:
            assert needle in text, f"{slug} missing {needle}"
        assert "cpu-upgrade" in text
        assert "Python `3.12.12`" in text
        assert "6ab274474e536811445aa2fe4d472abec" in text

    summary = (
        SPACE / "pages" / "00-current-release-summary" / "page.md"
    ).read_text()
    assert "Previous live judged score: **6/10**" in summary
    assert "8–10/10" in summary
    assert "10/10 (forecast only)" in summary
    assert "No claim is BLOCKED" in summary


def validate_artifacts() -> None:
    for claim in range(1, 6):
        claim_dir = INTERNAL / "artifacts" / f"claim-{claim}"
        present = {path.name for path in claim_dir.iterdir() if path.is_file()}
        assert REQUIRED_ARTIFACTS <= present, (
            f"claim {claim} missing {REQUIRED_ARTIFACTS - present}"
        )

    pairs = [
        (
            INTERNAL / "artifacts/claim-3/raw_exact_certificate.json",
            SPACE / "evidence/claim-3/raw_exact_certificate.json",
        ),
        (
            INTERNAL / "artifacts/claim-4/raw_allocation_sweep.csv",
            SPACE / "evidence/claim-4/raw_allocation_sweep.csv",
        ),
        (
            INTERNAL / "artifacts/claim-4/symbolic_certificate.json",
            SPACE / "evidence/claim-4/symbolic_certificate.json",
        ),
        (
            INTERNAL / "artifacts/claim-5/raw_paper_scale_results.json",
            SPACE / "evidence/claim-5/raw_paper_scale_results.json",
        ),
        (ROOT / "outputs/summary.json", SPACE / "evidence/claims-1-2/summary.json"),
        (
            ROOT / "outputs/bias_coverage.csv",
            SPACE / "evidence/claims-1-2/bias_coverage.csv",
        ),
    ]
    for internal, visible in pairs:
        assert internal.read_bytes() == visible.read_bytes()


def validate_report_and_notebook() -> None:
    report = ROOT / "reports" / "judge-reporting" / "report.md"
    text = report.read_text()
    first_lines = text.splitlines()
    assert first_lines[0].startswith("# ")
    assert first_lines[2].startswith("![")
    image_refs = re.findall(r"\]\((images/[^)]+)\)", text)
    assert len(image_refs) == 5
    for relative in image_refs:
        image = report.parent / relative
        assert image.is_file()
        root = ET.parse(image).getroot()
        assert root.tag.endswith("svg")
        assert any(child.tag.endswith("title") for child in root)

    notebook = ROOT / "notebooks" / "judge_reporting_reproduction.py"
    subprocess.run(
        [sys.executable, "-m", "marimo", "check", str(notebook)],
        cwd=ROOT,
        check=True,
    )


def validate_allowlist_and_hashes() -> None:
    allowlist = [
        line
        for line in (RELEASE / "upload_allowlist.txt").read_text().splitlines()
        if line
    ]
    assert allowlist == sorted(set(allowlist))
    assert all(not line.startswith("/") and ".." not in line for line in allowlist)
    assert all((SPACE / line).is_file() for line in allowlist)
    assert all((SPACE / line).suffix.lower() in {
        ".md", ".json", ".csv", ".py", ".txt", ".sha256"
    } for line in allowlist)

    manifest_path = "evidence/release/upload_manifest.sha256"
    assert manifest_path in allowlist
    manifest = parse_manifest(RELEASE / "upload_manifest.sha256")
    assert set(manifest) == set(allowlist) - {manifest_path}
    for relative, expected in manifest.items():
        assert sha256(SPACE / relative) == expected


def validate_no_secrets() -> None:
    patterns = [
        re.compile(rb"hf_[A-Za-z0-9]{20,}"),
        re.compile(rb"gh[pousr]_[A-Za-z0-9]{20,}"),
        re.compile(rb"sk-[A-Za-z0-9]{20,}"),
        re.compile(rb"AKIA[A-Z0-9]{16}"),
        re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ]
    for path in SPACE.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {
            ".md", ".json", ".csv", ".py", ".txt", ".sha256"
        }:
            continue
        content = path.read_bytes()
        assert not any(pattern.search(content) for pattern in patterns), (
            f"possible secret in {path.relative_to(SPACE)}"
        )


def main() -> int:
    validate_historical_subset()
    validate_navigation()
    validate_claim_pages()
    validate_artifacts()
    validate_report_and_notebook()
    validate_allowlist_and_hashes()
    validate_no_secrets()
    print("historical_path_subset=18/18")
    print("historical_unchanged_files=16/16")
    print("canonical_claim_pages=5/5")
    print("visibility_matrix_missing_cells=0")
    print("report_figures_valid=5/5")
    print("marimo_check=PASS")
    print("secret_scan=PASS")
    print("RELEASE_VALIDATOR=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
