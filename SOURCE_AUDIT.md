# Source audit

Primary source: arXiv:2511.21140v4. Official repository
`UW-Madison-Lee-Lab/LLM-judge-reporting` is pinned for provenance at commit
`082884d075188bed2f2645234fa2cc3050a517c5`; no official function is imported.

- Eq. (4)/(5): `theta=(p+q0-1)/(q0+q1-1)`.
- Eq. (10): delta-method variance combines test prevalence and calibration
  sensitivity/specificity uncertainty.
- Proposition 6.1: compare this variance at `n→∞` with human-only
  `theta(1-theta)/m`.
- For `q0=q1=q`, the favorable interval is centered at 1/2 with radius
  `sqrt(1/4-q(1-q)/(2q-1)^2)` and exists above
  `q*=(1+1/sqrt(2))/2`.

The empirical paths are clean-room binomial simulations. Equality-boundary points
are reported but excluded from strict Monte Carlo ordering tests.

