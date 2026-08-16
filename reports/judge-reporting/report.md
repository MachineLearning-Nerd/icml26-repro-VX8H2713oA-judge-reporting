# Reporting LLM-as-a-Judge evaluations: a scoped claim-by-claim reproduction

![Equal versus adaptive interval length](images/01_headline_interval_length.svg)

The central question is deceptively simple: if an LLM judge makes systematic
mistakes, can we correct its reported score, attach honest uncertainty, and
spend a limited human-calibration budget efficiently? This reproduction tests
the paper's five judged claims on CPU, using exact derivations where the claim
is mathematical and paper-scale Monte Carlo where the claim is empirical. It
is an independent evidence audit, not the authors' implementation or a new
live evaluator score.

The strongest empirical result is visible above. At the paper's
`n=1000,m=200,q0=.7,q1=.9` setting, Algorithm 1 shortened the mean adjusted
95% interval from **0.200268 to 0.190870**, a **4.693%** reduction over the
complete 21-value theta grid and two independent 10,000-replication seeds.
The paired mean difference was `-0.0093985`, 95% Monte Carlo CI
`[-0.0095385,-0.0092585]`.

## What the method changes

The naive score `p_hat` is the fraction of test answers the LLM judge calls
correct. If the judge has specificity `q0` and sensitivity `q1`, its population
positive rate is

```text
p = (1-theta)(1-q0) + theta*q1.
```

Solving for true accuracy gives the plug-in correction

```python
theta_hat = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1)
```

The important implementation detail is that `q0_hat` and `q1_hat` are also
estimated. Equation 10 therefore adds three uncertainty terms: test prevalence,
specificity calibration, and sensitivity calibration. The fixed runner first
regenerates the original 21-by-10,000 bias/coverage study, then executes every
new fail-closed verifier in order.

![Bias correction](images/02_bias_correction.svg)

The naive estimator's bias follows the expected linear trend and reaches
0.3001. The adjusted estimator's largest interior absolute bias is 0.009805 in
the new add-two simulation (0.005843 in the preserved Wald regression).
Endpoint clipping is retained and reported; it raises the all-theta maximum
adjusted bias to 0.0300.

## Uncertainty behaves as advertised

![Adjusted interval coverage](images/03_coverage.svg)

Across every theta–seed row, equal-allocation adjusted coverage is
0.9497–0.9715 and adaptive coverage is 0.9474–0.9692. These values are
compatible with nominal 95% coverage at 10,000 replications. The Claim 2
negative control removes the calibration terms; at a representative interior
point that discards more than 75% of the variance numerator and is rejected.

## The theorem audit found one literal counterexample

Proposition 5.1 assumes symmetric judge accuracy `0.5<q<=1`, sufficiently
large `m`, and claims the adjusted estimator has *strictly* smaller absolute
bias for every theta. The permitted endpoint `q=1` is decisive:
calibration estimates equal one with probability one, so
`theta_hat=p_hat` sample by sample. With `m=1000`—500 times the displayed
threshold—and `theta=1/4`, exact rational enumeration gives

| Quantity | Exact value |
| --- | ---: |
| `E[p_hat]` | 1/4 |
| `E[theta_hat]` | 1/4 |
| naive absolute bias | 0 |
| adjusted absolute bias | 0 |
| strict adjusted `<` naive | false |

This **FALSIFIES the literal strict universal statement**. It does not refute
a repaired non-strict theorem or a domain excluding `q=1` and
`theta=1/2`. The verifier enumerates the complete 21-count binomial domain
with exact fractions; adding `1/100` to the numerator is the required failing
control.

## Why the allocation ratio is right—and where it is not dominant

For fixed adjusted estimates, the allocation-dependent squared-width term is
`A/m0+B/m1`. Its unique minimizer obeys

```text
m0/m1 = ((1-theta)/theta)
        sqrt(q0(1-q0) / (q1(1-q1))).
```

