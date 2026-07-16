from pathlib import Path
import json,trackio
R=Path(__file__).resolve().parents[1]
trackio.init(project="judge-reporting-repro",name="cpu-two-claim-reproduction",config={"openreview_id":"VX8H2713oA","device":"cpu"},embed=False,auto_log_gpu=False,auto_log_cpu=False)
a=trackio.Artifact("judge-reporting-cpu-reproduction",type="dataset",description="Paper-scale plug-in bias Monte Carlo, exact variance regimes, independent falsification checks, tests and provenance.")
a.add_dir(R/"reproduction",name="reproduction");a.add_dir(R/"outputs",name="outputs")
for n in ("paper.pdf","claims.md","SOURCE_AUDIT.md","ENVIRONMENT.md","README.md"):a.add_file(R/n,name=n)
l=trackio.log_artifact(a,aliases=["challenge","cpu","complete"]);trackio.finish();print(json.dumps({"artifact":l.qualified_name,"files":len(l.manifest or []),"size":l.size}))

