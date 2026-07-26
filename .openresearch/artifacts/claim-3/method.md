# Claim 3 method

This is a proof certificate, not a stochastic approximation.

Set `q0=q1=q=1`, `m0=m1=500`, `m=1000`, `theta=1/4`, and `n=20`.
The paper permits `q=1`; `m=2m0=2m1`; and the displayed threshold is exactly
`2`, so `m` is 500 times that threshold.

Every calibration Bernoulli draw succeeds at `q=1`. Therefore
`q0_hat=q1_hat=1` with probability one and Equation 7 reduces identically to
`theta_hat=p_hat` for every possible test sample. The independent checker
enumerates all 21 values of the binomial count using `fractions.Fraction`,
proves their probabilities sum to one, and computes both expectations as
exactly `1/4`. Both absolute biases are zero; the strict inequality is false.

The primary verifier separately loads the raw certificate, recomputes it via
the checker, checks that the evaluator-visible copy is byte-identical, and
runs a negative control. The control adds `1/100` to the adjusted numerator;
the verifier requires that mutation to be rejected with exit code 23.
