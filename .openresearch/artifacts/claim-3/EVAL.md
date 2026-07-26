# Claim 3 evaluation

Verdict: **FALSIFIED**

The exact counterexample satisfies every stated assumption and contradicts
the strict universal conclusion. It therefore meets the campaign's full-credit
falsification rule. This is a forecast of evidentiary strength, not a live
judge score.

Run:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

Expected decisive lines:

```text
NEGATIVE_CONTROL_REJECTED: numerator mutation breaks theta_hat == p_hat at q=1
CLAIM_3_LITERAL_PROPOSITION=FALSIFIED
CLAIM3_VERIFIER=PASS
CUMULATIVE_VERDICT=PASS
```
