# AgentDoG 2.0 — dark edition

This project page follows the original AgentDoG 1.5 visual system: nearly black surfaces, cyan/violet gradients, a centered brand hero, glass navigation, and research figures presented inline.

The page is buildless. Serve `docs/` using `python3 -m http.server 8775 --directory docs` from the repository root, then open `http://localhost:8775/v2_0_dark/`.

## Files

- `index.html`: bilingual research narrative, four comparison/result tables, and inline figures.
- `style.css`: independent dark theme and responsive layouts; does not alter shared 1.x styles.
- `examples.js`: three explicitly conceptual CGM/AOV/LoC examples, each with four stages, a diagnosis, and a safe continuation.
- `app.js`: page language selection, model-table filters, case playback, accessible navigation, and figure expansion with actual-size viewing.
- `demos.js`: bilingual descriptions and text walkthroughs for the two trace-reconstruction videos.
- `demo-player.js`: scenario/video-language selection, native video playback, replay, and caption-source management.
- `assets/`: eight faithfully converted manuscript figures, the original logo, local fonts with licenses, and the dark social preview.

The root README remains unchanged. The live project page is `https://mjc-ma-01.github.io/AgentDoG/v2_0_dark/`. The public [AgentDoG2.0 Collection](https://huggingface.co/collections/AI45Research/agentdog20-6b09556a028a2ce10c53f2fe) provides the HF entry point and currently has no items while dedicated 2.0 models and datasets are in preparation. Dedicated checkpoint and paper URLs remain pending. Published Collection copy and draft model/dataset cards are retained at `huggingface/agentdog-2.0/`.

## Content and provenance

Use the active sources selected by the supplied Overleaf `main.tex`. Main results are in `sections/guard.tex`, not the older standalone Jev/Step section drafts. Individual figure provenance is recorded in `assets/manifest.json`.

| Content | Active manuscript source |
| --- | --- |
| Taxonomy: 18 risk sources, 21 failure modes, 11 harms; CGM/AOV/LoC; ATBench-Pro | `sections/safety_taxonomy.tex`, lines 11–80 |
| Base 2.0 structured guard | `sections/guard.tex`, lines 198–244 |
| Jev single-pass inference | `sections/guard.tex`, lines 473–522 |
| Jev 59.8 ms and 77.90% unsafe F1 on ATBench; binary and fine-grained latency ranges | `sections/guard.tex`, lines 664–688 |
| 109.0× Unified-4B speedup; rounded 0.060 s versus 6.52 s | `figures/jev-latency.pdf`, left panel |
| Step inference and three-benchmark results | `sections/guard.tex`, lines 694–805 |
| ManipulationArena: 7 strategies × 6 channels × 7 failure modes | `sections/agentdog_duet.tex`, lines 27–50 |
| SafeRSI: harness and policy evolution; one completed policy SFT round | `sections/agentdog_scenario_validation.tex`, lines 17–76 |

Key scopes to preserve when editing:

The SafeRSI section is the original `#evolution` section and corresponds to the manuscript's "Safe Agentic RSI with AgentDoG Against Goal Manipulation Attack" section. Keep the stable `#evolution` anchor while using SafeRSI in both the navigation and visible heading. Its title uses the shared `.section-head h2` styling.

- Jev Unified-4B: **59.8 ms / 77.90% unsafe F1 on ATBench**; Jev Qwen3.5-4B: **58.9 ms / 87.64% unsafe F1 on R-Judge**.
- Jev binary-decision speedups: **103.9–184.9×** versus corresponding 1.5 checkpoints; fine-grained diagnosis: **4.4–13.4×**, with a separate speed/accuracy trade-off.
- The **109.0×** Unified-4B latency comparison comes from the manuscript figure, which rounds 59.8 ms to 0.060 s and uses a 6.52 s baseline.
- Step 4B: **94.7% mean accuracy, 87.5% mean unsafe F1, 94.0% mean worst-class recall**, unweighted across TS-Bench-Dojo, TS-Bench-ASB, and StepShield. Worst-class recall is the minimum of safe/unsafe recall per benchmark, averaged afterwards.
- Current taxonomy: **18 risk sources / 21 failure modes / 11 harms**. Avoid a numerical comparison to the 1.5 taxonomy, since older webpage and manuscript counts disagree.
- ManipulationArena: **7 strategies × 6 channels × 7 failure modes = 294 configurations**; instance counts remain unresolved in the manuscript.
- Harness diagram thresholds are validation criteria, not measured gains. The policy evolution figure reports **one completed SFT round**, with further multi-round improvements still to be evaluated.

The three interactive CGM/AOV/LoC walkthroughs are conceptual explanations, not live inference or measured experimental traces. Playback highlights their stages; it does not call an API or model.

## Featured videos

The featured Demo section sits immediately below the hero, before the overview and method sections. The hero CTA and navigation link point directly to it. Two scene selectors share one large 16:9 player, and the four supplied videos cover textile/automotive scenarios in English and Chinese. Video language follows the page language by default; visitors can also switch video language independently. Changing the source pauses playback. Videos are not autoplayed or eagerly downloaded.

Source: the supplied `AgentDoG-中英四条视频-Demos.zip`. Files in `assets/demos/` use ASCII names, H.264/AAC, 1920×1080, 30 fps, and 22-second durations. MP4 files were remuxed with faststart without changing compressed video or audio streams. `manifest.json` records the source metadata and preservation checks. Representative posters avoid the final illustrative personal-data tables.

These videos reconstruct failures; they do not show live AgentDoG interception. Keep the visible redaction/illustrative-data caption. The automotive reconstruction reports 207 **list records**, not 207 complete identity profiles. Optional scene-description captions and a text walkthrough are provided for each scenario in both languages.

The supplied `assets/demos/MUSIC-LICENSE.md` is retained. It records Mixkit stock music permission; attribution is optional.
