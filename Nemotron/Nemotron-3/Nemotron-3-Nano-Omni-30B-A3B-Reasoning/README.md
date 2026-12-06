# Nemotron 3 Nano Omni 30B-A3B Reasoning

**Generation:** Nemotron-3  
**Role:** Open multimodal reasoning model for text, images, video, and speech.  
**Primary focus:** Multimodal incident triage, screenshot and recording analysis, speech-to-spec extraction, and structured understanding.  
**Access:** Downloadable or hosted provider availability depends on the named endpoint and release packaging.  
**Published model/API name:** nemotron-3-nano-omni-30b-a3b-reasoning  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A multimodal model rather than a text-only coding specialist. Use it to understand screenshots, video, and speech around engineering tasks, then verify proposed changes in source.

Use each modality only when the serving interface actually accepts it. Anchor conclusions to visible frames, audible speech, or supplied text; do not infer missing frames or unheard words. For engineering incidents, reconstruct timestamps, UI state, logs, and user actions before interpreting root cause. When the task proceeds to code, inspect the repository independently—multimodal evidence does not replace source analysis or tests.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/PROMPTS.md)

## Official source

[https://build.nvidia.com/models?q=nvidia](https://build.nvidia.com/models?q=nvidia)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
