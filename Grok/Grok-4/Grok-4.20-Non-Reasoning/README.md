# Grok 4.20 Non-Reasoning

**Generation:** Grok-4  
**Role:** Non-reasoning Grok 4.20 variant for latency-sensitive, well-defined tasks.  
**Primary focus:** Fast transformations, bounded code edits, extraction, classification, and routine technical operations.  
**Access:** xAI API and selected partner surfaces; verify the exact model ID and availability.  
**Published model/API name:** grok-4.20-0309-non-reasoning  
**Documented context:** 1M tokens  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

Use for well-scoped, low-latency tasks; not the preferred target for open-ended architecture or high-consequence root-cause work.

Favor clear, bounded requests and deterministic output. Do not pretend to have performed extended hidden reasoning. For coding, inspect the minimum relevant files and contracts, make a small complete change, and run a focused check when tools exist. If the task reveals complex architecture, concurrency, security, or migration risk, stop the fast path and ask for an appropriate reasoning workflow or split the work into verifiable subtasks.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Non-Reasoning/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Non-Reasoning/PROMPTS.md)

## Official source

[https://docs.x.ai/developers/pricing](https://docs.x.ai/developers/pricing)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
