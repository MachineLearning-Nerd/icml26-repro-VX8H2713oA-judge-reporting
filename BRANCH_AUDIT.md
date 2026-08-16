# Branch audit

The repository was created by a sequence of OpenResearch experiments. The
old names describe how the work was produced; the final names describe what a
reader will find there. All final branches are published from the same
paper-first history after attribution normalization.

| Old source branch | Source tip before normalization | Final branch | Reader-facing purpose |
| --- | --- | --- | --- |
| `main` | `6db0d287128ddc926d199c630a8c1ba16f8e1b5c` | `main` | Complete public landing page and release surface. |
| `orx/frozen-judged-baseline` | `d99309bfbd606755a9af053112f0339cb2ee0a32` | `baseline/judged-6-of-10` | Frozen historical baseline, environment lock, and first cumulative runner. |
| `orx/claim-3-exact-proposition-audit` | `ebebf0798fd50c879ec99179c5d54a0b4d5356c2` | `audit/claim-3-falsification` | Exact certificate showing why the literal strict Proposition 5.1 statement fails. |
| `orx/claim-4-allocation-optimality-certificate` | `7930e3bbfb92408a68e55aef84157793b58638a0` | `audit/claim-4-optimality` | Symbolic minimizer, asymptotic limit, and exhaustive integer sweep. |
| `orx/claim-5-paper-scale-adaptive-monte-carlo` | `e98a83994d7360c44cb7611c73aec999781d7425` | `experiment/claim-5-paper-scale` | Paper-scale Monte Carlo generation for adaptive allocation. |
| `orx/claim-5-frozen-evidence-and-independent-checker` | `91abd1e7ad99dd4c274ad8809b14d3df877746b5` | `audit/claim-5-frozen-evidence` | Frozen two-seed result and independent checker. |
| `orx/evaluator-visible-release-candidate` | `6db0d287128ddc926d199c630a8c1ba16f8e1b5c` | `release/evaluator-visible` | Release assembly, report, notebook, and visibility gates. |

The old `orx/*` refs are intentionally removed after the new refs are
published. Their source tips are preserved here so the experiment lineage is
auditable without retaining ambiguous branch names.

## Branch invariants

- `main` is the default branch and contains the complete documentation and
  evidence surface.
- Every non-main branch is a readable baseline, audit, experiment, or release
  role; none is an opaque execution-system name.
- A branch’s role is descriptive only; a claim verdict is defined by the
  claim contract and persisted evidence, not by the branch label.
- The final branch inventory is checked by `verify_final.py` and against the
  GitHub API after publication.
