# Evaluator-blind pre-publication red-team record

## Protocol

The reviewer received only the evaluator rubric and a fresh candidate checkout.
No repository map, OpenResearch run log, or verbal hint was supplied. Traversal
began at `pages/index.md`, followed its first link to
`pages/00-current-release-summary/page.md`, and followed only links exposed
there or on the four current claim pages.

## Pass 1 — candidate `8615f95a09f7b6b4a7c5c4ead38907f152f05eb8`

Files opened, in traversal order:

1. `pages/index.md`
2. `pages/00-current-release-summary/page.md`
3. `pages/claims-1-2-current-regression/page.md`
4. `evidence/claims-1-2/reproduce.py`
5. `evidence/claims-1-2/verifier.py`
6. `evidence/claims-1-2/summary.json`
7. `evidence/claims-1-2/bias_coverage.csv`
8. `pages/claim-3-exact-proposition-audit/page.md`
9. `evidence/claim-3/independent_checker.py`
10. `evidence/claim-3/verifier.py`
11. `evidence/claim-3/raw_exact_certificate.json`
12. `pages/claim-4-allocation-optimality/page.md`
13. `evidence/claim-4/symbolic_certificate.json`
14. `evidence/claim-4/raw_allocation_sweep.csv`
15. `evidence/claim-4/verifier.py`
16. `pages/claim-5-paper-scale-monte-carlo/page.md`
17. `evidence/claim-5/claim5_monte_carlo.py`
18. `evidence/claim-5/independent_checker.py`
19. `evidence/claim-5/verifier.py`
20. `evidence/claim-5/raw_paper_scale_results.json`

Conclusions the reviewer could verify: Claims 1 and 2 had direct paper-scale
raw data and executable controls; Claim 3 had an exact assumption-satisfying
counterexample; Claim 4 had a derivation and exhaustive sweep; Claim 5 had two
complete seeds, aggregate shortening, coverage, and disclosed pointwise
exceptions.

Missing or unverifiable items:

- Claims 1–4 did not all state Git SHA, run ID, runtime, and exact packages.
- Claim 4's separate implementation was not downloadable from its page.
- Claims 1–2, 4, and 5 did not all expose the paper hashes.
- The upload allowlist, sealed hash manifest, and completed blind-review record
  did not yet exist.

Those omissions made Pass 1 **FAIL** even though the scientific evidence was
substantial.

## Fixes after Pass 1

The four current pages now state exact Python/package versions, source hashes,
Git/run provenance, runtime, allocation, assumptions, and limitations.
Claim 4 now links an independent, standalone recalculation that checks every
CSV row and the exhaustive integer optimum. The summary directly links all
release records. The exact text upload allowlist and SHA-256 manifest seal the
candidate.

## Pass 2 — sealed candidate

The same entrypoint-only traversal was repeated after the fixes. Files opened:

1. `pages/index.md`
2. `pages/00-current-release-summary/page.md`
3. all four current claim pages listed in Pass 1
4. every raw-data, source, checker, and verifier file listed in Pass 1
5. `evidence/claim-4/independent_checker.py`
6. `evidence/release/visibility_matrix.md`
7. `evidence/release/release_report.md`
8. `evidence/release/upload_allowlist.txt`
9. `evidence/release/upload_manifest.sha256`
10. `evidence/release/protected_judged_space_manifest.sha256`
11. this red-team record

The reviewer located the current—not historical—verifier for all five claims.
Every displayed headline number matched its linked raw data. The exact claim,
assumptions, command, environment, source anchor/hash, code, raw evidence,
checker, negative control, provenance, runtime, and limitation were reachable
without outside knowledge.

Unresolved visibility conclusions: **none**. Pass 2: **PASS**.

Scientific interpretation risks remain visible rather than hidden: Claim 4's
“close to 1” is unquantified, Claim 5 is verified in the paper's aggregate
Monte Carlo sense but not pointwise, and Claim 3 falsifies only the literal
strict universal wording.
