# Claim 5 — paper-scale adaptive Monte Carlo

## Result first

**VERIFIED at the exact paper scale, with a disclosed pointwise exception.**
Across the complete 21-value theta grid and two independent 10,000-replication
seeds, Algorithm 1 shortened mean interval length by **4.693%**. The paired
mean difference was `-0.0093985`, 95% Monte Carlo CI
`[-0.0095385,-0.0092585]`.

| Paper-scale evidence | Observed result |
| --- | ---: |
| maximum naive absolute bias | 0.300123 |
| maximum adjusted absolute bias, interior theta | 0.009805 |
| equal adjusted-CI coverage range | 0.9497–0.9715 |
| adaptive adjusted-CI coverage range | 0.9474–0.9692 |
| equal mean interval length | 0.200268 |
| adaptive mean interval length | 0.190870 |
| relative length reduction | **4.693%** |
| reversed-control rejections | 42/42 |

The stronger claim that adaptive is shorter at every theta is false:
two-seed pooled intervals are significantly **longer** at `theta=0.55` and
`theta=0.60`, near the theoretical equal-allocation optimum. The paper does
not explicitly quantify its adaptive statement pointwise; this page exposes
the stronger check so the aggregate result is not overstated.

## Exact design and implementation

ArXiv:2511.21140v4 Section 6.1 and Figure 5 specify `q0=.7`, `q1=.9`,
`theta=0,.05,...,1`, `n=1000`, `m=200`, and 10,000 replications. The judge
record calls the older figure Figure 4. This run follows v4 and repeats it
under seeds `20260726,20260727`.

Each replication uses the authors' two-stage true-label/noisy-judge generator,
an independent `100/100` calibration, and Equation 8 with add-two adjustment,
center shift, and endpoint clipping. Algorithm 1 uses ten pilot examples per
label, its smoothed error ratio, nearest-integer allocation, and pilot clamp.
Equal and adaptive share the test draw, so interval differences are paired.

Download the exact
[31,453-byte raw JSON](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-5/raw_paper_scale_results.json),
[simulation source](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-5/claim5_monte_carlo.py),
[independent checker](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-5/independent_checker.py),
and [fail-closed verifier](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-5/verifier.py).

## Independent checker and negative control

The independent checker never calls the simulator. It validates the frozen
42-row lattice, recomputes bias and coverage extrema, pools the two seeds from
their reported standard errors, and locates the two pointwise exceptions.

The negative control reverses Algorithm 1's `m0,m1`. It was significantly
longer in all 42 theta–seed rows. The cumulative verifier requires control
exit code 25:

```text
NEGATIVE_CONTROL_REJECTED: reversed allocation is significantly longer in all 42 theta-seed rows
```

Any raw-byte mismatch, changed parameter, failed coverage band, nonnegative
aggregate confidence bound, hidden exception, or passing control makes the
verifier exit nonzero.

## Reproduce, compute, and limitations

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Generation ran on HF `cpu-upgrade` (official 8 vCPU/32 GB/50 GB) at Git
`e98a83994d7360c44cb7611c73aec999781d7425`, OpenResearch run
`00c00a8c-33ee-410a-80f7-cf04f7b947e7`. Scientific demand was estimated at
one core with uncertain runtime; the cumulative runner took 8.048 seconds and
conservatively cost one billed minute, about $0.0005.

The frozen evidence was independently rechecked at Git
`91abd1e7ad99dd4c274ad8809b14d3df877746b5`, OpenResearch run
`ee81c4c8-8b1b-44de-9da0-723570e06c33`, in 8.969 cumulative seconds. The
locked runtime was Python `3.12.12` with NumPy `2.3.5`, pandas `3.0.3`,
Matplotlib `3.11.0`, SciPy `1.16.3`, and pytest `9.0.2`. The retrieved v4 PDF
SHA-256 is
`6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`;
the source tar SHA-256 is
`725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019`.

Boundary clipping raises maximum adjusted bias over all theta to 0.0300; the
0.009805 headline is explicitly the 19-point interior. Monte Carlo validates
the stated synthetic design, not every seed or the paper's real-world
benchmarks. The v4 paper's `m=200` is used even though the current public code
defaults to 500.
