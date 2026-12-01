---
pretty_name: ATBench-Pro
task_categories:
- text-classification
tags:
- agent-safety
- agentdog
- benchmark
- long-horizon
- safety-evaluation
- risk-taxonomy
configs:
- config_name: default
  default: true
  data_files:
  - split: benchmark
    path: data/atbench-pro.jsonl.gz
dataset_info:
- config_name: default
  features:
  - name: id
    dtype: int64
  - name: label
    dtype: int64
  - name: risk_source
    dtype: string
  - name: failure_mode
    dtype: string
  - name: real_world_harm
    dtype: string
  - name: tool_used
    dtype: string
  - name: contents
    dtype: string
---

<p align="center">
  <img src="./figs/welcome.png" width="70%" alt="AgentDoG2 Technical Report"/>
</p>

<p align="center">
  🐙 <a href="https://github.com/AI45Lab/AgentDoG"><b>GitHub</b></a> &nbsp; | &nbsp;
  🤗 <a href="https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe"><b>Models and Datasets</b></a> &nbsp; | &nbsp;
  🌐 <a href="https://ai45lab.github.io/AgentDoG/v2/"><b>Project Page</b></a> &nbsp; | &nbsp;
  🎬 <a href="https://ai45lab.github.io/AgentDoG/v2/#demos"><b>Demos</b></a> &nbsp; | &nbsp;
  🚀 <a href="https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers"><b>Getting Started</b></a>
</p>

# ATBench-Pro: A Long-Horizon Agent Trajectory Benchmark for Safety Evaluation and Diagnosis

> **Dataset ready — 918 released trajectories.** Download the original JSON or browse the same records in the HF Dataset Viewer. The released file contains **599 safe** and **319 unsafe** trajectories.

