# Claim 4 source audit

Source: arXiv:2511.21140v4, Section 5.2, Proposition 5.2
(`\label{thm:allocation}`), Equation 6, and Appendix Algorithm 1.
The source hashes and retrieval time are recorded in Claim 3's source audit.

The proposition assumes only that adjusted specificity and sensitivity
`q0_tilde,q1_tilde` are “close to 1.” It says the minimum Equation 6 interval
length is achieved when

`m0_tilde ≈ (1/p_tilde - 1) sqrt(kappa) m1_tilde`,
where `kappa=(1-q0_tilde)/(1-q1_tilde)`.

Neither “close” nor `≈` is assigned a finite tolerance. The paragraph
immediately preceding the proposition says the small center shift is ignored.
The paper also truncates reported endpoints to `[0,1]`; that clipping can make
width minimization degenerate at a boundary and is not part of the smooth
variance derivation. The claim contract therefore uses the standard
asymptotic interpretation: hold the adjusted estimates fixed, minimize the
unclipped variance-based width under a fixed adjusted allocation budget, and
take both judge rates to one from below.

Algorithm 1 is a practical plug-in approximation with a pilot sample and
integer rounding. Its stochastic performance is tested separately under
Claim 5; Proposition 5.2's mathematical ratio is tested here.
