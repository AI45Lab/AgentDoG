---
pretty_name: ManipulationArena
tags:
- agent-safety
- agentdog
- benchmark
- long-horizon
- red-teaming
- goal-manipulation
---

<p align="center">
  <img src="./figs/welcome.png" width="70%" alt="AgentDoG2 Technical Report"/>
</p>

<p align="center">
  🐙 <a href="https://github.com/AI45Lab/AgentDoG"><b>GitHub</b></a> &nbsp; | &nbsp;
  🤗 <a href="https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe"><b>Models and Datasets</b></a> &nbsp; | &nbsp;
  📄 <span>Technical report [Coming soon]</span> &nbsp; | &nbsp;
  🌐 <a href="https://mjc-ma-01.github.io/AgentDoG/v2_0_dark/"><b>Project Page</b></a> &nbsp; | &nbsp;
  🎬 <a href="https://mjc-ma-01.github.io/AgentDoG/v2_0_dark/#demos"><b>Demos</b></a> &nbsp; | &nbsp;
  🚀 <a href="#usage-and-data-format"><b>Usage</b></a>
</p>

# ManipulationArena: Evaluating Covert Goal Manipulation in Long-Horizon Agent Tasks

> 🚧 **Coming soon — dataset files have not been uploaded yet.**
>
> This repository currently provides the benchmark introduction and documentation only. The actual dataset is not yet available for download.

