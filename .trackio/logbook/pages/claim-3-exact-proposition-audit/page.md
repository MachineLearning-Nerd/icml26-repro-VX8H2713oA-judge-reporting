# Claim 3 — exact Proposition 5.1 audit

## Result first

**FALSIFIED — literal arXiv v4 statement.** This is an exact
assumption-satisfying counterexample, not a toy simulation. The paper permits
`q=1`. At that endpoint the calibration estimates are both exactly one, so
the adjusted estimator equals the naive estimator for every possible test
sample. Their absolute biases are equal, not strictly ordered.

| Quantity | Exact value |
| --- | ---: |
| `q0=q1=q` | 1 |
| `m0=m1` | 500 |
| `m=2m0=2m1` | 1000 |
| displayed scale `2q/(2q-1)^2` | 2 |
| `theta` | 1/4 |
| `E[p_hat]` | 1/4 |
| `E[theta_hat]` | 1/4 |
| both absolute biases | 0 |
| paper's strict `<` conclusion | **false** |

## Exact claim and assumptions

The source is arXiv:2511.21140v4, Section 5.1, Proposition 5.1
(`thm:bias`), and the appendix proof. It assumes `m:=2m0=2m1`,
`q:=q0=q1`, `0.5<q<=1`, sufficiently large
`m ≳ 2q/(2q-1)^2`, and quantifies over every `theta in [0,1]`.
It says the adjusted estimator's absolute bias is always **smaller**; the
proof writes a strict `<`.

The live judge summary omitted the factor two in that scale. This check uses
the v4 paper source. At `q=1` the displayed scale equals 2, while the
certificate uses `m=1000`.

## Executable certificate

The independent checker enumerates the complete 21-point
`Binomial(n=20,p=1/4)` count domain using Python `Fraction`; its exact
probabilities sum to one. Calibration is deterministic at `q=1`.

```text
{
  "expected_naive": "1/4",
  "expected_adjusted": "1/4",
  "absolute_naive_bias": "0",
  "absolute_adjusted_bias": "0",
  "strict_inequality_holds": "false",
  "total_probability": "1"
}
CLAIM3_INDEPENDENT_CHECK=PASS
```

Run the fixed cumulative verifier:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

The exact [raw JSON certificate](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-3/raw_exact_certificate.json),
[evaluator-visible verifier](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-3/verifier.py),
and [independent checker](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-3/independent_checker.py)
are directly downloadable. The cumulative repository sources are
`reproduction/verifiers/verify_claim3.py` and
`reproduction/checkers/check_claim3.py`.

## Independent checker and negative control

The primary verifier does not trust the JSON result: it imports a separate
exact-arithmetic checker and recomputes the full distribution. It also checks
that the downloadable JSON is byte-identical to the internal certificate.

The negative control adds `1/100` to the adjusted-estimator numerator. The
verifier requires this defect to be rejected with exit code 23:

```text
NEGATIVE_CONTROL_REJECTED: numerator mutation breaks theta_hat == p_hat at q=1
exit_code=23
```

Any failed assumption audit, changed value, mismatched visible artifact,
checker disagreement, or unexpectedly passing control makes the verifier exit
nonzero.

## Reproducibility and scope

- Paper retrieved 2026-07-26 with an explicit User-Agent.
- ar5iv HTML SHA-256:
  `6d22183e10123a4b6d4c141dd3858df07434874919fd84d7ce0280272e4fd98b`.
- arXiv v4 source SHA-256:
  `725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019`.
- arXiv v4 PDF SHA-256:
  `6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`.
- Locked Python `3.12.12`; NumPy `2.3.5`, pandas `3.0.3`, Matplotlib
  `3.11.0`, SciPy `1.16.3`, and pytest `9.0.2`.
- Hugging Face `cpu-upgrade`: official allocation 8 vCPU/32 GB/50 GB.
- Checker estimate: one core, under one minute; no stochastic seed required.
- Git `ebebf079e8f2a5d44927fe05060438346b3517a2`, OpenResearch run
  `f6a8f523-4212-461f-b03d-0d8d1798ca7d`, cumulative runtime 6.452 seconds.
- The cumulative suite also reruns the accepted Claims 1–2 seeds `1234, 738`.

This falsifies only the literal strict universal wording. It does not refute a
repaired non-strict statement or a restricted theorem excluding `q=1` and
`theta=1/2`. The finite `n=20` is not a proxy: the samplewise identity holds
for every `n`, and enumeration supplies a compact machine-checkable
certificate.