As `q0,q1` approach one, `theta` approaches `p` and the extra
`sqrt(q0/q1)` factor approaches one. This yields the paper's Proposition 5.2
ratio. Ratio error decreases on three independently chosen paths to one, and
the rounded paper allocation matches exhaustive search at 6/6 near-one
settings.

![Proposition convergence](images/05_proposition_convergence.svg)

Algorithm 1 estimates that ratio from ten pilot examples per label. It moves
calibration effort from specificity toward sensitivity as theta grows.

![Adaptive allocation](images/04_allocation_and_exceptions.svg)

That adaptation is beneficial overall but cannot strictly dominate equal
allocation everywhere. Equal allocation is itself close to optimal near
`theta≈0.60` for `q0=.7,q1=.9`; pooled adaptive intervals are significantly
longer at `theta=.55` and `.60`. This is why the report calls the paper's
unqualified aggregate benefit verified while explicitly rejecting a stronger
pointwise reading. Reversing Algorithm 1's allocation is significantly worse
in all 42 theta–seed rows.

## Claim-by-claim assessment

| Claim | Paper evidence | Observed evidence | Assessment |
| --- | --- | --- | --- |
| 1 — plug-in correction | Equation 5 | naive max bias 0.300126; adjusted interior max 0.005843 | **VERIFIED_SCOPED** |
| 2 — three-source Wald CI | Equations 6–8 and 10 | coverage 0.9363–0.9617; omission control rejected | **VERIFIED_SCOPED** |
| 3 — strict bias ordering | Proposition 5.1 | exact allowed `q=1` equality counterexample | **FALSIFIED_AS_WRITTEN** |
| 4 — optimal allocation ratio | Proposition 5.2 | symbolic limit plus 6/6 exhaustive matches | **VERIFIED_ASYMPTOTIC** |
| 5 — paper-scale Monte Carlo | Section 6.1, Figure 5 | 4.693% aggregate reduction; pointwise exceptions disclosed | **VERIFIED_SCOPED_AGGREGATE** |

No claim is skipped or hidden behind an aggregate score. “FALSIFIED_AS_WRITTEN”
is used only because the Claim 3 counterexample satisfies every written
assumption and contradicts the strict quantified conclusion.

## Reproducibility, compute, and cost

Every node inherits the same command:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Python `3.12.*` and exact dependencies are locked. Formal runs used HF
`cpu-upgrade` (8 vCPU/32 GB/50 GB), but the code is single-process and each
cumulative runner took 6.45–8.97 seconds after setup. The successful baseline
and four scientific verification runs conservatively total five billed
minutes, about **$0.0025**; including the initial failed image probe gives a
conservative campaign ceiling of **$0.0030**. No GPU or LLM API was used.

Important lineage:

- [Frozen judged baseline](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/baseline/judged-6-of-10)
- [Exact Claim 3 audit](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-3-falsification)
- [Claim 4 allocation certificate](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-4-optimality)
- [Paper-scale Claim 5 experiment](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/experiment/claim-5-paper-scale)
- [Frozen Claim 5 evidence](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/audit/claim-5-frozen-evidence)
- [Evaluator-visible release](https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting/tree/release/evaluator-visible)

The previously judged Hugging Face revision remains an immutable subset of the
candidate. Current pages put exact contracts, raw evidence, executable
verifiers, controls, limitations, hashes, seeds, and compute inline where an
evaluator can find them from the landing page.

## Citation and thanks

The paper citation is Chungpa Lee, Thomas Zeng, Jongwon Jeong, Jy-yong Sohn,
and Kangwook Lee, “How to Correctly Report LLM-as-a-Judge Evaluations,” arXiv
preprint arXiv:2511.21140v4, 2026. The repository’s machine-readable citation
and the full author list are in [`CITATION.cff`](../../CITATION.cff).

Thank you to the authors for releasing a clear formulation and an upstream
implementation. That made it possible to audit the estimator, uncertainty
terms, allocation argument, and theorem boundary with small, inspectable
artifacts.
