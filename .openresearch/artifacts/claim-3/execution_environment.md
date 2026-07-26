# Execution environment

Fixed inherited command:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

The repository pins Python `3.12.*` plus exact package versions in
`pyproject.toml` and `uv.lock`. The run is submitted through OpenResearch to a
Hugging Face CPU Job with `cpu-upgrade` (official allocation: 8 vCPU, 32 GB
RAM, 50 GB disk). The scientific checker is single-process and estimated to
need one core for under one minute; the remote tier is selected because a
fresh locked environment has uncertain end-to-end runtime. Deterministic
exact arithmetic uses no random seed. The cumulative baseline retains seeds
`1234` and `738`.
