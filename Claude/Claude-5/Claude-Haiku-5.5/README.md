# Claude Haiku 5.5

**Generation:** Claude-5  
**Role:** Fast and efficient model for high-volume tasks, focused code changes, and bounded subagent work.  
**Primary focus:** Small patches, repetitive maintenance, summarization, triage, classification, test scaffolding, and well-defined coding subtasks.  
**Access:** Claude.ai, Claude Platform, Claude Code, and supported cloud platforms; account and provider availability vary.  
**Published model/API name:** claude-haiku-5-5  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A fast option for well-specified small edits and repeatable subtasks; hand complex architecture and broad migrations to a model/workflow designed for deeper reasoning.

Keep the task bounded and explicit. Inspect the exact files and nearest callers, preserve project conventions, and make the smallest complete change. Use checklists or structured records for repeated batch operations, then reconcile expected and actual counts. Do not make speculative architecture changes or take ownership of an ambiguous multi-repository migration without first asking for a more capable workflow or splitting off a verifiable subtask. Haiku can serve as a subagent only when an orchestration tool actually exists.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Haiku-5.5/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Haiku-5.5/PROMPTS.md)

## Official source

[https://www.anthropic.com/claude-haiku-5-5](https://www.anthropic.com/claude-haiku-5-5)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
