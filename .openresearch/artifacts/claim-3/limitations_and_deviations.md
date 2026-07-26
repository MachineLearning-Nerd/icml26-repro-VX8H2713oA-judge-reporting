# Limitations and deviations

- The verdict applies to the literal strict universal statement in arXiv v4.
  It does not refute a repaired non-strict claim (`<=`) or a claim restricted
  to `q<1` and `theta!=1/2`.
- The notation `gtrsim` does not define a sharp threshold. This does not affect
  the counterexample: `m=1000` is arbitrarily far above the displayed value 2,
  and the equality persists for every calibration size.
- No Monte Carlo uncertainty is present because the complete finite test-count
  domain is enumerated exactly and calibration is deterministic.
- `n=20` is not a downscaling of the logical check. The identity
  `theta_hat=p_hat` holds for every `n`; 20 only makes the complete-domain
  certificate compact.
