# Claim 3 source audit

Source: arXiv:2511.21140v4, Section 5.1, Proposition 5.1
(`\label{thm:bias}`), with its proof in the appendix.

Retrieved on 2026-07-26 with an explicit browser User-Agent. The retrieved
ar5iv HTML SHA-256 is
`6d22183e10123a4b6d4c141dd3858df07434874919fd84d7ce0280272e4fd98b`;
the arXiv source archive SHA-256 is
`725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019`;
and the v4 PDF SHA-256 is
`6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c`.

The source assumptions are:

- `m := 2m0 = 2m1`;
- `q := q0 = q1`;
- `0.5 < q <= 1`;
- sufficiently large `m`, with displayed scale `2q/(2q-1)^2`;
- every `theta` in `[0,1]`.

The conclusion says the adjusted estimator's absolute bias is **always
smaller** than the naive estimator's for **all** `theta`. The appendix renders
this as a strict `<` inequality. The live judge paraphrase omitted the leading
factor two in the displayed scale; this audit tests the v4 source, not that
paraphrase.

The proof is a second-order delta-method approximation, denoted `≈`, followed
by a strict inequality. At `theta=1/2` the final factor in both displayed
biases is zero, so the written strict step is already not implied by that
derivation. The certificate uses the cleaner allowed endpoint `q=1`, where
the two estimators are exactly identical sample-by-sample.
