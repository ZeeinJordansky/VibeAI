# ChatGPT maintenance

**Provider:** OpenAI  
**Last reviewed:** 2026-12-06  
**Review cadence:** every 30 days; within 7 days after a major model, endpoint, availability, license or lifecycle announcement.

## Official source set

- https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt
- https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
- https://help.openai.com/ru-ru/articles/9624314-model-release-notes

## Required review

1. Confirm each exact model and product label against provider documentation.
2. Distinguish product UI, API ID, endpoint alias, model snapshot and runtime. For hosted products, record plan/region/rollout limitations where known.
3. Re-check model capabilities, context, modalities, tool availability and model-selection behavior on the actual product surface.
4. Verify release, preview, restricted-access, deprecation and retirement status. Do not assume a planned date means a change has already occurred.
5. Update MODELS.md and START-HERE.md, affected model README/SYSTEM/PROMPTS, the central registry and CHANGELOG.md together.
6. Record official source URLs, dates checked, uncertainty and exact verification performed.
7. Run `python scripts/validate_catalog.py` before publishing.

## Instruction quality

Keep each model instruction self-contained and genuinely target-specific. Preserve repository-aware engineering requirements: inspect source and contracts, identify root cause, implement the complete integration when tools permit, add regression coverage, run checks, repair failures and inspect the final diff. Never report a tool action or test as successful without verifying it.

## Lifecycle rules

Use the central registry statuses: active, preview, restricted, announced, deprecation-scheduled, deprecated or retired. Do not create a released-model directory for an announced-only target. Preserve deprecated/retired directories with dated source evidence and a replacement/migration note. Do not delete historical documentation merely to shorten a catalog.

## Release gate

Confirm every model directory has README.md, SYSTEM.md and PROMPTS.md; this platform has README.md, START-HERE.md, MODELS.md, CHANGELOG.md and MAINTENANCE.md; registry entries and local links validate; all changes appear in CHANGELOG.md; and no empirical model-test claim is made without a reproducible run.
