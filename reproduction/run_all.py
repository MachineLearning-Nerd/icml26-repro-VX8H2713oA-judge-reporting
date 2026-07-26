#!/usr/bin/env python3
"""Fixed cumulative entrypoint for every experiment node."""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[1]
FIXED_COMMAND = "uv sync --frozen && .venv/bin/python reproduction/run_all.py"
BASELINE_COMMANDS = [
    [sys.executable, "reproduction/reproduce.py", "--output", "outputs"],
    [sys.executable, "-m", "pytest", "-q", "reproduction/test_reproduction.py"],
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> int:
    started = time.perf_counter()
    logical_cpus = os.cpu_count()
    affinity_cpus = None
    if hasattr(os, "sched_getaffinity"):
        affinity_cpus = len(os.sched_getaffinity(0))
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
    metadata = {
        "fixed_command": FIXED_COMMAND,
        "git_sha": commit,
        "paper": "arXiv:2511.21140v4",
        "paper_pdf_sha256": (
            "6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c"
        ),
        "estimated_required_cores": 1,
        "selected_compute": "Hugging Face CPU Job",
        "selected_flavor": "cpu-upgrade",
        "actual_logical_cpus_visible": logical_cpus,
        "actual_affinity_cpus_visible": affinity_cpus,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "packages": {
            name: importlib.metadata.version(name)
            for name in ("numpy", "pandas", "matplotlib", "scipy", "pytest")
        },
        "seeds": [1234, 738],
    }
    print("RUN_METADATA_BEGIN")
    print(json.dumps(metadata, indent=2, sort_keys=True))
    print("RUN_METADATA_END", flush=True)

    for command in BASELINE_COMMANDS:
        run(command)

    verifiers = sorted((ROOT / "reproduction" / "verifiers").glob("verify_*.py"))
    for verifier in verifiers:
        run([sys.executable, str(verifier.relative_to(ROOT))])

    evidence_files = sorted(
        path
        for path in (ROOT / ".openresearch" / "artifacts").glob("**/*")
        if path.is_file()
    )
    manifest = {
        str(path.relative_to(ROOT)): sha256(path) for path in evidence_files
    }
    elapsed = time.perf_counter() - started
    print("EVIDENCE_MANIFEST_BEGIN")
    print(json.dumps(manifest, indent=2, sort_keys=True))
    print("EVIDENCE_MANIFEST_END")
    print(f"runtime_seconds={elapsed:.3f}")
    print("CUMULATIVE_VERDICT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
