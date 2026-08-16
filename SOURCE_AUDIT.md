# Source audit

Primary source: arXiv:2511.21140v4, retrieved 2026-07-26 with an explicit
browser User-Agent.

| Source | SHA-256 |
| --- | --- |
| ar5iv HTML | `6d22183e10123a4b6d4c141dd3858df07434874919fd84d7ce0280272e4fd98b` |
| arXiv source archive | `725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019` |
| arXiv v4 PDF | `6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c` |

The authors' public repository
([`UW-Madison-Lee-Lab/LLM-judge-reporting`](https://github.com/UW-Madison-Lee-Lab/LLM-judge-reporting))
was inspected at `082884d075188bed2f2645234fa2cc3050a517c5`.

Important anchors:

- Equation 5: plug-in point estimator (with Equation 4 giving the known-rate
  form).
- Equations 6–8 and 10: adjusted Wald interval, center adjustment, and
  three-source variance. Equation 11 is the separate parameter-regime
  comparison with human-only evaluation.
- Proposition 5.1 (`thm:bias`): `m:=2m0=2m1`, `q:=q0=q1`,
  `0.5<q<=1`, displayed scale `2q/(2q-1)^2`, strict bias ordering for every
  theta. The live judge paraphrase omitted the leading factor two.
- Proposition 5.2 (`thm:allocation`): adjusted judge rates close to one and
  approximate CI-minimizing allocation ratio.
- Appendix Algorithm 1: ten-per-label pilot example, add-one/add-two
  smoothing, ratio allocation, rounding, and clamp.
- Section 6.1/Figure 5: `n=1000,m=200,q0=.7,q1=.9`, 21 theta values and
  10,000 replications. The current public script defaults to `m=500`; the
  reproduction follows the paper's `m=200`.
