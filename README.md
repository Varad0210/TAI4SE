# TAI4SE

## Fault localization smoke test: SWE-bench (2) + AIFaultBench (2)

Small-model fault localization across two benchmarks, with one shared metric
so the numbers are comparable to the rest of the group's SWE-bench results.

## What is here

| file | does |
|---|---|
| `common.py` | The shared contract: prompt, gold-label extraction, prediction extraction, metrics, record schema. **Unit-tested.** |
| `test_common.py` | 45 tests over the scoring logic. Run this after any edit. |
| `preflight.py` | Environment check tuned for Apple Silicon. Run first. |
| `pick_swebench.py` | Choose 2 contrasting instances, emit gold labels. |
| `prep_aifaultbench.py` | Download, inspect metadata, verify repros, build gold labels. |
| `run_aifaultbench.py` | Drive the OpenHands SDK over AIFaultBench bugs. |
| `collect_swebench.py` | Convert `swebench-infer` output into the shared schema. |
| `score_fl.py` | Score everything, emit `summary.md`. |
| `llm_config/qwen.json` | OpenHands LLM config for the local Ollama model. |
| `fl_colab.ipynb` | Clean Colab template: one AIFaultBench bug, end to end on a T4 GPU. |
| `fl_colab_run_bug003_7b.ipynb` | That notebook **with outputs** from the first run (see Results). |

Not committed: `work/` (the ~100 MB AIFaultBench download; recreate it with
`python3 prep_aifaultbench.py fetch`).

## Results so far

One run so far, done in Colab (`fl_colab_run_bug003_7b.ipynb`). The local
scripts have not been run yet, so `work/results/summary.md` does not exist.

| | |
|---|---|
| Model | `qwen2.5-coder:7b`, served as `qwen-fl` (num_ctx 32768, temp 0) on a T4 |
| Tool-call probe | **Failed**: the model wrote the tool call as prose JSON instead of a real `tool_calls` entry |
| Bug | AIFaultBench #003, `tensorflow/models` issue [#13495](https://github.com/tensorflow/models/issues/13495), fix commit `4e74629` |
| Reproduces? | Yes |
| Ground truth | 5 files in `official/vision/dataloaders/` (`classification_input.py`, `maskrcnn_input.py`, `retinanet_input.py`, `tf_example_label_map_decoder.py`, `utils.py`) |
| Agent report (explicit) | Missing: no `fault_report.json` was written |
| Agent edits (implicit) | Only `requirements.txt` (it tried to pin `tensorflow==2.14.0`, which failed to install) |
| file@1 / file@5 / line@5 | 0 / 0 / 0 for both explicit and implicit |
| Fixed | No |

Interpretation: there was no usable report, and the edits missed every
gold file. This most likely shows the 7B model failing to produce the
expected output format and to call tools, not a reasoning failure. The
agent spent its budget fighting the environment instead of localizing.

Caveat: #003 is a Deep Learning (TensorFlow) bug, which this README advises
against below. Next steps: rerun the same bug with `qwen2.5-coder:14b`, then
try a bug from the AI Tooling / Agentic list (e.g. 645–659).

## Read this before you start


**Ollama serves at `num_ctx=4096` by default** regardless of what the model
supports. An agent trajectory blows past that in a few tool calls and the
failure is silent — the model just starts forgetting the task. Build a
large-context variant before anything else:

```bash
cat > Modelfile <<'EOF'
FROM qwen2.5-coder:14b-instruct-q4_K_M
PARAMETER num_ctx 32768
PARAMETER temperature 0.0
EOF
ollama create qwen-fl -f Modelfile
```

**SWE-bench eval images are linux/amd64.** On arm64 they run under qemu
emulation: slow, and some test suites break outright. AIFaultBench needs no
Docker images at all, which is why it is the one that works locally. If
SWE-bench emulation proves unworkable, run those two instances on a cloud
x86 box and keep AIFaultBench on the laptop — nothing in the scoring
depends on where a run happened.

## Sequence

### 0. Preflight

```bash
pip install datasets huggingface_hub
python3 test_common.py                      # 45 tests, must pass
python3 preflight.py qwen-fl                # fix everything it flags
```

The tool-calling probe is the one that decides whether this is viable at
all. If the 14B model cannot emit a clean tool call, set
`native_tool_calling: false` in `llm_config/qwen.json` and note it.

### 1. AIFaultBench — do this first

It runs natively and has no image builds, so it is where you find out
whether the agent loop works before spending hours on emulated Docker.

```bash
python3 prep_aifaultbench.py fetch
python3 prep_aifaultbench.py inspect            # <- READ THE OUTPUT
python3 prep_aifaultbench.py verify 012 047     # use ids inspect suggested
```

