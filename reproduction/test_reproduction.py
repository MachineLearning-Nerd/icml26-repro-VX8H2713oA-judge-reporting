import json,math
from pathlib import Path
OUT=Path(__file__).parents[1]/"outputs"
def s():return json.loads((OUT/"summary.json").read_text())
def test_claims():assert s()["claim_1"]==s()["claim_2"]=="verified"
def test_bias_correction():assert s()["max_abs_naive_bias"]>.29 and s()["max_abs_plugin_bias_interior"]<.007
def test_plugin_coverage():assert .93<s()["plugin_coverage_min_interior"] and s()["plugin_coverage_max_interior"]<.98
def test_naive_coverage_failure():assert s()["naive_under_5pct_count"]>=16
def test_qstar():assert abs(s()["q_star"]-.8535533905932737)<1e-15
def test_q09_roots():assert abs(s()["q09_lower"]-.16928108611692616)<1e-14 and abs(s()["q09_upper"]-.8307189138830738)<1e-14
def test_regime_mc():assert s()["regime_mc_agreements"]==s()["regime_mc_total"]
def test_region_expands():assert s()["favorable_width_monotone"]
