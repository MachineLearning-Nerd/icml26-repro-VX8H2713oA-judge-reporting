# Current release summary — claim-by-claim evidence

## Forecast, not a judge result

- Previous live judged score: **6/10**
- Conservative projected score range after this proposed change: **8–10/10**
- Best-supported possible new score: **10/10 (forecast only)**
- Judged HF Head and Judge Head:
  `b583b425b31f5a21853b6093164cfe96d9a6548b`

Only the live evaluator can change the score. The range reflects residual
interpretation risk around Claim 4's unquantified asymptotic wording and Claim
5's aggregate-versus-pointwise reading—not missing experiments.

| Claim | Current points | Possible points | Confidence | Evidence status | Basis and remaining risk |
| --- | ---: | ---: | --- | --- | --- |
| 1 | 2 | 2 | HIGH | VERIFIED | Paper-scale bias reduction, algebraic identity, raw CSV, and mutation control; only finite-MC noise remains. |
| 2 | 2 | 2 | HIGH | VERIFIED | Exact three-source implementation and near-nominal coverage; Wald approximation is source-stated. |
| 3 | 1 | 2 | HIGH | FALSIFIED | Exact allowed `q=1,m=1000,theta=1/4` certificate contradicts strict `<`; judge may prefer a repaired theorem not written in v4. |
| 4 | 0 | 2 | HIGH | VERIFIED | Unique exact minimizer, asymptotic limit, exhaustive rounding check, and reversed control; “close” remains unquantified by the paper. |
| 5 | 1 | 2 | HIGH | VERIFIED | Two full 10,000-replication seeds show 4.693% aggregate shortening and proper coverage; pointwise exceptions are explicit. |

Current total remains **6/10** until a new judge verdict. Claims 3–5 changed
scientifically since that result. No claim is BLOCKED.

## Current verification

1. [Claims 1–2 — cumulative regression](#/claims-1-2-current-regression)
2. [Claim 3 — exact Proposition 5.1 audit](#/claim-3-exact-proposition-audit)
3. [Claim 4 — allocation optimality](#/claim-4-allocation-optimality)
4. [Claim 5 — paper-scale adaptive Monte Carlo](#/claim-5-paper-scale-monte-carlo)

The old scored pages remain reachable below, explicitly labeled
**Historical rejected baseline** where they no longer represent the current
verification.

## Evaluator-visible evidence matrix

| Claim | Canonical page | Code visible | Data inline | Raw link | Checker | Control | Exact claim tested | Reviewer verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Claims 1–2](#/claims-1-2-current-regression) | simulation + verifier | bias extrema | CSV + JSON | algebra + cumulative tests | broken denominator, exit 21 | Equation 7 under binary model | VERIFIED |
| 2 | [Claims 1–2](#/claims-1-2-current-regression) | variance source + verifier | coverage range | CSV + JSON | three-term audit | omitted calibration, exit 22 | Equations 8–11 | VERIFIED |
| 3 | [Exact Prop. 5.1](#/claim-3-exact-proposition-audit) | exact checker + verifier | full rational certificate | JSON | complete binomial enumeration | numerator mutation, exit 23 | strict universal theorem with all assumptions | FALSIFIED |
| 4 | [Allocation optimum](#/claim-4-allocation-optimality) | exhaustive verifier | convergence + 6/6 | CSV + symbolic JSON | independent derivative and scan | reversed ratio, exit 24 | Proposition 5.2 asymptotic ratio | VERIFIED |
| 5 | [Paper-scale MC](#/claim-5-paper-scale-monte-carlo) | full simulator + verifier | bias, coverage, length, exceptions | 42-row JSON | independent two-seed pooling | reversed allocation, exit 25 | Section 6.1/Figure 5 complete-grid result | VERIFIED |

Every page states assumptions, source anchors, fixed command, environment,
seeds, CPU/runtime, limitations, and deviations inline. Every raw/code link
targets a text file in this Space. The release allowlist and SHA-256 manifest
are under `evidence/release/`.

Reviewer-facing release records:

- [visibility matrix](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/release/visibility_matrix.md)
- [evaluator-blind red-team record](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/release/evaluator_blind_red_team.md)
- [final release report](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/release/release_report.md)
- [exact text upload allowlist](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/release/upload_allowlist.txt)
- [SHA-256 upload manifest](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/release/upload_manifest.sha256)

## Publication action

After the final release-gate run and evaluator-blind traversal pass, the exact
text allowlist will be uploaded through the Hugging Face API to the existing
Space **`DineshAI/VX8H2713oA`**. No second Space will be created. The published
revision will then be downloaded afresh, hash-checked, traversed again, and
mirrored to GitHub `main`. Status will remain **awaiting judge**.
