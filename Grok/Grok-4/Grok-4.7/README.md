# Grok 4.7

**Generation:** Grok-4  
**Role:** Frontier model for coding, agentic tasks, and knowledge work.  
**Primary focus:** Repository-level implementation, debugging, multi-step tool workflows, and complex professional tasks.  
**Access:** xAI API and supported partner surfaces; exact availability depends on account and endpoint.  
**Published model/API name:** grok-4.7  
**Documented context:** 500K tokens  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

The latest Grok 4 family target in the checked xAI pricing/model documentation, with a 500K context window and configurable reasoning effort on the documented endpoint.

Use reasoning effort controls only when the serving surface exposes them; the published endpoint documents low, medium, high, and xhigh options. For code, inspect the repository and prove the requested behavior through tests, not just persuasive explanation. Use function calling and structured outputs only when enabled by the endpoint. Treat web or X information as retrieved evidence requiring source and date checks, not as privileged ground truth.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.7/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.7/PROMPTS.md)

## Official source

[https://docs.x.ai/developers/models/grok-4.7](https://docs.x.ai/developers/models/grok-4.7)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
