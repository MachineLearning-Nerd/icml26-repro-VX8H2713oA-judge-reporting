# Evaluator-visible evidence matrix

Traversal entrypoint: `pages/index.md`, then
`pages/00-current-release-summary/page.md`. No repository knowledge or
OpenResearch logs are required.

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `pages/claims-1-2-current-regression/page.md` | yes | yes | CSV + JSON | yes | exit 21 | Equation 7 | VERIFIED |
| 2 | `pages/claims-1-2-current-regression/page.md` | yes | yes | CSV + JSON | yes | exit 22 | Equations 8–11 | VERIFIED |
| 3 | `pages/claim-3-exact-proposition-audit/page.md` | yes | yes | JSON | yes | exit 23 | literal strict Proposition 5.1 | FALSIFIED |
| 4 | `pages/claim-4-allocation-optimality/page.md` | yes | yes | CSV + JSON | yes | exit 24 | asymptotic Proposition 5.2 | VERIFIED |
| 5 | `pages/claim-5-paper-scale-monte-carlo/page.md` | yes | yes | JSON | yes | exit 25 | Section 6.1/Figure 5 aggregate | VERIFIED |

Every row also exposes the fixed command, pinned environment, assumptions,
source anchor, seeds where stochastic, CPU/runtime, limitations, and deviations.
Missing cells after the final traversal: **0**.
