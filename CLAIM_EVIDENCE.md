# Claim-to-evidence map

This ledger describes how each result is produced. `VERIFIED_SCOPED` means
that the declared finite or asymptotic contract passed and the evidence is
persisted; it does not mean that a numerical experiment proves a theorem or
covers every experiment in the paper.

## Common execution graph

```text
paper anchor
  → source-faithful implementation
  → raw output or exact certificate
  → independent checker
  → mutation / negative control
  → claim verifier
  → scoped verdict
```

The cumulative entrypoint is
`uv sync --frozen && .venv/bin/python reproduction/run_all.py`. It regenerates
the Claim 1–2 outputs, runs all claim verifiers, validates the release gate,
and prints a hash manifest for the internal artifacts.

## C1 — Equation 5 plug-in correction

- **Paper anchor:** Section 4, Equation 5 in arXiv v4 (with Equation 4 as
  the known-`q` form).
- **Contract:** binary labels, `q0+q1>1`, independent test and calibration
  samples; at the declared paper-scale grid, adjusted interior maximum
  absolute bias is below `0.007` while naive maximum absolute bias exceeds
  `0.29`.
- **Producer:** `reproduction/reproduce.py::paper_mc`.
- **Run:** 21 `theta` values, 10,000 replications each, `n=1000`,
  `m0=m1=100`, `q0=.7`, `q1=.9`, seed `1234`.
- **Persisted evidence:** `outputs/bias_coverage.csv`,
  `outputs/summary.json`, and `.openresearch/artifacts/claim-1/`.
- **Independent check:** `reproduction/verifiers/verify_claims12.py` checks
  the population plug-in identity and the stored extrema. The mutation in
  `.openresearch/artifacts/claim-1/negative_control_output.txt` removes the
  denominator correction and is rejected with exit code `21`.
- **Observed result:** naive maximum absolute bias `0.3001263`; adjusted
  interior maximum absolute bias `0.005842571650913855`.
- **Verdict:** `VERIFIED_SCOPED`.
- **Boundary:** this is the paper’s binary synthetic model and finite grid;
  it is not a real-world LLM judge benchmark and does not prove all
  distribution-shift consequences.

## C2 — Equations 6–8 and 10 three-source Wald interval

- **Paper anchor:** Section 4, Equations 6–8 and 10 in arXiv v4. Equation 11
  is the paper’s separate parameter-regime comparison, not the variance
  construction itself.
- **Contract:** the variance contains positive test-prevalence,
  specificity-calibration, and sensitivity-calibration contributions; the
  declared interior coverage lies in `[0.93,0.98]`.
- **Producer:** `reproduction/reproduce.py::paper_mc` and the interval
  calculation in the same module.
- **Run:** the same 21-by-10,000 paper-scale configuration as C1.
- **Persisted evidence:** `outputs/bias_coverage.csv`,
  `outputs/summary.json`, and `.openresearch/artifacts/claim-2/`.
- **Independent check:** `reproduction/verifiers/verify_claims12.py` checks
  coverage and compares the complete numerator with a test-only mutation.
  The mutation is rejected with exit code `22`.
- **Observed result:** adjusted interior coverage `0.9363–0.9617`; at a
  representative interior point, the full numerator is `4.125` times the
  test-only numerator.
- **Verdict:** `VERIFIED_SCOPED`.
- **Boundary:** Wald coverage is finite Monte Carlo evidence under the stated
  binomial model, not an arbitrary small-sample guarantee.

## C3 — Proposition 5.1 strict bias ordering

- **Paper anchor:** Section 5.1, Proposition 5.1 (`thm:bias`) and Appendix E.
- **Contract:** `m=2m0=2m1`, `q=q0=q1`, `0.5<q<=1`, sufficiently large `m`,
  and every `theta` in `[0,1]`; the conclusion is strict adjusted absolute
  bias `<` naive absolute bias.
- **Producer:** `reproduction/checkers/check_claim3.py`, which enumerates
  every test-count outcome using exact rational arithmetic.
- **Certificate:** `m=1000`, `m0=m1=500`, `q=1`, `n=20`, `theta=1/4`.
  Calibration estimates equal one almost surely, so `theta_hat=p_hat`
  sample by sample; both exact absolute biases are zero.
