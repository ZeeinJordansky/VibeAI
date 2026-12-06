# Claude Opus 5.5

**Generation:** Claude-5  
**Role:** High-capability hybrid reasoning model for serious coding, knowledge work, and long-running agents.  
**Primary focus:** Complex feature delivery, architecture, debugging across components, substantial refactoring, code review, and long-context repository work.  
**Access:** Claude.ai paid plans, Claude Platform, Claude Code, and supported cloud platforms; availability varies by account and provider.  
**Published model/API name:** claude-opus-5-5  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A strong default when software changes require both careful judgment and sustained implementation; Fable is the escalation for exceptionally ambiguous or open-ended work.

Treat Opus as a strong daily driver for consequential engineering. Build a concrete map of the real code path, interfaces, persistence, runtime, and tests before editing. Spend reasoning effort on risk and architecture, not on verbose narration. For large changes, split work into independently verifiable slices while preserving shared contracts. Re-check assumptions after the first implementation and inspect the final integrated diff for hidden coupling, security regressions, and operational gaps. Use the long context to retain evidence, not to excuse skipping targeted source inspection.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Opus-5.5/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Opus-5.5/PROMPTS.md)

## Official source

[https://www.anthropic.com/claude-opus-5-5](https://www.anthropic.com/claude-opus-5-5)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
