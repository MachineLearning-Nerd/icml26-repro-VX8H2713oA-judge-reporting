# Final release report

- Previous live judged score: `6/10`
- Conservative projected score range after the proposed change: `8–10/10`
- Best-supported possible new score: `10/10` — **forecast, not a judge result**

| Claim | Current points | Possible points | Confidence | Evidence status | Basis and remaining risk |
| --- | ---: | ---: | --- | --- | --- |
| 1 | 2 | 2 | HIGH | VERIFIED | Direct Equation 7 identity, paper-scale raw data, fail-closed mutation; finite MC noise only. |
| 2 | 2 | 2 | HIGH | VERIFIED | All three variance sources implemented; coverage near 95%; Wald approximation is paper-stated. |
| 3 | 1 | 2 | HIGH | FALSIFIED | Exact allowed `q=1` certificate contradicts strict universal `<`; evaluator may mentally repair the theorem. |
| 4 | 0 | 2 | HIGH | VERIFIED | Unique minimizer, asymptotic limit, 6/6 exhaustive integer matches; “close” is unquantified. |
| 5 | 1 | 2 | HIGH | VERIFIED | Two full seeds, 4.693% aggregate shortening, correct coverage and control; pointwise exceptions are disclosed. |

Current total score remains **6/10**. The conservative projected total is
**8–10/10** and the best-supported possible total is **10/10**, pending the
live evaluator. Claims 3, 4, and 5 changed since the previous verdict. No
claim remains BLOCKED.

## Experiment tree and winning evidence

The tree is a stacked chain:

`frozen baseline → exact Claim 3 → Claim 4 optimum → Claim 5 generation →
Claim 5 frozen evidence → evaluator-visible release candidate`.

Scientific winning branch:
`orx/claim-5-frozen-evidence-and-independent-checker`, Git
`91abd1e7ad99dd4c274ad8809b14d3df877746b5`.

Release branch: `orx/evaluator-visible-release-candidate`. The fixed command
on every node is:

```text
uv sync --frozen && .venv/bin/python reproduction/run_all.py
```

## Claim results

- Claim 1: **VERIFIED** — naive max absolute bias 0.300126 versus plug-in
  interior max 0.005843.
- Claim 2: **VERIFIED** — interior coverage 0.9363–0.9617 with test, `m0`,
  and `m1` variance contributions.
- Claim 3: **FALSIFIED** — at allowed `q=1,m=1000,theta=1/4`,
  `theta_hat=p_hat` exactly and both biases are zero.
- Claim 4: **VERIFIED** — paper ratio is the exact minimizer's approach-to-one
  limit; rounded allocation matches exhaustive optimum at 6/6 near-one points.
- Claim 5: **VERIFIED** — mean length 0.200268 equal versus 0.190870 adaptive,
  a 4.693% reduction; adaptive is significantly longer at pooled
  `theta=.55,.60`, which is stated everywhere.

## Compute and cost

All formal work used Hugging Face `cpu-upgrade` (8 vCPU, 32 GB, 50 GB);
scientific demand was estimated at one core. Successful cumulative runners
took 6.45–8.97 seconds after setup. Before the final release-gate run, five
successful billed minutes cost about `$0.0025`; including the failed image
probe gives `$0.0030`. The final release-gate minute will add approximately
`$0.0005`. No GPU or LLM API was used.

## Evidence paths

- `evidence/claims-1-2/` — simulation, raw CSV/JSON, verifier
- `evidence/claim-3/` — exact certificate, checker, verifier
- `evidence/claim-4/` — symbolic certificate, exhaustive sweep, verifier
- `evidence/claim-5/` — full simulator, 42-row raw JSON, checker, verifier
- `evidence/release/` — visibility matrix, protected manifest, blind review,
  text allowlist, upload manifest, and this report

## Historical safety and publication

The protected judged revision is
`DineshAI/VX8H2713oA@b583b425b31f5a21853b6093164cfe96d9a6548b`.
Its 18-path file set is a subset of the candidate; 16 immutable historical
files remain byte-identical, while only navigation files `logbook.json` and
`pages/index.md` change additively.

The exact publication action is a text-only Hugging Face API commit, using
`evidence/release/upload_allowlist.txt` and
`evidence/release/upload_manifest.sha256`, to the existing Space
`DineshAI/VX8H2713oA`. No second Space will be created. The revision will then
be downloaded, hash-checked, traversed from `pages/index.md`, marked awaiting
judge, and mirrored to GitHub `main`.
