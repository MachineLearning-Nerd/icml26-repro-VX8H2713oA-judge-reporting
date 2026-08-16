# Source and provenance manifest

## Paper source

| Field | Value |
| --- | --- |
| Title | *How to Correctly Report LLM-as-a-Judge Evaluations* |
| Authors | Chungpa Lee; Thomas Zeng; Jongwon Jeong; Jy-yong Sohn; Kangwook Lee |
| Version | arXiv `2511.21140v4` |
| Paper URL | https://arxiv.org/abs/2511.21140 |
| Retrieval date | 2026-07-26 |
| PDF SHA-256 | `6ab274474e536811445aa2fe4d472abec2bcbd08513c42b598240317abbaa63c` |
| arXiv source SHA-256 | `725428d9b37c61591d82ae0cfc86766ccd937fc37f6a7eb7ba04103b18a6c019` |
| ar5iv HTML SHA-256 | `6d22183e10123a4b6d4c141dd3858df07434874919fd84d7ce0280272e4fd98b` |

The pinned PDF is [`paper.pdf`](paper.pdf). The claim-specific source audit
files repeat the relevant anchors and hashes.

## Authors’ implementation

- Repository: https://github.com/UW-Madison-Lee-Lab/LLM-judge-reporting
- Inspected commit: `082884d075188bed2f2645234fa2cc3050a517c5`
- Role: source and implementation comparison only; this repository’s
  reproduction code and verdicts are independent.

## Local reproduction provenance

- Environment manager: `uv`
- Python: `3.12.*`
- Exact resolution: [`uv.lock`](uv.lock)
- Formal compute: Hugging Face `cpu-upgrade` (8 vCPU, 32 GB, 50 GB)
- Scientific process: single-process CPU
- External API use during reproduction: none
- Fixed command: `uv sync --frozen && .venv/bin/python reproduction/run_all.py`
- Historical judged Space: `DineshAI/VX8H2713oA`, revision
  `b583b425b31f5a21853b6093164cfe96d9a6548b`

## Evidence locations

- Claim contracts and source audits: `.openresearch/artifacts/claim-*/`
- Generated Claim 1–2 outputs: `outputs/`
- Paper-scale Claim 5 raw results: `.openresearch/artifacts/claim-5/`
- Evaluator-visible mirror: `.trackio/logbook/evidence/`
- Release allowlist and hashes: `.openresearch/release/` and
  `.trackio/logbook/evidence/release/`
