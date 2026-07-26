# Execution environment and run record

Fixed inherited command:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Generation run:

- OpenResearch run: `00c00a8c-33ee-410a-80f7-cf04f7b947e7`
- Git SHA: `e98a83994d7360c44cb7611c73aec999781d7425`
- Hugging Face flavor: `cpu-upgrade`
- official allocation: 8 vCPU, 32 GB RAM, 50 GB disk
- estimated scientific need: one core; runtime uncertain before launch
- container-visible host CPU count/affinity: 64/64
- cumulative runner runtime: 8.048 seconds
- conservative billing: one minute, approximately USD 0.0005

Python is pinned to `3.12.*`; exact packages are locked in `uv.lock`. The
formal seeds are `20260726,20260727`; cumulative older checks use `1234,738`.
