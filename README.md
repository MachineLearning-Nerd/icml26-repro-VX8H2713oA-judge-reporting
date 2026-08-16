# ICML 2026 — How to Correctly Report LLM-as-a-Judge Evaluations

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-llm-judge-reporting/blob/main/notebooks/judge_reporting_reproduction.py)

This repository is an independent, CPU-only evidence audit of the five
headline claims in [*How to Correctly Report LLM-as-a-Judge
Evaluations*](https://arxiv.org/abs/2511.21140), arXiv v4. It explains what
was tested, which artifact produces each result, what each branch contains,
and where the evidence stops.

The paper studies a binary evaluation setting in which an LLM judge has
imperfect specificity `q0` and sensitivity `q1`. It proposes a plug-in
bias correction, a Wald interval that includes test and calibration
uncertainty, and an adaptive allocation of human calibration examples.

## Status at a glance

`VERIFIED_SCOPED_WITH_FALSIFIED_CLAIM`

| Claim | Scoped verdict | What the evidence establishes |
| --- | --- | --- |
| 1 — plug-in correction | **VERIFIED_SCOPED** | Equation 5 removes the population misclassification bias in the declared binary model; the paper-scale finite run has naive maximum absolute bias `0.3001263` and adjusted interior maximum `0.0058426`. |
| 2 — three-source interval | **VERIFIED_SCOPED** | Equations 6–8 and 10 contain the adjusted interval and test, specificity, and sensitivity variance terms; the declared interior coverage range is `0.9363–0.9617`. |
| 3 — strict bias theorem | **FALSIFIED_AS_WRITTEN** | Proposition 5.1 permits `q=1`, where `theta_hat=p_hat` exactly and both absolute biases are zero, contradicting strict `<`. |
| 4 — allocation ratio | **VERIFIED_ASYMPTOTIC** | The exact smooth-width minimizer converges to Proposition 5.2’s ratio; six declared near-one rounded allocations match exhaustive integer search. |
| 5 — adaptive simulation | **VERIFIED_SCOPED_AGGREGATE** | At the paper’s `n=1000,m=200,q0=.7,q1=.9` setting, the complete-grid mean interval is `4.693%` shorter; pooled `theta=.55,.60` are disclosed pointwise exceptions. |

The current collection status is intentionally not a live judge score. The
historical evaluator record is `6/10`; the scientific verdicts above are
reproducibility evidence, not a claim that a future evaluator will award a
particular score.

## Paper and upstream implementation

- **Paper:** Chungpa Lee, Thomas Zeng, Jongwon Jeong, Jy-yong Sohn, and
  Kangwook Lee, “How to Correctly Report LLM-as-a-Judge Evaluations,” arXiv
  preprint arXiv:2511.21140v4, 2026. See the full citation in
  [`CITATION.cff`](CITATION.cff).
- **Primary source:** [arXiv abstract and PDF](https://arxiv.org/abs/2511.21140).
- **Authors’ code:** [UW-Madison-Lee-Lab/LLM-judge-reporting](https://github.com/UW-Madison-Lee-Lab/LLM-judge-reporting), inspected at
  commit `082884d075188bed2f2645234fa2cc3050a517c5`.
- **Independent reproduction:** this repository does not claim to be the
  authors’ implementation. It keeps the paper source, evidence artifacts,
  checkers, controls, and limitations together so the result can be audited.

## Repository map

| Path | Role |
| --- | --- |
| [`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md) | Claim-by-claim production paths from paper anchor to verdict. |
| [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md) | Meaning of every published branch and its old OpenResearch source branch. |
| [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md) | Paper, upstream-code, hash, and provenance record. |
| [`STATUS.md`](STATUS.md) | Current scope and historical evaluator context. |
| [`claims.md`](claims.md) | Short claim contracts. |
| [`paper.pdf`](paper.pdf) | Pinned arXiv v4 source used by the audit. |
| `.openresearch/artifacts/claim-*` | Claim contracts, raw results, independent checks, controls, and limitations. |
| `outputs/` | Recreated Claim 1–2 tables and the saved summary. |
| `reproduction/` | Reproduction code, cumulative runner, checkers, and verifiers. |
| [`reports/judge-reporting/report.md`](reports/judge-reporting/report.md) | Illustrated technical report. |
| [`notebooks/judge_reporting_reproduction.py`](notebooks/judge_reporting_reproduction.py) | Small interactive tutorial; it does not rerun the formal campaign. |
| [`verify_final.py`](verify_final.py) | Fail-closed check for the published repository surface. |

## Claim-to-evidence workflow

Every claim follows the same auditable path:

```text
paper anchor → source-faithful implementation → saved raw artifact
             → independent checker → negative control → scoped verdict
```

The full mapping, exact commands, assumptions, and limitations are in
[`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md). The fixed cumulative command is:

```bash
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

It regenerates the preserved Claim 1–2 outputs, runs the claim verifiers, and
prints a fail-closed evidence manifest. Python `3.12.*` and dependency
versions are pinned in `uv.lock`. Formal jobs used Hugging Face
`cpu-upgrade` (8 vCPU, 32 GB, 50 GB), but the scientific code is
single-process CPU code and makes no GPU or LLM API call.

For the lightweight tutorial:

```bash
uv sync --frozen
.venv/bin/marimo edit notebooks/judge_reporting_reproduction.py
.venv/bin/marimo run notebooks/judge_reporting_reproduction.py
```

The paper-scale Claim 5 experiment used two seeds, 21 values of `theta`, and
10,000 replications per value and seed. The headline paired difference was
`-0.0093984984`, with 95% Monte Carlo interval
`[-0.0095385118,-0.0092584849]`. This is an aggregate result, not pointwise
dominance.

## Published branches

| Branch | Purpose |
| --- | --- |
| [`main`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/main) | Public landing page and complete evaluator-visible release surface. |
| [`baseline/judged-6-of-10`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/baseline/judged-6-of-10) | Frozen historical baseline and locked environment. |
| [`audit/claim-3-falsification`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-3-falsification) | Exact assumption-satisfying certificate for the literal Proposition 5.1 failure. |
| [`audit/claim-4-optimality`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-4-optimality) | Symbolic minimizer, asymptotic limit, and exhaustive allocation check. |
| [`experiment/claim-5-paper-scale`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/experiment/claim-5-paper-scale) | Paper-scale adaptive-allocation Monte Carlo generation. |
| [`audit/claim-5-frozen-evidence`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-5-frozen-evidence) | Frozen two-seed evidence and independent checker. |
| [`release/evaluator-visible`](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/release/evaluator-visible) | Release-candidate assembly and visibility gates. |

The old branch names and source commit tips remain recorded in
[`BRANCH_AUDIT.md`](BRANCH_AUDIT.md); they are migration history, not current
branch names.

## Citation

Please cite the paper when discussing the method and cite this repository when
using the reproduction code or evidence. A machine-readable citation is in
[`CITATION.cff`](CITATION.cff).

```bibtex
@article{lee2026correctly,
  title   = {How to Correctly Report LLM-as-a-Judge Evaluations},
  author  = {Lee, Chungpa and Zeng, Thomas and Jeong, Jongwon and Sohn, Jy-yong and Lee, Kangwook},
  journal = {arXiv preprint arXiv:2511.21140},
  year    = {2026},
  url     = {https://arxiv.org/abs/2511.21140}
}
```

## Thank you

Thank you to Chungpa Lee, Thomas Zeng, Jongwon Jeong, Jy-yong Sohn, and
Kangwook Lee for making the paper and implementation available. Their clear
formulation of the calibration problem made it possible to build a small,
checkable reproduction and to document both supporting evidence and the
literal theorem boundary.
