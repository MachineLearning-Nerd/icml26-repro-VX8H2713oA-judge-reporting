# Claim contracts

The contracts below are the statements tested by this repository. They are
more precise than a blanket “the paper is reproduced” label.

1. **C1 — Equation 5:** under the binary misclassification model with
   `q0+q1>1`, the plug-in estimator corrects the population bias. The finite
   audit checks the paper-scale grid and the population identity.
2. **C2 — Equations 6–8 and 10:** the adjusted Wald interval contains separate
   test-prevalence, specificity-calibration, and sensitivity-calibration
   variance contributions. The finite audit checks the declared synthetic
   model and near-nominal interior coverage.
3. **C3 — Proposition 5.1:** with `m=2m0=2m1`, `q=q0=q1`, `0.5<q<=1`,
   sufficiently large `m`, and every `theta` in `[0,1]`, adjusted absolute
   bias is strictly smaller than naive absolute bias. The literal strict
   universal statement is falsified by the exact allowed endpoint `q=1`.
4. **C4 — Proposition 5.2:** with adjusted estimates held fixed and judge
   rates approaching one, the smooth unclipped interval-width minimizer has
   the paper’s allocation ratio. The symbolic limit and a finite rounding
   sweep are checked separately.
5. **C5 — Section 6.1/Figure 5:** at the paper’s synthetic configuration,
   Algorithm 1 gives the reported bias, coverage, and complete-grid aggregate
   interval-length improvement. The stronger pointwise-dominance reading is
   explicitly not part of the verdict.

Current evidence verdicts are `VERIFIED`, `VERIFIED`, `FALSIFIED`, `VERIFIED`,
`VERIFIED`, respectively. The scoped meanings and production paths are in
[`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md).