(`012 047` here and below are placeholders. Substitute the ids you pick.)

`inspect` answers the make-or-break question: **does AIFaultBench ship a
reference fix?** It advertises fault localization as a use case but is not
documented as including gold patches. If there is none, `inspect` prints
the GitHub links so you can recover the fixing commit by hand — entirely
tractable for two bugs. Save each as `work/aifaultbench/gold/<id>.patch`,
then:

```bash
python3 prep_aifaultbench.py make-gold
python3 run_aifaultbench.py --bugs 012 047 --model openai/qwen-fl
```

Pick bugs from **AI Tooling** or **Agentic AI** first. Deep Learning bugs
often want torch builds that are painful on arm64.

### 2. SWE-bench

```bash
python3 pick_swebench.py --list
python3 pick_swebench.py --easy <id> --hard <id>
```

Take one single-file/single-hunk instance and one multi-file instance. The
easy one gives unambiguous ground truth, so a miss is a real miss; the hard
one shows whether the model knows to look broadly. Prefer light repos
(sympy, requests, pylint) over heavy ones (django, matplotlib) — image
builds are smaller and test suites start faster, which matters a lot under
emulation.

Then, in your clone of `OpenHands/benchmarks`:

```bash
git submodule update --init --recursive && make build
cp <this>/llm_config/qwen.json .llm_config/
uv run validate-cfg .llm_config/qwen.json

uv run python -m benchmarks.swebench.build_images \
  --dataset princeton-nlp/SWE-bench_Verified --split test \
  --image ghcr.io/openhands/eval-agent-server --target source-minimal

uv run swebench-infer .llm_config/qwen.json \
  --dataset princeton-nlp/SWE-bench_Verified --split test \
  --select <path>/work/swebench/instances.txt \
  --workspace docker --num-workers 1 \
  --max-iterations 50 --n-critic-runs 1
```

Cap iterations. The defaults (200 iterations, 3 critic runs, no conversation
timeout) let a single instance run over an hour or hang indefinitely if the
agent starts an interactive program, and a 14B model burns iterations faster
than Sonnet does. Set `CONVERSATION_TIMEOUT` too.

Record the SDK submodule SHA (`git -C vendor/software-agent-sdk rev-parse
--short HEAD`). Benchmarks/SDK version compatibility is explicitly fragile,
and your teammates should be on the same commit.

```bash
python3 collect_swebench.py --eval-dir <eval_outputs> --model openai/qwen-fl
```

### 3. Score

```bash
python3 score_fl.py
open work/results/summary.md
```

## The metric contract

Propose this to the group; it is the only thing making four runs comparable
to anyone else's numbers.

- **Ground truth**: the `(file, line-span)` set touched by the gold patch,
  expressed in *pre-fix* file coordinates, since that is the code the agent
  is localizing in. Test-file changes excluded on both sides.
- **Prediction, two modes from one run**:
  - *explicit* — the agent's `fault_report.json`
  - *implicit* — where the agent actually edited, per its diff, whether or
    not the fix is correct
- **Metrics**: `file_acc@k`, `file_all@k`, `line_acc@k` (±5 lines),
  `mrr_file`.
- **Path matching** is segment-suffix based, so repo-relative and
  container-absolute paths compare equal. Deliberately lenient: scoring a
  correct answer as a miss over a directory prefix is much worse than the
  reverse.

Stated caveat: the gold patch is one valid fix site, not the only one, so
line-level numbers are a lower bound.

## What to present

Not a pass rate — at n=4 that is noise. Present:

1. **Whether the harness runs at all** with a local 14B model, and exactly
   where it broke. This is the environment-rate question and it is the real
   deliverable.
2. **The decomposition** `score_fl.py` prints: never located / visited the
   gold file but did not identify it / localized but did not fix / fixed.
   This is what tells the group whether small models fail at *finding* or
   at *fixing*.
3. **Explicit vs implicit gap** — how often the model could not emit valid
   JSON while still editing roughly the right place.
4. **Cost per instance**, which decides whether a 50-instance run is
   feasible next.

## Known soft spots

- `run_aifaultbench.py`'s SDK adapters (`_make_conversation`,
  `_extract_trajectory`) introspect rather than assume, because the Agent
  SDK's signatures move. If one fails, the error names the real signature;
  fix it in that one place.
- `_extract_trajectory` matches events structurally rather than by class
  name. Check `gold_file_ever_opened` against one trajectory by hand before
  you trust the column.
- `collect_swebench.py` scans for result objects rather than assuming a
  path, because the benchmarks repo is mid-migration from V0 to V1. Use
  `--debug` if it finds nothing.
