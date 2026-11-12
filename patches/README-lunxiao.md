# swe-agent-lunxiao.patch

Apply it after `swe-agent.patch`, on SWE-agent commit `3ea751c` (see `fl-swe_qwen2.5_coder_3b_instruct/setup_arc.sh`):

    git apply patches/swe-agent.patch
    git apply patches/swe-agent-lunxiao.patch

| File | Change |
|---|---|
| `sweagent/agent/history_processors.py` | `truncate_old_obs` never cuts the first observation (issue + injected context) |
| `sweagent/agent/models.py` | Fix `KeyError: 'identifier'` with `custom_tokenizer` |
| `sweagent/agent/agents.py` | `RemoteDeployment.is_alive()` takes no `timeout` argument |
| `sweagent/tools/parsing.py`, `sweagent/tools/tools.py` | New parser `function_calling_thought`: a required `thought` argument in every tool |
