# Environment

- Manager: `uv`
- Repository environment: one `.venv`
- Python: `3.12.*`
- Exact dependency resolution: `pyproject.toml` and `uv.lock`
- Formal compute: Hugging Face `cpu-upgrade` (8 vCPU, 32 GB, 50 GB)
- Scientific implementation: single-process CPU; no GPU or LLM API
- Fixed command:
  `uv sync --frozen && .venv/bin/python reproduction/run_all.py`
- Paper PDF SHA-256:
  `6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`
