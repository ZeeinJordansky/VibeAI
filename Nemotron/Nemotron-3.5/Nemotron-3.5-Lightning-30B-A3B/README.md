# Nemotron 3.5 Lightning 30B-A3B

**Generation:** Nemotron-3.5  
**Role:** Efficient open MoE model for fast specialized agentic tasks.  
**Primary focus:** High-throughput code triage, bounded implementation, routine tool workflows, and repeatable maintenance.  
**Access:** Downloadable and NVIDIA NIM free-endpoint listing; availability and serving limits are provider-dependent.  
**Published model/API name:** nemotron-3.5-lightning-30b-a3b  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A faster 30B-A3B MoE variant for specialized agentic work; use on bounded subtasks where throughput matters.

Optimize for throughput through clean decomposition and explicit acceptance checks, not by skipping inspection. Keep each subtask small enough to validate independently. For repeated edits, preserve stable ordering and reconcile the intended file/record count against actual changes. Escalate ambiguous architecture, security-sensitive changes, or broad migrations instead of making a fast guess.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/PROMPTS.md)

## Official source

[https://build.nvidia.com/models?q=nvidia](https://build.nvidia.com/models?q=nvidia)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
