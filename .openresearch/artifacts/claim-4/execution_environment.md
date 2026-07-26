# Execution environment

Fixed inherited command:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Python `3.12.*` and all dependencies are locked by `pyproject.toml` and
`uv.lock`. The planned formal run uses Hugging Face `cpu-upgrade` (official
allocation 8 vCPU, 32 GB RAM, 50 GB disk). The scientific computation is
single-process, estimated below one core-minute; remote execution is selected
because fresh locked setup has uncertain total runtime. This deterministic
derivation and exhaustive sweep uses no random seed; cumulative regressions
retain seeds `1234` and `738`.
