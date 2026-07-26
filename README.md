# How to Correctly Report LLM-as-a-Judge Evaluations — reproduction

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/blob/main/notebooks/judge_reporting_reproduction.py)

This CPU-only campaign reproduces the five judged claims from
[arXiv:2511.21140v4](https://arxiv.org/abs/2511.21140). It preserves the
previously judged 6/10 evidence, replaces the two weak/missing checks, and
adds a paper-scale adaptive-allocation experiment. These are evidence verdicts,
not a new live judge score.

The headline result is that Algorithm 1 reduced complete-grid mean 95%
interval length from **0.200268 to 0.190870** (**4.693%**) at the paper's
`n=1000,m=200,q0=.7,q1=.9`, 21 theta values, and 10,000 replications under
each of two seeds. Its paired mean difference was `-0.0093985`, 95% Monte
Carlo CI `[-0.0095385,-0.0092585]`. It was not pointwise dominant:
adaptive intervals were significantly longer at pooled `theta=.55,.60`.

| Claim | Assessment | Paper / observed evidence |
| --- | --- | --- |
| 1 — plug-in estimator | **VERIFIED** | Equation 7; naive max bias 0.300126 versus adjusted interior max 0.005843 |
| 2 — three-source CI | **VERIFIED** | Equation 8; adjusted interior coverage 0.9363–0.9617 |
| 3 — strict bias theorem | **FALSIFIED** | paper permits `q=1`; then `theta_hat=p_hat` exactly, so both biases are zero rather than strictly ordered |
| 4 — optimal ratio | **VERIFIED** | exact minimizer converges to paper ratio; 6/6 near-one rounded allocations match exhaustive integer search |
| 5 — adaptive simulation | **VERIFIED** | 4.693% shorter on the complete grid; coverage 0.9474–0.9715; pointwise exceptions disclosed |

Read the [illustrated technical report](reports/judge-reporting/report.md) or
the [self-contained marimo tutorial](notebooks/judge_reporting_reproduction.py).
The notebook embeds the result and offers bounded interaction; it never asks
readers to rerun the formal 840,000-replication campaign.

## Experiment log

The run command below is copied verbatim from each `orx exp status`.

| Branch / experiment | Purpose or change | Exact run command | Assessment / outcome | Compute |
| --- | --- | --- | --- | --- |
| `main` | Public landing page and release mirror | Not run as an experiment (publication surface) | Presentation only | none |
| [`orx/frozen-judged-baseline`](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/tree/orx/frozen-judged-baseline) | Freeze 6/10 baseline and locked environment | `uv sync --frozen && .venv/bin/python reproduction/run_all.py` | Claims 1–2 regressions pass, 8/8 tests | HF `cpu-upgrade`, 27 s wall |
| [`orx/claim-3-exact-proposition-audit`](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/tree/orx/claim-3-exact-proposition-audit) | Exact assumption-satisfying counterexample | `uv sync --frozen && .venv/bin/python reproduction/run_all.py` | Claim 3 FALSIFIED; cumulative PASS | HF `cpu-upgrade`, 6.452 s runner |
| [`orx/claim-4-allocation-optimality-certificate`](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/tree/orx/claim-4-allocation-optimality-certificate) | Symbolic limit plus exhaustive allocation search | `uv sync --frozen && .venv/bin/python reproduction/run_all.py` | Claim 4 VERIFIED; 6/6 integer matches | HF `cpu-upgrade`, 6.493 s runner |
| [`orx/claim-5-frozen-evidence-and-independent-checker`](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/tree/orx/claim-5-frozen-evidence-and-independent-checker) | Freeze and byte-match two paper-scale seeds | `uv sync --frozen && .venv/bin/python reproduction/run_all.py` | Claim 5 VERIFIED with θ=.55,.60 exceptions | HF `cpu-upgrade`, 8.969 s runner |
| [`orx/evaluator-visible-release-candidate`](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/tree/orx/evaluator-visible-release-candidate) | Report, notebook, Space candidate, and release gates | `uv sync --frozen && .venv/bin/python reproduction/run_all.py` | Pending final release-gate run | HF `cpu-upgrade` |

## Reproduce

The fixed command for every formal node is:

```bash
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Python `3.12.*` and every dependency are pinned in `uv.lock`. All formal CPU
runs used Hugging Face `cpu-upgrade` (8 vCPU/32 GB/50 GB); the code is
single-process and estimated to need one scientific core. No GPU or LLM API
call is used.

For the tutorial locally:

```bash
uv sync --frozen
.venv/bin/marimo edit notebooks/judge_reporting_reproduction.py
.venv/bin/marimo run notebooks/judge_reporting_reproduction.py
```

## Historical baseline

The repository started at validated SHA
`64c5d1e7cf9e56b771aee164419920b564cfa980`. The exact judged Space revision
`b583b425b31f5a21853b6093164cfe96d9a6548b` is preserved additively and its
old pages remain reachable under the label **Historical rejected baseline**.
