# Context compression in coding agents: SWE-agent vs OpenHands

> **Early prototype (November 2026).** This page describes the first setup: Qwen3-8B on one task, on a local
> machine with Docker. The final report does not use it. For the final experiments, start at `README.md`.

## Requirements
Linux, NVIDIA GPU with 16GB+ VRAM, Docker (user in the `docker` group), conda, uv.
Fedora only: `sudo firewall-cmd --zone=docker --add-port=8080/tcp --permanent && sudo firewall-cmd --reload`

## Setup (once)
    ./setup.sh

## Run
Terminal 1, model server (keep it running):

    conda activate vllm && scripts/serve_vllm.sh

Terminal 2, SWE-agent:

    conda activate swea
    for m in none mask custom; do scripts/run_swe_agent.sh $m; done

Terminal 2, OpenHands:

    for m in default none trunc; do scripts/run_openhands.sh $m; done

Use another task: `TASK=django__django-11099 scripts/run_openhands.sh default`

## Methods
| Scaffold | Name | What it does |
|---|---|---|
| SWE-agent | none | Full history; tool outputs capped at 3000 chars |
| SWE-agent | mask | `last_n_observations`: keep last 5 outputs, replace older ones with a note |
| SWE-agent | custom | `truncate_old_obs`: keep last 3 outputs, cut older ones to 500 chars |
| OpenHands | default | `LLMSummarizingCondenser`: LLM summarizes old history at 12k tokens |
| OpenHands | none | No condenser |
| OpenHands | trunc | `ObservationTrimCondenser`: same as SWE-agent custom, plus 3000-char cap |

## Results
OpenHands: `ext/benchmarks/.venv/bin/python scripts/oh_summary.py`
SWE-agent: token counts are in `results/swea_*/<task>/*.debug.log`

## Known issues
- vLLM kernel build fails on new GCC: `export NVCC_APPEND_FLAGS='-allow-unsupported-compiler'`
- OpenHands' critic may rerun the agent (attempt 2), which inflates time and tokens
