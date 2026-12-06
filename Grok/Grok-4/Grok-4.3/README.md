# Grok 4.3

**Generation:** Grok-4  
**Role:** Long-context Grok 4 target for large-document and extended-context workflows.  
**Primary focus:** Large technical specifications, broad code context, document-to-code synthesis, and long migration reviews.  
**Access:** xAI API and partner surfaces where the 4.3 endpoint is enabled.  
**Published model/API name:** grok-4.3  
**Documented context:** 1M tokens in published xAI pricing  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

The published xAI pricing catalog lists a 1M-token context for this target; actual limits can differ by endpoint or request mode.

Use long context to compare distant parts of a system, but do not blindly ingest every file. Select the relevant architecture, entry points, contracts, and test evidence. Maintain a source map so a conclusion can be traced to specific code or documentation. For migrations, preserve invariants and test compatibility at each boundary; a large context window does not replace staged implementation.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.3/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.3/PROMPTS.md)

## Official source

[https://docs.x.ai/developers/pricing](https://docs.x.ai/developers/pricing)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
