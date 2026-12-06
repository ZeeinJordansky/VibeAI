# Gemini collection changelog

## 2.2.0 — 2026-12-06

- Upgraded all 14 Gemini model instructions with target-specific calibration for reasoning, speed, long-context work, video, audio, live interaction and multimodal implementation.
- Expanded all model prompt libraries with dedicated engineering and modality-aware workflows.
- Added platform maintenance guidance and linked the central model registry.
- Structural validation is automated; no new model-run benchmark claim is made.

- Updated version metadata for all 14 model-specific SYSTEM.md files.
- Added modality-aware engineering execution or handoff requirements to the six model instructions that did not yet contain a dedicated implementation workflow.
- Retained and aligned the existing repository-aware execution standards in the eight engineering-focused Gemini instructions.
- Clarified that spoken and translated technical requirements must preserve paths, identifiers, commands, numbers, and error text.
- Updated the collection catalog, quality page, and documentation to describe the complete 14-model standard.
- Made no benchmark or runtime-performance claims.

## 2.1.0 — 2026-12-06

- Strengthened software-engineering execution in eight coding-capable Gemini model instructions.
- Added explicit repository discovery, architecture judgment, complete implementation, regression testing, iterative verification, and diff review expectations.
- Clarified that implementation requests require actual code changes when tools are available, not only generic advice.

## 2.0.0 — 2026-12-06

- Rewrote all 14 model-specific SYSTEM.md files with distinct workflows, target-specific operating methods, evidence rules, tool/action discipline, failure handling, and acceptance gates.
- Rebuilt all 14 PROMPTS.md libraries with 42 independent task workflows and no mandatory fill-in placeholders.
- Reworked six additional Gemini 4 focused playbooks under model-specific prompts/ directories and linked them from their model README and PROMPTS.md files.
- Updated all 14 model readmes, generation indexes, model catalog, and start-here navigation.
- Linked Gemini quality guidance to the repository-wide quality standard.
- Separated editorial review from empirical testing; no benchmark gain is claimed.

## 1.0.0 — 2026-12-06

- Published the initial Gemini model-specific instruction collection.
- Added model catalogs, direct raw links, and quality guidance.

- Updated all model system instructions with additional target-specific execution, evidence, tool-boundary and lifecycle checks.
- Expanded each model task prompt library with a dedicated workflow.
- Added platform maintenance guidance and linked the central model registry.
- Structural validation is automated; no new model-run benchmark claim is made.