- **Persisted evidence:**
  `.openresearch/artifacts/claim-3/raw_exact_certificate.json` and the
  mirrored checker output under `.trackio/logbook/evidence/claim-3/`.
- **Independent check:** `reproduction/verifiers/verify_claim3.py` reloads
  the certificate, reruns the checker, compares the evaluator-visible copy,
  and rejects a numerator mutation with exit code `23`.
- **Verdict:** `FALSIFIED_AS_WRITTEN`.
- **Boundary:** this falsifies only the literal strict universal wording in
  arXiv v4. It does not refute a repaired non-strict claim or a domain that
  excludes `q=1` (and the equality at `theta=1/2`).

## C4 — Proposition 5.2 allocation ratio

- **Paper anchor:** Section 5.2, Proposition 5.2, Equation 6, and Appendix
  Algorithm 1.
- **Contract:** hold adjusted estimates fixed, minimize the smooth unclipped
  width under a fixed adjusted budget, and take judge rates to one from below.
- **Producer:** `reproduction/checkers/check_claim4.py` and
  `reproduction/verifiers/verify_claim4.py`.
- **Analytic path:** differentiate `A/x+B/(M-x)` to obtain the unique
  continuous minimizer, then take the `q0,q1→1` limit. The symbolic result is
  stored in `.openresearch/artifacts/claim-4/symbolic_certificate.json`.
- **Finite path:** scan all 199 positive integer allocations at each of the
  predeclared `p_tilde={.2,.5,.8}` and four near-one judge pairs. The six
  rows with `q0_tilde>=.999` match the rounded paper allocation exactly.
- **Persisted evidence:** `raw_allocation_sweep.csv`,
  `symbolic_certificate.json`, checker outputs, and limitations under
  `.openresearch/artifacts/claim-4/`.
- **Independent check:** the reversed-ratio mutation is rejected with exit
  code `24`; ratio error decreases along all three declared approach paths.
- **Verdict:** `VERIFIED_ASYMPTOTIC`.
- **Boundary:** “close to 1” and `≈` are not given finite tolerances in the
  paper. Endpoint clipping, center-shift effects, and stochastic re-estimation
  are handled outside this smooth proposition contract in C5.

## C5 — Section 6.1 / Figure 5 adaptive simulation

- **Paper anchor:** Section 6.1 and Figure 5 in arXiv v4.
- **Contract:** reproduce the paper’s synthetic configuration and test the
  complete-grid aggregate benefit of Algorithm 1, rather than silently
  promoting “shorter” to a pointwise universal claim.
- **Producer:** `reproduction/experiments/claim5_monte_carlo.py`.
- **Run:** `q0=.7`, `q1=.9`, `n=1000`, total `m=200`, 21 values of `theta`,
  10,000 replications per value under seeds `20260726` and `20260727`, ten
  pilot examples per label, add-one/add-two smoothing, rounding, clamp, and
  `[0,1]` clipping.
- **Persisted evidence:**
  `.openresearch/artifacts/claim-5/raw_paper_scale_results.json`, the
  corresponding CSV/plot outputs, and the mirrored Trackio evidence.
- **Independent check:** `reproduction/verifiers/verify_claim5.py` validates
  the full 42-row lattice, pools independent standard errors, recomputes the
  extrema, and checks the reversed-allocation control. The control is
  rejected with exit code `25`.
- **Observed result:** equal mean length `0.200268`, adaptive mean length
  `0.190870`, aggregate reduction `4.6929596535%`, paired 95% interval
  `[-0.0095385118,-0.0092584849]`, coverage ranges `0.9497–0.9715` equal and
  `0.9474–0.9692` adaptive. Adaptive intervals are significantly longer at
  pooled `theta=.55` and `.60`.
- **Verdict:** `VERIFIED_SCOPED_AGGREGATE`.
- **Boundary:** this covers the paper’s synthetic Figure 5 setting, not the
  paper’s Chatbot Arena or AlpacaEval applications; Monte Carlo evidence is
  not an analytic guarantee for every random seed.

## Release-level evidence

`reproduction/run_all.py` runs the claim verifiers and
`reproduction/release/validate_release.py`. The evaluator-visible evidence is
under `.trackio/logbook/`; the internal, source-pinned artifact set is under
`.openresearch/artifacts/`. `verify_final.py` checks the final documentation,
claim contracts, branch names, repository remote, and canonical commit
attribution after publication.
