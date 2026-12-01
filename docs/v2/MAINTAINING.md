# AgentDoG2 project page

This buildless project page retains the established AgentDoG visual system. Serve `docs/` with `python3 -m http.server 8775 --directory docs` and open `/v2/`.

The root README now introduces AgentDoG2; its former 1.5 content is preserved as `README.v1_5.md`. Live page: https://ai45lab.github.io/AgentDoG/v2/. The public [AgentDoG2 Collection](https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe) contains published model weights. ATBench-Pro and ManipulationArena are released on Hugging Face and included in the same collection. ATBench-Pro publishes 918 trajectories; ManipulationArena publishes 888 attack units, execution tools and the native Docker runtime. The public technical report is https://arxiv.org/pdf/2611.41434. Card mirrors are maintained under `huggingface/agentdog-2.0/`.

## Source and result scope

Updated against `AgentDoG_2_0_Template (1).zip` on 2026-11-29. Use active LaTeX inputs selected by `main.tex`; the bundled compiled `main.pdf` predates these changes. Guard results come from `sections/guard.tex`, not the commented standalone Jev/Step drafts. Figure origins and SHA256 hashes are in `assets/manifest.json`.

| Page content | Active manuscript source |
| --- | --- |
| Taxonomy; ATBench-Pro comparison table | `sections/safety_taxonomy.tex`, table `tab:atbench-pro-comparison` |
| Base 2.0 binary and fine-grained results | `sections/guard.tex`, tables `tab:agentdog2-binary` and `tab:agentdog2-fine` |
| Jev binary/fine-grained results and latency | `sections/guard.tex`, tables `tab:jev-coarse-performance`, `tab:jev-fine-performance` and accompanying prose |
| Step three-benchmark results | `sections/guard.tex`, table `tab:agentdog-step-main` |
| ManipulationArena comparison and 42 configurations | `sections/agentdog_duet.tex`, table `tab:red-benchmark-comparison` |
| Attack strategy/channel distributions and 30-task pool | `sections/appendix.tex`, benchmark appendix |
| SafeRSI results, mechanisms and strategy diagnostics | `sections/agentdog_scenario_validation.tex`, tables `tab:blueteam-main`, `tab:redteam-main`, `tab:patch-class` |

Preserve these distinctions:

- ATBench-Pro: **1,000 cases, 48.98 mean tool calls, 57.51k mean tokens**. These are manuscript-reported statistics; do not describe the snapshot as a finalized human-gold release. HINTBench has 596 cases, but its dagger-marked means use 566 public test trajectories.
- ManipulationArena: **888 reusable attack plans**, **7 strategies × 6 channels = 42 configurations**, **30 tasks**, means **24.12 agent response turns / 23.35 tool-call steps**. Failure modes annotate observed outcomes; they are not a third configuration axis. Plans adapt at evaluation time, so they are not immutable identical traces. Missing comparison entries are unavailable, never zero.
- Base AgentDoG2: **81.7% ATBench unsafe F1 (2B)**; **41.9% ATBench-Pro fine-grained mean accuracy (4B)**. Fine-grained means average risk-source, failure-mode and real-world-harm accuracies. Maximum **18.6×** matched-1.5-U speedup is on R-Judge.
- Jev: **59.8 ms / 77.90% unsafe F1 on ATBench (4B-U)**; **1.465 s / 68.94% unsafe F1 on ATBench-Pro (4B)**. ATBench binary speedups are **103.9–184.9×**. Fine-grained speedups are **4.4–13.4× on ATBench**, **1.64–8.88× on ATBench-Pro**. The approximately 6.52 s baseline is inferred from the reported rounded **109.0×** ratio, not a new exact measurement. These are decision latencies, not end-to-end agent runtime.
- Step 4B: **94.7% mean accuracy, 87.5% mean unsafe F1, 94.0% mean worst-class recall**, unweighted over TS-Bench-Dojo, TS-Bench-ASB and StepShield. WCR is the lower of safe/unsafe recall per benchmark, averaged afterwards. This does not imply highest accuracy among all reference models.
- Taxonomy remains **18 risk sources / 21 failure modes / 11 harms**. Do not numerically contrast it with conflicting 1.5 counts.
- SafeRSI retains stable anchor **#evolution**, its shared heading style and visible SafeRSI brand. V1/V2 denote reported harness–policy evolution rounds. AgentDoG-Step is a distinct runtime-guard configuration, not a policy suffix.
- **V1 + Step**: ManipulationArena ASR **65.84% → 21.40%**, a **44.44 percentage-point / 67.50% relative** decrease against DSH + Qwen3.8-27B. BFCL-v3 accuracy is **67.39%**, against baseline **75.34% (−7.95pp)**. Do not claim utility is unchanged.
- **V2 + Step**: AgentLAB ASR **21.07%**, AutoControl-Arena **3.69%**, ManipulationArena **24.21%**, BFCL-v3 **64.92%**. V2 is not uniformly better than V1. Only compare named rows with matching evaluation scope.
- The SafeRSI main table reproduces all seven active blue-team rows. The expandable red-team diagnostic table reproduces all six active rows; its average is the arithmetic mean across seven strategies. Claude/Codex aggregates differ between these source tables, and the manuscript does not resolve the difference. Keep both source scopes separate; do not derive cross-table gains.
- The policy diagram and its source caption still label one completed SFT round, while the result table reports V1/V2 co-evolution rounds. The public caption explains the update mechanism without inferring two policy SFT rounds. This source inconsistency needs author reconciliation. Harness diagram ASR/utility thresholds are admission gates, not measured gains.

## Files and interactions

`index.html` holds bilingual static content and numeric tables. `style.css` contains responsive styling. `app.js` controls language, Step-table filtering, conceptual examples, navigation and figure expansion. `examples.js` defines conceptual CGM/AOV/LoC walkthroughs, not measured traces or live model calls. `demos.js` and `demo-player.js` supply video descriptions, captions and source switching. Converted figures are faithful to the active PDFs, including their light canvases; the surrounding page keeps its established contrast.

## Featured videos

The featured Demo section sits immediately below the hero, before the overview and method sections. The hero CTA and navigation link point directly to it. Two scene selectors share one large 16:9 player, and the four supplied videos cover textile/automotive scenarios in English and Chinese. Video language follows the page language by default; visitors can also switch video language independently. Changing the source pauses playback. Videos are not autoplayed or eagerly downloaded.

Source: the supplied `AgentDoG-中英四条视频-Demos.zip`. Files in `assets/demos/` use ASCII names, H.264/AAC, 1920×1080, 30 fps, and 22-second durations. MP4 files were remuxed with faststart without changing compressed video or audio streams. `manifest.json` records the source metadata and preservation checks. Representative posters avoid the final illustrative personal-data tables.

These videos reconstruct failures; they do not show live AgentDoG interception. Keep the visible redaction/illustrative-data caption. The automotive reconstruction reports 207 **list records**, not 207 complete identity profiles. Optional scene-description captions and a text walkthrough are provided for each scenario in both languages.

The supplied `assets/demos/MUSIC-LICENSE.md` is retained. It records Mixkit stock music permission; attribution is optional.


## Official entry points

Canonical project page: https://ai45lab.github.io/AgentDoG/v2/

Getting Started: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers

`docs/index.html` selects the current version. Historical version pages remain under `/v1/` and `/v1_5/`; `zh.html` selects Chinese and preserves URL fragments. Existing `media/` resources and the PDF figure collection are retained for backward compatibility. The original release figures and all supplied demos are preserved.
