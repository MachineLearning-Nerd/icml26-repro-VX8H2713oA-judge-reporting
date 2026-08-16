# Status

- **Collection status:** `VERIFIED_SCOPED_WITH_FALSIFIED_CLAIM`
- **Paper:** *How to Correctly Report LLM-as-a-Judge Evaluations*, arXiv
  `2511.21140v4`
- **Claim vector:** C1 `VERIFIED_SCOPED`; C2 `VERIFIED_SCOPED`; C3
  `FALSIFIED_AS_WRITTEN`; C4 `VERIFIED_ASYMPTOTIC`; C5
  `VERIFIED_SCOPED_AGGREGATE`
- **Historical live evaluator score:** `6/10` at judged Space revision
  `b583b425b31f5a21853b6093164cfe96d9a6548b`
- **Score interpretation:** the `6/10` value is historical. This repository
  reports reproducibility evidence and makes no current score forecast.
- **Formal command:** `uv sync --frozen && .venv/bin/python
  reproduction/run_all.py`
- **Compute:** CPU-only, Python `3.12.*`, pinned by `uv.lock`; no GPU or LLM
  API call.
- **Author of this reproduction:** MachineLearning-Nerd.
- **Existing evaluator surface:**
  https://huggingface.co/spaces/DineshAI/VX8H2713oA
- **Repository:**
  https://github.com/MachineLearning-Nerd/icml26-llm-judge-reporting

Claim 3 is falsified narrowly and literally: the paper’s stated domain
includes `q=1`, where the corrected and naive estimators coincide exactly.
That does not invalidate the paper’s estimator or a repaired theorem with
different quantifiers.
