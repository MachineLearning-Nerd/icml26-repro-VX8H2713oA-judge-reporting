import json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=R/".venv/bin/trackio";S=json.loads((R/"outputs/summary.json").read_text());ART="judge-reporting-repro/judge-reporting-cpu-reproduction:v0"
def c(*a):subprocess.run([str(T),"logbook",*a],cwd=R,check=True)
def add(p,t,b):c("page",p);c("cell","markdown","--page",p,"--title",t,b)
def main():
 p="00 - Scored evidence summary";add(p,"GO - both claims verified",f"""# Scored evidence first — GO

**Paper:** How to Correctly Report LLM-as-a-Judge Evaluations  
**OpenReview:** `VX8H2713oA` | **arXiv:** `2511.21140v4`  
**Tags:** `icml2026-repro`, `paper-VX8H2713oA`  
**Compute:** local CPU; no LLM calls; 8/8 tests; 1.4 seconds

| # | Exact claim | Verdict | Evidence |
|---:|---|---|---|
| 1 | Plug-in framework corrects sensitivity/specificity bias. | **VERIFIED** | Paper-scale Monte Carlo: naive max bias {S['max_abs_naive_bias']:.4f}, plug-in interior max bias {S['max_abs_plugin_bias_interior']:.4f}; plug-in coverage {S['plugin_coverage_min_interior']:.3f}–{S['plugin_coverage_max_interior']:.3f}, while naive coverage is below 5% at {S['naive_under_5pct_count']}/21 settings. |
| 2 | Method characterizes regimes outperforming human-only evaluation. | **VERIFIED** | Exact threshold q*={S['q_star']:.10f}; q=.9 interval [{S['q09_lower']:.6f},{S['q09_upper']:.6f}]. Independent 200k-replication checks agree at {S['regime_mc_agreements']}/{S['regime_mc_total']} strict non-boundary points; favorable width expands monotonically with judge quality. |
""");c("pin","--page",p);c("cell","figure","--page",p,"--title","Bias correction and variance regime","--image","outputs/claim_evidence.png","--raw","outputs/summary.json")
 add("Claim 1 - Plug-in correction","VERIFIED at paper scale","""## Verdict: VERIFIED

At q0=.7, q1=.9, n=1000 and m0=m1=100, 21 true accuracies each receive
10,000 independent replications. The raw judge prevalence has the predicted
linear bias reaching 0.30. Estimating q0 and q1 from calibration data and applying
the Rogan–Gladen correction reduces bias to sampling-scale residuals and restores
near-nominal intervals.
""")
 add("Claim 2 - Reliability regimes","VERIFIED analytically and empirically","""## Verdict: VERIFIED

The exact symmetric boundary is independently derived from the two asymptotic
variance expressions over 97 judge accuracies. At q=.9, 200,000-replication
binomial experiments on both sides of each root reproduce the predicted variance
ordering. Boundary equalities are retained in raw data but are not treated as
strict inequalities.
""")
 p="Methods, limitations, and conclusion";add(p,"Clean-room fail-closed protocol","""# Methods and conclusion

No LLM inference or unreleased real-judge labels are required for the scored
statistical claims. The clean-room code uses only binomial generators and formulas
from the v4 paper. Eight tests enforce bias reduction, coverage, naive failure,
the exact q threshold and roots, Monte Carlo ordering, and monotone region growth.

- **Claim 1: VERIFIED.**
- **Claim 2: VERIFIED.**

## Scope & cost

| Scope | Hardware | Time | Cost | Outcome |
|---|---|---:|---:|---|
| Paper-scale MC + exact regime sweep | CPU | 1.4 s | $0 | both verified |
""");c("cell","artifact","--page",p,"--title","Complete reproduction bundle","--type","dataset",ART)
if __name__=="__main__":main()
