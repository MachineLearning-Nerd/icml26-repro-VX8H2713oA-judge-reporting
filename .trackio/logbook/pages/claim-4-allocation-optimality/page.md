# Claim 4 — allocation optimality

## Result first

**VERIFIED under the proposition's stated asymptotic interpretation.** The
paper's allocation ratio is the analytic approach-to-perfect-judge limit of
the unique exact continuous minimizer. After integer rounding at budget 200,
it also equals an exhaustive optimum at all six predeclared near-one settings.

| Evidence | Observed result |
| --- | ---: |
| symbolic stationary point | unique global minimum |
| limit `exact ratio / paper ratio` | 1 |
| largest ratio error at closest tested endpoint | 0.000413 |
| exhaustive near-one integer matches | 6/6 |
| reversed-ratio control, squared-width inflation | 1.125×–4.784× |

## Exact claim and interpretation

ArXiv:2511.21140v4, Section 5.2, Proposition 5.2
(`thm:allocation`) supposes adjusted `q0_tilde,q1_tilde` are “close to 1.”
It states Equation 8's minimum interval length occurs at

```text
m0_tilde ≈ (1/p_tilde - 1) sqrt(kappa) m1_tilde,
kappa = (1-q0_tilde)/(1-q1_tilde).
```

The paper gives no finite definition of “close” or `≈`. The verifier uses the
standard asymptotic contract: fixed adjusted estimates and budget, untruncated
variance-based width, and both judge rates tending to one from below. This
matches the text immediately before the proposition, which says the small
center shift is ignored.

## Independent derivation

The allocation-dependent squared-width objective is
`A/x+B/(M-x)`, with `x=m0_tilde`,
`A=(1-theta_tilde)^2 q0_tilde(1-q0_tilde)`, and
`B=theta_tilde^2 q1_tilde(1-q1_tilde)`. Its second derivative is positive.
Setting the first derivative to zero gives the exact ratio

```text
((1-theta_tilde)/theta_tilde)
sqrt(q0_tilde(1-q0_tilde)/(q1_tilde(1-q1_tilde))).
```

Along `q0_tilde=1-a epsilon`, `q1_tilde=1-b epsilon`, Equation 8 gives
`theta_tilde -> p_tilde` and `sqrt(q0_tilde/q1_tilde)->1`; the ratio reduces
exactly to the paper expression. Download the
[symbolic certificate](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-4/symbolic_certificate.json).

## Exhaustive integer check and control

For `p_tilde={0.2,0.5,0.8}` and four judge-rate pairs approaching one, the
checker scanned all 199 positive allocations at total budget 200. Ratio error
decreased strictly along all three paths. For `q0_tilde>=0.999`, the rounded
paper allocation matched an exhaustive integer optimum at 6/6 points.

The [raw 12-row CSV](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-4/raw_allocation_sweep.csv),
[independent checker](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-4/independent_checker.py),
and [fail-closed verifier](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-4/verifier.py)
are directly downloadable.

The negative control reverses `m0/m1`. At
`(q0_tilde,q1_tilde)=(0.999,0.9995)`, its squared-width inflation is 4.784×,
1.125×, and 2.194× for the three `p_tilde` values. The cumulative verifier
requires this control to exit 24:

```text
NEGATIVE_CONTROL_REJECTED: reversed allocation inflates squared width by more than 10% at all three control points
```

## Reproduce and limitations

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

The environment is locked to Python `3.12.12` with NumPy `2.3.5`, pandas
`3.0.3`, Matplotlib `3.11.0`, SciPy `1.16.3`, and pytest `9.0.2`. The formal
run used HF `cpu-upgrade` (officially 8 vCPU/32 GB/50 GB), though the
deterministic scan needs one core for under one minute. It ran at Git
`7930e3bb471156067f0ebac890fa1a36ba0cd35a`, OpenResearch run
`1b58551f-9241-42c3-b375-c5de0003fe94`, in 6.493 cumulative seconds. No seed
is needed; cumulative earlier claims retain seeds `1234,738`.

The source anchor is arXiv:2511.21140v4 Section 5.2, Proposition 5.2 and
Algorithm 1. The retrieved v4 PDF SHA-256 is
`6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`;
the source tar SHA-256 is
`725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019`.

Endpoint clipping and the ignored center shift are outside this smooth
optimization contract. Algorithm 1's pilot noise and realized interval
performance are not inferred from this theorem check; they are tested directly
under Claim 5.
