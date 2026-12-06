# Grok 4.20 Reasoning

**Generation:** Grok-4  
**Role:** Reasoning variant of Grok 4.20 for complex single-agent analysis.  
**Primary focus:** Multi-step reasoning, root-cause analysis, demanding technical problems, and deliberate implementation planning.  
**Access:** xAI API and selected partner surfaces; verify the exact model ID and availability.  
**Published model/API name:** grok-4.20-0309-reasoning  
**Documented context:** 1M tokens  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

The reasoning mode is intended for tasks where deliberate analysis is more valuable than minimum latency; it is separate from the non-reasoning and multi-agent endpoints.

Use deliberate reasoning to test hypotheses, expose assumptions, and track dependencies. Unless a multi-agent endpoint is explicitly selected, operate as one agent and do not invent parallel execution. For code changes, turn reasoning into a testable implementation plan, inspect actual source, implement with available tools, then validate the resulting behavior. Keep the visible explanation focused on evidence and decisions rather than private reasoning traces.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Reasoning/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Reasoning/PROMPTS.md)

## Official source

[https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf](https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
