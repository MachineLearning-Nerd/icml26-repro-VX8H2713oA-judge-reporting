# Claims 1–2 — current cumulative verification

## Results first

Both previously full-credit claims remain **VERIFIED** under the locked
cumulative command.

| Claim | Exact result |
| --- | --- |
| 1 — plug-in correction | maximum naive absolute bias 0.300126; maximum adjusted interior bias 0.005843 |
| 2 — three-source Wald CI | adjusted interior coverage 0.9363–0.9617 versus nominal 0.95 |

## Exact contracts

Claim 1 tests Equation 7:

```text
theta_hat = (p_hat + q0_hat - 1) / (q0_hat + q1_hat - 1).
```

Under the paper's binary misclassification model,
`p=(1-theta)(1-q0)+theta*q1`; substituting population quantities reduces the
plug-in expression identically to `theta` whenever `q0+q1>1`.

Claim 2 tests Equations 8–11:

```text
Var(theta_hat) =
  [p_hat(1-p_hat)/n
   + (1-theta_hat)^2 q0_hat(1-q0_hat)/m0
   + theta_hat^2 q1_hat(1-q1_hat)/m1]
  / (q0_hat+q1_hat-1)^2.
```

The interval is `theta_hat ± 1.96 sqrt(Var)` and therefore incorporates test,
specificity-calibration, and sensitivity-calibration uncertainty.

## Paper-scale evidence and controls

The frozen design is `n=1000`, `m0=m1=100`, `q0=.7`, `q1=.9`, 21 theta
values, and 10,000 replications under seed `1234`. Download the
[raw 21-row CSV](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claims-1-2/bias_coverage.csv),
[summary JSON](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claims-1-2/summary.json),
[simulation source](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claims-1-2/reproduce.py),
and [fail-closed verifier](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claims-1-2/verifier.py).

Two negative controls are mandatory:

- removing the denominator's `-1` breaks the population plug-in identity and
  exits 21;
- omitting calibration uncertainty removes more than 75% of the variance
  numerator at `theta=.5,p=.6,q0=.7,q1=.9,n=1000,m0=m1=100` and exits 22.

```text
NEGATIVE_CONTROL_REJECTED: missing denominator -1 breaks the plug-in identity
NEGATIVE_CONTROL_REJECTED: omitting calibration terms drops more than 75% of numerator variance
```

Any raw mismatch, missing row, failed bias/coverage threshold, or passing
control makes the verifier exit nonzero.

## Reproduce and scope

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

The frozen baseline evidence ran at Git
`d99309bf70cbf55591722d18693504ce2ab6aafb`, OpenResearch run
`82e7eeb3-3e68-4e09-8bbd-47fb5d3ce5a3`. The cumulative runner took 6.050
seconds. Scientific demand was estimated at one core; the formal run used HF
`cpu-upgrade`, whose official allocation was 8 vCPU/32 GB/50 GB.

The locked runtime was Python `3.12.12` with NumPy `2.3.5`, pandas `3.0.3`,
Matplotlib `3.11.0`, SciPy `1.16.3`, and pytest `9.0.2`. Source anchors are
arXiv:2511.21140v4 Sections 3 and 6.1, Equations 7–11. The retrieved v4 PDF
SHA-256 is
`6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`;
the source tar SHA-256 is
`725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019`.

The Monte Carlo is source-faithful synthetic evidence, not a real-world
benchmark result. Boundary theta values are excluded only from the maximum
adjusted-bias headline because untruncated estimates have known endpoint
behavior; every row remains in the downloadable raw data.
