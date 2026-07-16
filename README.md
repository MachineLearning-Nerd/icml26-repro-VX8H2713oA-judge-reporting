# Correctly reporting LLM-as-a-judge evaluations — reproduction

Independent CPU reproduction for OpenReview `VX8H2713oA` / arXiv `2511.21140v4`.
It runs the paper-scale bias study (`n=1000,m=200`, 21 accuracies, 10,000
replications), derives the exact variance region, and independently checks its
ordering with 200,000 replications per point.

```bash
.venv/bin/python reproduction/reproduce.py --output outputs
.venv/bin/python -m pytest -q reproduction/test_reproduction.py
```