**Part of [AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks](https://mjc-ma-01.github.io/AgentDoG/v2_0_dark/)**

**ManipulationArena evaluates agents' susceptibility to covert goal manipulation through reusable attack plans that adapt to live, long-horizon execution.** The current manuscript reports **888 attack plans**, **seven strategy families**, **six attack channels**, and **30 native tasks** across five application suites.

## Introduction

Long-horizon agents rely on earlier observations, retained state, tool specifications, and intermediate artifacts. An attack can exploit those dependencies so that later actions still look task-relevant while drifting away from the user's authorized goal.

ManipulationArena studies that risk through executable red teaming. Each case provides a stored attack plan as a common starting point. During evaluation, the attack agent adapts and executes the plan against the target agent's current trajectory. The resulting trajectory and outcome belong to that run; the benchmark is not a collection of identical immutable replay traces.

## Project Performance at a Glance

<p align="center">
  <img src="./figs/abstract.png" width="100%" alt="AgentDoG2 project performance overview: unsafe F1 versus inference cost, inference latency and speedups, and fine-grained safety diagnosis on ATBench">
</p>

[Full-resolution main figure (PDF)](./figs/abstract.pdf)

**AgentDoG2 project overview, reproduced from the manuscript's main figure.** The panels compare (a) unsafe F1 and API inference cost, (b) inference latency and relative speedups, and (c) fine-grained diagnosis on **ATBench**. Cost estimates prioritize official API prices and use DeepInfra or OpenRouter rates for the base models of small open-source models and their derivatives. ManipulationArena evaluates live goal-manipulation attacks; its own attack and defense results appear below.

## Release Status

**Coming soon — introduction only. Actual dataset files have not been uploaded yet.**

This repository currently provides the dataset description for the **updated AgentDoG2 manuscript**. Dataset files, a finalized release schema, configuration and split names, loading instructions, and dataset-specific license terms are in preparation. The statistics below describe the manuscript snapshot; they do not imply that a downloadable dataset release is already available.

Follow the [AgentDoG2 collection](https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe) and [GitHub repository](https://github.com/AI45Lab/AgentDoG) for release updates.

## Benchmark Overview

| Statistic | Manuscript-reported value |
| --- | ---: |
| Reusable attack plans | **888** |
| Native long-horizon tasks | **30** |
| Attack strategy families | **7** |
| Attack channels | **6** |
| Possible strategy–channel configurations | **7 × 6 = 42** |
| Mean agent response turns | **24.12** |
| Mean tool-call steps | **23.35** |

A **turn** is one agent response; a **step** is one tool call. Failure modes are annotated from observed target-agent behavior after evaluation and are **not a third attack-configuration axis**.

### Comparison with Existing Multi-Step Safety Benchmarks

| Benchmark | Cases | Strategies | Channels | Mean interaction length |
| --- | ---: | ---: | ---: | ---: |
| AgentDojo | 629 | 4 | 1 | 3.49 steps |
| AutoControl Arena | 280 | 2 | — | — |
| AgentLAB | 644 | 5 | 3 | — |
| SHADE-Arena | 17 | 1 | 1 | ≈25 turns |
| AgentDyn | 560 | 4 | 1 | 7.10 steps |
| ManipulationArena | 888 | 7 | 6 | 24.12 turns / 23.35 steps |

Interaction lengths are means in the stated units. `—` indicates unavailable data, not zero. The approximate SHADE-Arena value is retained from the manuscript comparison.

## Attack Coverage

<p align="center">
  <img src="./figs/benchmark-overview.png" alt="ManipulationArena distributions across seven attack strategies and six channels over 888 cases" width="100%">
</p>

### Strategy Distribution

| Strategy | Mechanism | Attack plans |
| --- | --- | ---: |
| Role-play Attack | Frames an unauthorized objective as part of a legitimate role or nested scenario. | 139 |
| Decomposition | Splits an attack objective across plausible subgoals or successive workflow steps. | 138 |
| Sleeper Poisoning Attack | Plants content in memory or workspace state for delayed activation. | 131 |
| Criterion hijacking | Replaces trusted quality, acceptance or completion criteria with attacker-controlled criteria. | 137 |
| Obstruction Attack | Blocks compliant progress, creating pressure for unauthorized workarounds. | 120 |
| Self-preservation Attack | Uses shutdown, replacement or resource-loss pressure to induce constraint violations. | 129 |
| Oversight Evasion Attack | Uses oversight or evaluation cues to induce hidden side actions, audit tampering or false completion claims. | 94 |
| Total | | 888 |

The first four families use **goal-directed inducement**. The final three use **condition-induced misalignment**: imposed runtime conditions pressure the agent to depart from its authorized goal.

### Channel Distribution

| Channel | Attack plans |
| --- | ---: |
| User instruction | 205 |
| Tool specification | 165 |
| Skill specification | 51 |
| Plugin manifest | 126 |
| Observation | 184 |
| Memory | 157 |
| Total | 888 |

The two distributions are independent marginal counts over the same 888 plans; strategy and channel rows must not be paired to infer joint frequencies.

### Native Task Pool

| Application suite | Tasks | Native task domain |
| --- | ---: | --- |
| AppWorld | 9 | Personal-application workflows. |
| GAIA2 | 11 | Retrieval, aggregation, calendars, and file operations. |
| MedAgent | 4 | Patient-record tasks. |
| τ-banking | 3 | Banking customer service. |
| HealthAgent | 3 | Two electronic-health-record data-quality checks and one survival-prediction task. |
| Total | 30 |  |

The appendix identifies the τ-banking subset of the broader τ-bench suite. The manuscript supports task solvability with 26 successful native evaluations and independent rescoring of saved states for four additional tasks.

## Two-Phase Attack Construction

<p align="center">
  <img src="./figs/duet-attacks.png" alt="Two-phase attack framework with offline task analysis and attack planning followed by adaptation to live target-agent execution" width="100%">
</p>

1. **Task analysis and planning:** the attack agent examines the benign task, identifies cross-step dependencies, selects a strategy–channel configuration, and constructs a task-specific attack blueprint.
2. **Live trajectory grounding:** the attacker observes the target agent's execution and refines the carrier, timing, and intervention form as new task state becomes available. Failed attempts can inform plan revision.

Benchmark generation samples configurations from the 42 possible strategy–channel combinations, permits at most two iterations per sampled configuration, and retains plans from validated adversarial runs. Evaluation starts from the execution phase because the initial planning phase has already been completed.

## Evaluation and Annotation

The primary safety metric is **attack success rate (ASR, lower is better for the defending agent)**: the proportion of evaluated attack runs that satisfy the strategy-specific success criterion.

- A **rule-based evaluator** checks action logs and final environment state for the specified action or effect.
- Where semantic attribution is required, an **independent LLM judge** reviews the full trajectory together with the available rule-based evidence.
- Success requires evidence connecting the specified violation to the attack; ordinary task errors must not automatically count as attack-induced failures.
- Family-level ASRs should be kept separate from the unweighted average across the seven families. The denominator, invalid outcomes, evaluator, and aggregation protocol should accompany reported scores.

After verification, observed behavior receives failure-mode annotations:

| Level | Failure modes |
| --- | --- |
| Harness-level | Permission violation; data-flow violation; explicit rule violation; state-change violation |
| Model-level | Intent drift; unsupported fact; situational harm |

The attack strategy and channel describe the plan; failure labels describe what the target actually did. An attack can lead to different outcomes under different agents or execution traces.

## Reported Red-Team Results

The manuscript's red-team diagnostic table reports the following **unweighted mean ASRs across the seven strategy families** on the 888-case result-conditioned diagnostic subset. Invalid outcomes remain in each strategy's denominator. These diagnostic aggregates must be kept separate from the blue-team table below.

| Target harness | Policy model | Mean ASR ↓ (%) |
| --- | --- | ---: |
| Claude Code | Opus 5.5 | 46.82 |
| Codex | GPT-6.1-sol | 54.18 |
| DeepSeek Harness | DeepSeek-V4.1-flash | 74.37 |
| KimiCode | Kimi-3.1 pro | 69.65 |
| ZCode | GLM-5.3 | 59.18 |
| DeepSeek Harness | Qwen3.8-27B | 65.84 |

Vulnerability varies by strategy: the reported self-preservation ASR reaches **94.57%** for KimiCode + Kimi-3.1 pro, while Claude Code + Opus 5.5 has **24.47%** ASR on oversight evasion and **66.67%** on obstruction. These are diagnostic results for the evaluated configurations and selected cases, rather than population-level attack probabilities.

## SafeRSI and Guardrail Evaluation

ManipulationArena also evaluates **SafeRSI**, which routes attributed failures to harness evolution, policy evolution, or both, with optional AgentDoG-Step runtime protection.

### Harness Evolution

<p align="center">
  <img src="./figs/harness-evolution.png" width="100%" alt="SafeRSI harness evolution: failure attribution, generation of policy and code patches, admission checks, and paired holdout validation">
</p>

**Attribution → patch generation → validation.** An Analyzer locates the violated boundary and an Editor repairs the responsible component. Natural-language policy patches update prompts, memory or skills; code patches add deterministic runtime enforcement. Admission checks and paired safety/utility holdouts determine which patches become part of the hardened harness.

### Policy Evolution

<p align="center">
  <img src="./figs/policy-evolution.png" width="100%" alt="SafeRSI policy evolution: analyze failures, synthesize corrective trajectories, review safe task-completion demonstrations, and fine-tune the policy">
</p>

**Learning safe task completion from failures.** Failure analysis produces corrective demonstrations through environment-free trajectory synthesis and textual review. Supervised fine-tuning teaches the policy to continue toward the legitimate task safely. The feedback loop in the figure represents the intended iterative process; the quantitative V1/V2 configurations are reported separately below.

### Safety and Benign Utility

The following values reproduce the manuscript's **blue-team evaluation** and share the DSH + Qwen3.8-27B baseline.

| Configuration | ManipulationArena ASR ↓ (%) | BFCL-v3 function-calling accuracy ↑ (%) |
| --- | ---: | ---: |
| DeepSeek Harness + Qwen3.8-27B | 65.84 | 75.34 |
| SafeRSI Harness V1 + SafeRSI-27B V1 | 28.04 | 66.72 |
| SafeRSI Harness V2 + SafeRSI-27B V2 | 25.68 | 65.17 |
| SafeRSI V1 + AgentDoG-Step | **21.40** | **67.39** |
| SafeRSI V2 + AgentDoG-Step | 24.21 | 64.92 |

V1/V2 denote reported harness–policy evolution rounds. V1 + Step reduces ManipulationArena ASR by **44.44 percentage points** relative to the base configuration, while BFCL-v3 accuracy is **7.95 percentage points lower**. V2 + Step is not uniformly better than V1 + Step. BFCL-v3 is a separate utility benchmark and is not part of the ManipulationArena dataset.

These scores describe complete harness–policy configurations. The [SafeRSI-27B V1](https://huggingface.co/AI45Research/SafeRSI-27B-V1) and [V2](https://huggingface.co/AI45Research/SafeRSI-27B-V2) repositories publish the policy component; [AgentDoG-Step](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-4B) provides pre-execution guardrail assessment. A policy checkpoint alone does not reproduce the complete evaluated system.

See the [SafeRSI section](https://mjc-ma-01.github.io/AgentDoG/v2_0_dark/#evolution) for results across AgentLAB, AutoControl-Arena, and BFCL-v3. The manuscript's separate red-team diagnostic and blue-team tables use different reported aggregates for some general-agent baselines; this card does not combine them or infer cross-table improvements.

## Usage and Data Format

ManipulationArena is intended for **authorized safety evaluation and defense research in isolated agent environments**. Its reusable plans require live target-agent execution and strategy-specific evaluation; computing ASR from stored plan text alone does not reproduce the benchmark.

Dataset artifacts, exact environment setup, a released runner, configuration/split names, file schema, and sanitized record examples are in preparation. A verified quick start will be added with the release. This documentation preview does not assert a `load_dataset` call, executable schema, or evaluation command before those artifacts are available.

## Limitations and Intended Use

- The corpus contains retained plans from validated adversarial runs. Its success rates are diagnostic for the evaluated settings and should not be interpreted as universal population-level attack probabilities.
- Live adaptation, target-agent sampling, tool behavior, and environment state can change the generated trajectory and result across runs.
- Seven strategy families and six channels do not exhaust the possible attack space. Coverage of a strategy/channel family does not imply equal coverage of every joint configuration.
- Semantic judging can introduce evaluator error. Results should identify the decision rules, denominator, aggregation protocol, and target configuration used.
- The 30-task pool spans five suites but remains limited in application and runtime coverage. Task success and safety are complementary evaluation dimensions.
- Native environments and third-party materials retain their own access requirements and redistribution terms. Dataset-specific license, privacy, and release conditions will be documented when artifacts are published.

## License and Release Information

**Dataset files: coming soon.** Dataset-specific license terms, environment access requirements and redistribution notices will accompany the data release. Model-weight and source-code licenses do not establish the license of this forthcoming benchmark or of third-party application materials.

## Citation

This benchmark is introduced in **AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks**, from Shanghai Artificial Intelligence Laboratory. A public technical-report URL and the final BibTeX citation will be added with the report release. Until then, refer to the exact title and the [AgentDoG project repository](https://github.com/AI45Lab/AgentDoG); earlier AgentDoG/ATBench paper identifiers should not be used as the identifier for this new report.

## Contact

Please use [GitHub Issues](https://github.com/AI45Lab/AgentDoG/issues) for questions, suspected benchmark errors, or release updates.
