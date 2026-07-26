# Execution environment

Fixed command: `uv sync --frozen && .venv/bin/python reproduction/run_all.py`.
Python `3.12.*` and exact packages are locked. Formal cumulative runs use HF
`cpu-upgrade`; baseline seed is `1234`.
