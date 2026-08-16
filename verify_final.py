#!/usr/bin/env python3
"""Fail-closed check for the final repository surface."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CANONICAL_NAME = "MachineLearning-Nerd"
CANONICAL_EMAIL = "MachineLearning-Nerd@users.noreply.github.com"
REMOTE_MARKER = "MachineLearning-Nerd/icml26-llm-judge-reporting"
REQUIRED_FILES = {
    "README.md",
    "STATUS.md",
    "CLAIM_EVIDENCE.md",
    "BRANCH_AUDIT.md",
    "SOURCE_MANIFEST.md",
    "CITATION.cff",
    "EVIDENCE_MANIFEST.json",
    "verify_final.py",
    "paper.pdf",
}
EXPECTED_BRANCHES = {
    "main",
    "baseline/judged-6-of-10",
    "audit/claim-3-falsification",
    "audit/claim-4-optimality",
    "experiment/claim-5-paper-scale",
    "audit/claim-5-frozen-evidence",
    "release/evaluator-visible",
}
EXPECTED_VERDICTS = {
    "1": ("VERIFIED", "VERIFIED_SCOPED"),
    "2": ("VERIFIED", "VERIFIED_SCOPED"),
    "3": ("FALSIFIED", "FALSIFIED_AS_WRITTEN"),
    "4": ("VERIFIED", "VERIFIED_ASYMPTOTIC"),
    "5": ("VERIFIED", "VERIFIED_SCOPED_AGGREGATE"),
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check_files() -> None:
    missing = sorted(name for name in REQUIRED_FILES if not (ROOT / name).is_file())
    if missing:
        fail(f"missing required files: {', '.join(missing)}")


def check_manifest() -> None:
    manifest = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())
    if manifest.get("overall_status") != "VERIFIED_SCOPED_WITH_FALSIFIED_CLAIM":
        fail("unexpected overall evidence status")
    if manifest.get("repository") != REMOTE_MARKER:
        fail("manifest repository does not name the final repository")

    claims = {claim["id"]: claim for claim in manifest.get("claims", [])}
    if set(claims) != {"C1", "C2", "C3", "C4", "C5"}:
        fail("manifest does not contain exactly C1-C5")
    for number, (terminal, scoped) in EXPECTED_VERDICTS.items():
        claim = claims[f"C{number}"]
        if claim.get("terminal_verdict") != terminal:
            fail(f"C{number} terminal verdict mismatch")
        if claim.get("collection_status") != scoped:
            fail(f"C{number} scoped status mismatch")
        for evidence in claim.get("evidence", []):
            if not (ROOT / evidence).is_file():
                fail(f"C{number} references missing evidence {evidence}")


def check_contracts() -> None:
    expected = {f"claim-{number}": verdict for number, (verdict, _) in EXPECTED_VERDICTS.items()}
    for directory, verdict in expected.items():
        contract = json.loads(
            (ROOT / ".openresearch" / "artifacts" / directory / "claim_contract.json").read_text()
        )
        if contract.get("verdict") != verdict:
            fail(f"{directory} contract verdict mismatch")

    certificate = json.loads(
        (ROOT / ".openresearch/artifacts/claim-3/raw_exact_certificate.json").read_text()
    )
    if certificate["certificate"]["strict_inequality_holds"] is not False:
        fail("Claim 3 certificate does not falsify strict inequality")
    if certificate["parameters"]["q"] != "1":
        fail("Claim 3 certificate is not the q=1 endpoint")

    symbolic = json.loads(
        (ROOT / ".openresearch/artifacts/claim-4/symbolic_certificate.json").read_text()
    )
    if symbolic.get("limit_of_exact_over_paper") != "1":
        fail("Claim 4 symbolic limit is missing")

    claim5 = json.loads(
        (ROOT / ".openresearch/artifacts/claim-5/raw_paper_scale_results.json").read_text()
    )
    contract = claim5.get("contract", {})
    if contract.get("n") != 1000 or contract.get("m") != 200:
        fail("Claim 5 is not pinned to the paper-scale n=1000,m=200 setting")
    if len(contract.get("theta_grid", [])) != 21:
        fail("Claim 5 theta grid is incomplete")


def check_current_docs() -> None:
    current = [
        "README.md",
        "STATUS.md",
        "claims.md",
        "CLAIM_EVIDENCE.md",
        "SOURCE_MANIFEST.md",
        "reports/judge-reporting/report.md",
        "notebooks/judge_reporting_reproduction.py",
    ]
    text = "\n".join((ROOT / path).read_text() for path in current)
    for stale in (
        "icml26-repro-VX8H2713oA-judge-reporting",
        "github.com/MachineLearning-Nerd/icml26-repro-",
        "orx/",
    ):
        if stale in text:
            fail(f"stale current documentation marker: {stale}")
    branch_audit = (ROOT / "BRANCH_AUDIT.md").read_text()
    for old_branch in (
        "orx/frozen-judged-baseline",
        "orx/claim-3-exact-proposition-audit",
        "orx/claim-4-allocation-optimality-certificate",
        "orx/claim-5-paper-scale-adaptive-monte-carlo",
        "orx/claim-5-frozen-evidence-and-independent-checker",
        "orx/evaluator-visible-release-candidate",
    ):
        if old_branch not in branch_audit:
            fail(f"branch audit omitted historical mapping: {old_branch}")
    if "Thank you to" not in (ROOT / "README.md").read_text():
        fail("README lacks author thank-you note")


def check_branches() -> None:
    refs = git(
        "for-each-ref",
        "--format=%(refname)",
        "refs/heads",
        "refs/remotes/origin",
    ).splitlines()
    names = set()
    for ref in refs:
        if ref.startswith("refs/heads/"):
            names.add(ref.removeprefix("refs/heads/"))
        elif ref.startswith("refs/remotes/origin/"):
            names.add(ref.removeprefix("refs/remotes/origin/"))
    names.discard("HEAD")
    if names != EXPECTED_BRANCHES:
        fail(f"final branch set mismatch: {sorted(names)}")
    if git("branch", "--show-current") not in {"", "main"}:
        fail("verifier must run on main or a detached HEAD")


def check_history() -> None:
    records = git(
        "log",
        "--all",
        "--format=%an%x09%ae%x09%cn%x09%ce%x0a%B%x00",
    )
    for record in records.split("\x00"):
        record = record.lstrip("\n")
        if not record.strip():
            continue
        header, _, message = record.partition("\n")
        fields = header.split("\t")
        if len(fields) != 4:
            fail(f"malformed commit record: {header}")
        if tuple(fields) != (CANONICAL_NAME, CANONICAL_EMAIL, CANONICAL_NAME, CANONICAL_EMAIL):
            fail(f"non-canonical commit identity: {header}")
        if "co-authored-by:" in message.lower():
            fail("co-author trailer remains in commit history")


def check_remote() -> None:
    remote = git("remote", "get-url", "origin")
    if REMOTE_MARKER not in remote:
        fail(f"origin still points to {remote}")

    citation = (ROOT / "CITATION.cff").read_text()
    if REMOTE_MARKER not in citation or "arXiv preprint arXiv:2511.21140" not in citation:
        fail("CITATION.cff is not aligned with the final repository and paper")


def main() -> None:
    check_files()
    check_manifest()
    check_contracts()
    check_current_docs()
    check_branches()
    check_history()
    check_remote()
    print("PASS: final docs, evidence, branches, remote, and attribution are consistent")


if __name__ == "__main__":
    main()
