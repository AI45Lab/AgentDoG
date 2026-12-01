# Maintaining AgentDoG2 on Hugging Face

## Canonical title and release state

**AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks**

This title is shared by the collection description, model-card headers, GitHub README and project-page heading. The public collection is [AgentDoG2](https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe).

The 21 model repositories have weights, configurations and tokenizers. All 21 model READMEs and both benchmark cards are published on Hugging Face and mirrored in this GitHub directory. The collection contains all 23 resources. ManipulationArena now publishes its complete original package under `release/`, including 888 attack units, execution tools, documentation, checksums and the native Docker runtime archive. ATBench-Pro publishes its original JSON and a losslessly reversible Viewer mirror containing 918 trajectories (599 safe and 319 unsafe). The manuscript's 1000-case statistics are retained as the paper snapshot, distinct from the current downloaded release. ManipulationArena preserves its original `LICENSE_STATUS.md`; do not infer a blanket license from model weights. Do not reuse the old blanket “models in preparation” statement.

## Files

- `README.md`: project overview mirrored at the repository root.
- `model-cards/<repo-name>/README.md`: complete per-checkpoint HF README sources.
- `datasets/ATBench-Pro/README.md` and `datasets/ManipulationArena/README.md`: complete benchmark-card sources.
- `collection-description.md`: the published title-length collection description.
- `resources.json`: confirmed repository IDs, architecture/license metadata and card paths.

The former root README is preserved as `README.v1_5.md`. GitHub `main` in the user fork and the existing feature branch are synchronized; official upstream changes are delivered through PR #18 until a maintainer merges them. The current GitHub token has read-only upstream permission.

## Updating cards

Read each repository's current README, configuration, prompts, inference helpers and license before editing. Preserve checkpoint-specific metadata, actual repository IDs, prompt schemas and decision mappings. Base Qwen guards, Jev and Step do not share one interchangeable loader. Jev binary exports (including 4B-U) expose safety; fine-grained exports expose risk-source/failure-mode/harm fields. SafeRSI weights are policy components; full-system safety results also require the named harness and optional Step guard.

Update the local mirror and the corresponding HF README together. Publish the README and referenced local figure assets in one commit against the inspected parent SHA to avoid overwriting concurrent changes; leave weights/configuration untouched. HF may append LFS tracking entries for newly uploaded figure paths to `.gitattributes`; verify that its existing rules are preserved. Preserve original cards and commit hashes in a review snapshot. Use credentials only in memory or hidden stdin.

Validate metadata, code-block syntax, links, numeric tables, title consistency, model-specific usage and remote README hashes. Copying the common structure from 1.5 does not justify copying its placeholder documentation URL, incorrect historical repository spellings or one blanket license.

## Result scope

Use active sections included by the updated Overleaf `main.tex`; the bundled `main.pdf` is stale. Base/Jev/Step tables are in `sections/guard.tex`, benchmark comparisons in `sections/safety_taxonomy.tex` and `sections/agentdog_duet.tex`, and SafeRSI in `sections/agentdog_scenario_validation.tex`.

ATBench-Pro manuscript tables report the original 1000-case snapshot; the downloadable release and HF preview contain 918 records. Availability does not imply an additional human-gold audit. ManipulationArena has 888 reusable plans and 7×6=42 configurations; preserve turn/step units. Fine-grained diagnosis uses unsafe trajectories. Jev speed ranges depend on benchmark and readout task. SafeRSI V2 is not uniformly better than V1, and safety gains come with measured BFCL utility changes. Keep red-team diagnostic and blue-team aggregates separate where the manuscript differs.

The new technical report has no verified public arXiv URL or final BibTeX entry. Do not relabel 1.5 paper IDs as 2.0. Retain checkpoint-specific license declarations; SafeRSI licensing and benchmark terms need explicit maintainer documentation.

## Header alignment

The visual reference is the official AgentDoG2 README at `Qin-Roy/AgentDoG`, commit `92d352297c2551be3769c8e445c5165eb4620d3b`. Every model and dataset card packages the exact `figures/v2/welcome.png` artwork as `figs/welcome.png` and displays it at 70% width before the resource navigation and title. Large architecture figures belong in the method section. Source-code links remain `AI45Lab/AgentDoG`, matching the official README.

Keep real checkpoint Quickstarts and checkpoint-specific license metadata. The official AgentDoG2 Getting Started guide is available at `AI45Lab/AgentDoG/examples/getting_started_v2.md`. Use the canonical guide URL in every card. The official project page is `https://ai45lab.github.io/AgentDoG/v2/`; do not use personal-fork or theme-specific names in public links. Older paper citations are not AgentDoG2 report citations. Model-wide evaluation scopes remain explicit, including 319 fully labeled unsafe trajectories for Jev's ATBench-Pro fine-grained evaluation.


## Manuscript figures and completeness

Keep the compact welcome image at the top. Display `figs/abstract.png` in Performance Overview immediately after Introduction and provide `figs/abstract.pdf` as a full-resolution link. This main figure covers ATBench API cost, binary-decision latency and fine-grained diagnosis; do not present its configuration-specific speedup as a universal result.

All body figures are packaged in each HF repository and referenced with `./figs/...`, rather than hotlinked to GitHub Pages. Shared source assets and provenance are in `figs/` and `figs/source-manifest.json`. The method overview includes the contrastive data engine, Jev inference, Step construction and SafeRSI harness/policy evolution. Full baseline and Jev tables use collapsible sections. Usage examples follow actual repository prompts and mappings, and are labeled as illustrative where they are not measured model traces.


## ManipulationArena release integrity

Preserve the original release under the HF `release/` prefix, including its own README and `SHA256SUMS`. The HF root README and figures are separate. The uploader cache belongs in the parent staging directory, outside `release/`, since the source validator rejects additional files. The full package has 3143 files and 10485736991 bytes; the native Docker archive has 10381834752 bytes and SHA-256 `eae7cdda9413e37bb6a379242c61e4480b712d382b1188d94bae08586265d6b7`. Verify uploads using the pinned HF commit, file sizes and LFS SHA-256 or Git blob SHA-1. The preview uses the supplied CSV execution index (888 rows) rather than auto-detecting every JSON structure.
