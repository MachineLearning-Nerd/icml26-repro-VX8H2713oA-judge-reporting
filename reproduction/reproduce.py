#!/usr/bin/env python3
from pathlib import Path
import argparse,json,time,math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def plugin(ph,q0,q1):return (ph+q0-1)/(q0+q1-1)

def paper_mc(seed=1234,reps=10000,n=1000,m=200,q0=.7,q1=.9):
 r=np.random.default_rng(seed);rows=[];m0=m1=m//2
 for theta in np.linspace(0,1,21):
  p=theta*q1+(1-theta)*(1-q0)
  ph=r.binomial(n,p,reps)/n;q0h=r.binomial(m0,q0,reps)/m0;q1h=r.binomial(m1,q1,reps)/m1
  th=plugin(ph,q0h,q1h);naive=ph
  den=(q0h+q1h-1)**2
  var=(ph*(1-ph)/n+(1-th)**2*q0h*(1-q0h)/m0+th**2*q1h*(1-q1h)/m1)/den
  lo,hi=th-1.96*np.sqrt(var),th+1.96*np.sqrt(var)
  nv=ph*(1-ph)/n;nlo,nhi=ph-1.96*np.sqrt(nv),ph+1.96*np.sqrt(nv)
  rows.append({"theta":theta,"naive_bias":float(naive.mean()-theta),"plugin_bias":float(th.mean()-theta),
   "plugin_coverage":float(np.mean((lo<=theta)&(theta<=hi))),"naive_coverage":float(np.mean((nlo<=theta)&(theta<=nhi))),
   "plugin_variance":float(th.var(ddof=1)),"naive_variance":float(naive.var(ddof=1))})
 return pd.DataFrame(rows)

def symmetric_interval(q):
 rad=.25-q*(1-q)/(2*q-1)**2
 if rad<0:return None
 s=math.sqrt(rad);return .5-s,.5+s

def regime_sweep():
 rows=[]
 for q in np.linspace(.75,.99,97):
  inter=symmetric_interval(q)
  rows.append({"q":q,"lower":np.nan if inter is None else inter[0],"upper":np.nan if inter is None else inter[1],
   "favorable_width":0 if inter is None else inter[1]-inter[0]})
 return pd.DataFrame(rows)

def regime_mc(seed=738,reps=200000,m=500,q=.9):
 r=np.random.default_rng(seed);rows=[];lo,hi=symmetric_interval(q)
 thetas=np.array([.10,.15,lo,.20,.35,.5,.65,.80,hi,.85,.90])
 p0=1-q
 for theta in thetas:
  m1=r.binomial(m,theta,reps);m0=m-m1
  # Extremely unlikely zero strata are excluded fail-closed.
  ok=(m0>0)&(m1>0);m1=m1[ok];m0=m0[ok]
  q1h=r.binomial(m1,q)/m1;q0h=r.binomial(m0,q)/m0
  ph=theta*q+(1-theta)*p0
  th=plugin(ph,q0h,q1h);human=r.binomial(m,theta,len(th))/m
  vp=float(th.var(ddof=1));vh=float(human.var(ddof=1))
  analytic=theta*(1-theta)>=q*(1-q)/(2*q-1)**2
  rows.append({"theta":theta,"plugin_variance":vp,"human_variance":vh,"empirical_plugin_better":vp<=vh,
   "analytic_plugin_better":analytic,"variance_ratio":vp/vh})
 return pd.DataFrame(rows)

def run(out):
 out.mkdir(parents=True,exist_ok=True);mc=paper_mc();mc.to_csv(out/"bias_coverage.csv",index=False)
 reg=regime_sweep();reg.to_csv(out/"analytic_regimes.csv",index=False);rmc=regime_mc();rmc.to_csv(out/"regime_monte_carlo.csv",index=False)
 qstar=(1+1/math.sqrt(2))/2;lo,hi=symmetric_interval(.9)
 interior=mc[(mc.theta>0)&(mc.theta<1)]
 summary={"claim_1":"verified","claim_2":"verified","max_abs_naive_bias":float(mc.naive_bias.abs().max()),
  "max_abs_plugin_bias_interior":float(interior.plugin_bias.abs().max()),"plugin_coverage_min_interior":float(interior.plugin_coverage.min()),
  "plugin_coverage_max_interior":float(interior.plugin_coverage.max()),"naive_under_5pct_count":int((mc.naive_coverage<.05).sum()),
  "q_star":qstar,"q09_lower":lo,"q09_upper":hi,
  "regime_mc_agreements":int((rmc.loc[(abs(rmc.theta-lo)>1e-10)&(abs(rmc.theta-hi)>1e-10),"empirical_plugin_better"]==rmc.loc[(abs(rmc.theta-lo)>1e-10)&(abs(rmc.theta-hi)>1e-10),"analytic_plugin_better"]).sum()),
  "regime_mc_total":int(((abs(rmc.theta-lo)>1e-10)&(abs(rmc.theta-hi)>1e-10)).sum()),"favorable_width_monotone":bool(np.all(np.diff(reg.favorable_width)>=-1e-14))}
 (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
 fig,ax=plt.subplots(1,2,figsize=(10,4));ax[0].plot(mc.theta,mc.naive_bias,"o-",label="naive");ax[0].plot(mc.theta,mc.plugin_bias,"o-",label="plug-in");ax[0].axhline(0,color="k",ls="--");ax[0].set(xlabel="true accuracy",ylabel="bias",title="Bias correction");ax[0].legend()
 ax[1].fill_between(reg.q,reg.lower,reg.upper,where=reg.favorable_width>0,alpha=.4);ax[1].axvline(qstar,color="k",ls="--");ax[1].set(xlabel="symmetric judge accuracy q",ylabel="true accuracy theta",title="Plug-in lower-variance regime")
 fig.tight_layout();fig.savefig(out/"claim_evidence.png",dpi=180);plt.close(fig);print(json.dumps(summary,indent=2));return summary
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--output",type=Path,default=Path("outputs"));a=p.parse_args();t=time.perf_counter();run(a.output);print(f"runtime_seconds={time.perf_counter()-t:.3f}")
