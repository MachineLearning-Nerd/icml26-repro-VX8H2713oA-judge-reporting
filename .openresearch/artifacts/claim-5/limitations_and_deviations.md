# Limitations and deviations

- The paper's adaptive statement is verified as a complete-grid average:
  4.693% shorter, with a paired 95% interval wholly below zero. It is not
  pointwise universal. The stronger reading is contradicted at pooled
  `theta=0.55` and `theta=0.60`, near the theoretical equal-allocation optimum.
- Boundary clipping creates endpoint point-estimator bias. Across all theta,
  adjusted maximum absolute bias is 0.0300; on the 19 interior points it is
  below 0.00981. The naive maximum is 0.3001.
- Monte Carlo uncertainty is reported; this is not an analytic guarantee for
  every random seed.
- The paper's `m=200` is used despite the current public script's `m=500`
  default.
- The experiment tests the paper's stated synthetic model, not the real-world
  Chatbot Arena or AlpacaEval sections, which are outside Claim 5.
