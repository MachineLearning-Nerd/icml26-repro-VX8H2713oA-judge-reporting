# Claim 5 source audit

Source: arXiv:2511.21140v4, Section 6.1 and Figure 5. The live judge record
uses an older figure number (Figure 4). Source hashes and retrieval time are in
Claim 3's source audit.

The paper specifies:

- `q0=0.7`, `q1=0.9`;
- 21 values `theta={0,0.05,...,1}`;
- `n=1000`, total calibration `m=200`;
- equal `m0=m1=100` unless adaptive allocation is being tested;
- 10,000 replications;
- Algorithm 1, with an example pilot size of 10 per label;
- the adjusted Equation 6 interval, with the Equation 8 center shift.

The results text says the adjusted estimator closely matches truth across the
grid, adjusted coverage is close to nominal 95%, and Algorithm 1 “yields
shorter confidence intervals than symmetric allocation.” It does not attach
“for every theta” to the final phrase. The main contract therefore tests the
complete-grid mean with paired uncertainty. We additionally test and disclose
the stronger pointwise reading.

The current authors' public script defaults to `m=500`, while the v4 paper text
and caption specify `m=200`. This reproduction follows the paper. It matches
the public implementation's two-stage data generator, independent calibration
samples, Algorithm 1 pilot smoothing and rounding, Equation 8 center shift,
and `[0,1]` endpoint clipping.
