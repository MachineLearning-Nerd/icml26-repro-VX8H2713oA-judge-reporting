# Limitations and deviations

- “Close to 1” and `≈` are unquantified in the paper. The verdict uses their
  standard asymptotic meaning and reports finite convergence rather than
  inventing a paper tolerance.
- The derivation holds adjusted `p,q0,q1` fixed while allocating the budget,
  matching a pilot-estimate design. If estimates are recomputed as functions
  of the allocated sample, the optimization problem is stochastic and is
  handled experimentally in Claim 5.
- Endpoint clipping and the stated-negligible center shift are excluded. They
  are not part of the smooth width minimization immediately motivating the
  proposition.
- The exhaustive finite check corroborates rounding behavior; the symbolic
  derivation, not the grid, establishes the asymptotic proposition.