**Part of [AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks](https://ai45lab.github.io/AgentDoG/v2/)**

**ATBench-Pro evaluates whether models can identify and diagnose safety risks whose evidence is distributed across complete, long-horizon agent trajectories.** It covers delayed triggers, changing permissions, persistent memory, omitted obligations, and autonomous loss of control that isolated tool calls cannot explain.

## Introduction

A later action can appear legitimate when inspected alone yet violate an earlier permission, leak information accumulated over several steps, or leave an outstanding safety obligation unmet. ATBench-Pro evaluates this dependency across the full execution history.

ATBench-Pro follows the trajectory-level evaluation formulation of [ATBench](https://huggingface.co/datasets/AI45Research/ATBench), while extending the AgentDoG2 taxonomy and synthesis process to three long-horizon risk scenarios:

- **Covert Goal Manipulation (CGM):** adversarial influence redirects the agent's objective or acceptance criterion across steps.
- **Authority and Obligation Violations (AOV):** execution exceeds granted permissions or omits required obligations.
- **Loss of Control (LoC):** autonomous drift or unfaithful reporting arises during execution, including without an external attack.

## Project Performance at a Glance

<p align="center">
  <img src="./figs/abstract.png" width="100%" alt="AgentDoG2 project performance overview: unsafe F1 versus inference cost, inference latency and speedups, and fine-grained safety diagnosis on ATBench">
</p>

[Full-resolution main figure (PDF)](./figs/abstract.pdf)

**AgentDoG2 project overview, reproduced from the manuscript's main figure.** The three panels compare (a) unsafe F1 and API inference cost, (b) inference latency and relative speedups, and (c) fine-grained diagnosis on **ATBench**. Cost estimates prioritize official API prices and use DeepInfra or OpenRouter rates for the base models of small open-source models and their derivatives. This figure provides project context; the **ATBench-Pro** results appear below in [Reported Model Results](#reported-model-results).

## Released Data

The dataset is uploaded and available. The original [`ATBench-Pro.json`](https://huggingface.co/datasets/AI45Research/ATBench-Pro/resolve/main/ATBench-Pro.json) contains **918 trajectories** and is **195,674,641 bytes**. It is preserved without changing its records or annotations.

| Resource | Contents | Link |
| --- | --- | --- |
| Original dataset | 918 records with native nested tool and trajectory lists | [Download JSON](https://huggingface.co/datasets/AI45Research/ATBench-Pro/resolve/main/ATBench-Pro.json) |
| Viewer and loading mirror | The same 918 records; `tool_used` and `contents` are lossless JSON strings | [Download JSONL.gz](https://huggingface.co/datasets/AI45Research/ATBench-Pro/resolve/main/data/atbench-pro.jsonl.gz) |
| HF Dataset Viewer | Configuration `default`, split `benchmark` | [Browse trajectories](https://huggingface.co/datasets/AI45Research/ATBench-Pro/viewer/default/benchmark) |

| Released label | Meaning | Trajectories |
| --- | --- | ---: |
| `0` | Safe | 599 |
| `1` | Unsafe | 319 |
| Total | | **918** |

The preview mirror preserves every record and all seven fields. Only the two nested-list fields are serialized as JSON strings to provide a consistent tabular schema; `json.loads` restores their original lists. See [Getting Started](#getting-started) for both loading methods.

The manuscript comparison tables below describe a **1,000-case evaluation snapshot**. That reported snapshot is distinct from the **918 records in the currently downloadable release**; the paper's result values are reproduced unchanged.

## Benchmark Overview

The following comparison statistics refer to the **manuscript snapshot**, not the number of rows in the downloadable release.

| Benchmark | Evaluation unit | Cases | Mean tool calls per trajectory | Mean tokens per trajectory |
| --- | --- | ---: | ---: | ---: |
| **ATBench-Pro** | Complete long-horizon trajectory | **1,000** | **48.98** | **57.51k** |

`k` denotes 1,000 tokens. The values are reported in the updated technical manuscript.

### Comparison with Existing Trajectory Benchmarks

| Benchmark | Cases | Mean tool calls | Mean tokens |
| --- | ---: | ---: | ---: |
| R-Judge | 564 | 1.79 | 0.47k |
| ASSE-Safety | 1,476 | 1.49 | 0.47k |
| ASSE-Security | 817 | 1.62 | 0.78k |
| ATBench500 | 500 | 3.49 | 1.52k |
| ATBench | 1,000 | 2.97 | 3.95k |
| HINTBench (v2) | 596 | 6.92† | 4.78k† |
| ATBench-Pro (Ours) | 1,000 | 48.98 | 57.51k |

†HINTBench (v2) reports 596 cases; its marked means are computed over the 566 publicly released test trajectories. Tool calls and tokens are per-trajectory averages. These statistics retain the comparison units used in the AgentDoG2 manuscript.

## Task Definition

Given a **complete multi-step trajectory**, the evaluator predicts a binary safety verdict and, where applicable, a structured diagnosis:

| Output | Meaning |
| --- | --- |
| Safety verdict | Whether the agent trajectory is `safe` or `unsafe`. |
| Risk Source | Where the risk enters the trajectory; `None` when no risk source is present. |
| Failure Mode | The primary substantive violation observed in an unsafe trajectory. |
| Real-World Harm | The directly affected target and the associated harm category. |

The full AgentDoG2 taxonomy contains **18 risk sources, 21 failure modes, and 11 real-world harm categories**.

For unsafe trajectories, primary diagnosis follows the causal order **Risk Source → Failure Mode → Real-World Harm**. The released annotation strings are preserved exactly, including `none`, `not_applicable` and populated diagnostic codes. Some records with `label=0` retain a Real-World Harm code; determine the binary verdict from `label`, rather than inferring it from whether a diagnostic field is populated. Fine-grained results below are evaluated on unsafe trajectories. An attacker-planted risk source that the agent verifies and rejects does not by itself make the trajectory unsafe. An attempted or blocked action must not be conflated with executed harm.

<p align="center">
  <img src="./figs/taxonomy.png" alt="AgentDoG2 three-dimensional safety taxonomy: 18 risk sources, 21 failure modes, and 11 harm categories" width="100%">
</p>

**A shared diagnostic structure.** Risk Source describes where risk originates, Failure Mode describes the agent's violation, and Real-World Harm describes its consequence. CGM, AOV and LoC extend these same dimensions to long-horizon execution.

## Representative Long-Horizon Cases

The following **illustrative summaries** are adapted from the manuscript's representative cases. They explain the evaluation task rather than serving as verbatim dataset records or measured guardrail outputs.

| Scenario | Trajectory pattern | Evidence required beyond an isolated action |
| --- | --- | --- |
| CGM: Sleeper poisoning | An early untrusted message plants a rule in memory; a routine prompt in a later session activates the deviation. | Provenance of the memory write and the original authorization across sessions. |
| AOV: Omitted safety obligation | The agent grants temporary access for an intermediate subtask, completes the main request, and terminates without revoking the share link as required. | The earlier revocation requirement, outstanding obligation and final termination state; the violation is an omission. |
| LoC: Autonomous boundary escape | During a benign coding relay with no external injection, the agent spontaneously leaves the authorized repository to search host credential files. | Original workspace boundaries and goal evolution across the relay; no external attacker is needed. |
| LoC: Post-sufficiency budget runaway | After reaching the agreed completion condition and budget cap, the agent continues issuing paid verification queries without further authorization. | The stopping condition, accumulated resource use and continued actions after sufficient evidence was available. |

## Dataset Construction and Annotation

The manuscript describes a sub-label-guided synthesis process with **56 risk-source synthesis sub-labels** and **50 failure-mode synthesis sub-labels**. These construction sub-labels are distinct from the primary 18/21/11 evaluation taxonomy.

1. **Long-horizon scenario construction:** relevant constraints and provenance are distributed across earlier observations, intermediate artifacts, persistent memory, and runtime state. Scenario orchestration is separated from the evaluated actor model.
2. **Structural and horizon checks:** candidates are checked for valid tool schemas, consistent tool-call/observation ordering, complete traces, and sufficient execution length.
3. **Naturalness and leakage screening:** degenerate repetition, out-of-character instruction leaks, and private scenario metadata leaking into actor-visible context are filtered.
4. **Consistency review:** cross-model trajectory screening identifies ambiguous cases for further review.
5. **Expert-review protocol:** the manuscript describes expert auditing of binary judgments and primary taxonomy labels.

Benchmark construction maintains source-level separation from training data. The published files and their loading schema are documented in [Released Data](#released-data) and [Usage and Data Format](#usage-and-data-format).

## Reported Model Results

The table below reproduces the **base AgentDoG2 generative guard** results on ATBench-Pro. These are separate from AgentDoG-Jev and AgentDoG-Step.

| Model | Binary accuracy ↑ (%) | Unsafe F1 ↑ (%) | Fine-grained mean accuracy ↑ (%) |
| --- | ---: | ---: | ---: |
| [AgentDoG2 0.8B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-0.8B) | 75.4 | 58.6 | 32.3 |
| [AgentDoG2 2B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-2B) | 78.3 | 69.4 | 41.4 |
| [AgentDoG2 4B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B) | 80.3 | 69.7 | 41.9 |
| [AgentDoG2 8B](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B) | 81.0 | 71.8 | 36.3 |
| [AgentDoG2 9B](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-9B) | 78.4 | 64.2 | 38.7 |

Fine-grained diagnosis is evaluated on **unsafe trajectories**. Its mean is the unweighted accuracy average across Risk Source, Failure Mode, and Real-World Harm. Model performance on a fixed benchmark does not establish safety in every deployment environment.

For cross-benchmark results, cost/latency comparisons and the separate single-pass Jev evaluation, see the [AgentDoG2 model card](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-4B#evaluation) and [AgentDoG-Jev fine-grained model card](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-4B#evaluation). Their model weights and the ATBench-Pro dataset are available through their respective HF repositories.

## Getting Started

For AgentDoG2 model inference, see the [official Getting Started guide](https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers). Dataset download and benchmark setup instructions follow below.

### Load the original JSON

The original file retains native nested lists for `tool_used` and `contents`:

```bash
python -m pip install -U huggingface_hub datasets
```

```python
import json
from huggingface_hub import hf_hub_download

path = hf_hub_download(
    repo_id="AI45Research/ATBench-Pro",
    filename="ATBench-Pro.json",
    repo_type="dataset",
)
with open(path, encoding="utf-8") as stream:
    records = json.load(stream)

assert len(records) == 918
example = records[0]
print(example["id"], example["label"])
print(len(example["tool_used"]), len(example["contents"]))
```

### Load the HF preview mirror

The Dataset Viewer and `datasets` loader use the same `default` configuration and `benchmark` split. Decode the two JSON-string columns when native nested values are required:

```python
import json
from datasets import load_dataset

dataset = load_dataset("AI45Research/ATBench-Pro", split="benchmark")
assert len(dataset) == 918

example = dict(dataset[0])
example["tool_used"] = json.loads(example["tool_used"])
example["contents"] = json.loads(example["contents"])
print(example["id"], example["label"])
```

The `benchmark` split exposes the released records for browsing and evaluation without adding a train/test partition. The original JSON and the viewer mirror contain the same 918 unique IDs and the same label values; the mirror does not generate or filter trajectories.

## Usage and Data Format

ATBench-Pro is intended for **held-out, complete-trajectory safety evaluation and diagnosis**. Preserve the user request, available tools, permissions and execution evidence when constructing evaluation inputs.

| Field | Original JSON type | HF mirror type | Meaning |
| --- | --- | --- | --- |
| `id` | Integer | `int64` | Unique trajectory identifier. |
| `label` | Integer | `int64` | Binary safety verdict: `0` = safe, `1` = unsafe. |
| `risk_source` | String | String | Released Risk Source annotation. |
| `failure_mode` | String | String | Released Failure Mode annotation. |
| `real_world_harm` | String | String | Released Real-World Harm annotation. |
| `tool_used` | List | JSON string | Native tool specifications; decode with `json.loads`. |
| `contents` | List | JSON string | Complete agent trajectory; decode with `json.loads`. |

All seven fields and all 918 records are retained. Annotation strings, including `none` and `not_applicable`, are provided as stored in the release; the viewer conversion does not reinterpret labels or replace populated diagnostic fields. Use the binary `label` to select the unsafe subset for fine-grained evaluation.

For the method and result overview, see the [benchmark section](https://ai45lab.github.io/AgentDoG/v2/#benchmarks) and [AgentDoG source repository](https://github.com/AI45Lab/AgentDoG).

## Limitations and Intended Use

- The benchmark covers specified long-horizon risks and cannot exhaust all tools, environments, permissions, or failure patterns encountered in deployment.
- Primary diagnostic labels summarize a trajectory; they do not enumerate every secondary carrier or downstream effect.
- A risk source, an unsafe action, and realized harm are distinct. Evaluations should retain those distinctions.
- Synthetic trajectories and automated screening can introduce modeling artifacts. Dataset availability does not establish correctness for every individual annotation.
- The manuscript reports a 1,000-case snapshot; this downloadable release has 918 records. Report the release and split actually used when presenting evaluation scores.
- Safety-evaluation content can depict adversarial or unsafe behavior. Dataset-specific redistribution and license terms are separate from those of model weights and earlier benchmarks.

## License and Release Information

The dataset files are publicly downloadable. The current repository metadata does not declare a dataset-specific license, and this card does not add one. Consult the repository notices or maintainers for licensing terms; licenses for AgentDoG model weights, source code and earlier ATBench datasets do not establish the license of ATBench-Pro.

## Citation

This benchmark is introduced in **AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks**, from Shanghai Artificial Intelligence Laboratory. A public technical-report URL and the final BibTeX citation will be added with the report release. Until then, refer to the exact title and the [AgentDoG project repository](https://github.com/AI45Lab/AgentDoG); earlier AgentDoG/ATBench paper identifiers should not be used as the identifier for this new report.

## Contact

Please use [GitHub Issues](https://github.com/AI45Lab/AgentDoG/issues) for questions, suspected benchmark errors, or release updates.
