# Grok 4 — model family

Model-specific VibeAI instructions for the xAI Grok family. Each exact model has its own persistent SYSTEM.md, task PROMPTS.md, and README.md.

| Model | Intended role | Access / note | Instruction | Prompts |
|---|---|---|---|---|
| Grok 4.7 | Frontier model for coding, agentic tasks, and knowledge work. | xAI API and supported partner surfaces; exact availability depends on account and endpoint. | [SYSTEM](./Grok-4.7/SYSTEM.md) | [PROMPTS](./Grok-4.7/PROMPTS.md) |
| Grok 4.6 | General-purpose Grok 4 model for reasoning, coding, and tool-assisted knowledge work. | xAI API and supported third-party providers; exact availability and aliases vary by endpoint. | [SYSTEM](./Grok-4.6/SYSTEM.md) | [PROMPTS](./Grok-4.6/PROMPTS.md) |
| Grok 4.5 | Earlier Grok 4 generation target retained in the xAI model catalog. | Provider- and account-dependent; check the current xAI model selector before targeting this snapshot. | [SYSTEM](./Grok-4.5/SYSTEM.md) | [PROMPTS](./Grok-4.5/PROMPTS.md) |
| Grok 4.3 | Long-context Grok 4 target for large-document and extended-context workflows. | xAI API and partner surfaces where the 4.3 endpoint is enabled. | [SYSTEM](./Grok-4.3/SYSTEM.md) | [PROMPTS](./Grok-4.3/PROMPTS.md) |
| Grok 4.20 Reasoning | Reasoning variant of Grok 4.20 for complex single-agent analysis. | xAI API and selected partner surfaces; verify the exact model ID and availability. | [SYSTEM](./Grok-4.20-Reasoning/SYSTEM.md) | [PROMPTS](./Grok-4.20-Reasoning/PROMPTS.md) |
| Grok 4.20 Non-Reasoning | Non-reasoning Grok 4.20 variant for latency-sensitive, well-defined tasks. | xAI API and selected partner surfaces; verify the exact model ID and availability. | [SYSTEM](./Grok-4.20-Non-Reasoning/SYSTEM.md) | [PROMPTS](./Grok-4.20-Non-Reasoning/PROMPTS.md) |
| Grok 4.20 Multi-Agent | Multi-agent Grok 4.20 deployment where collaborating agents work in parallel. | Specific multi-agent API endpoint and supported clusters; not equivalent to single-agent Grok availability. | [SYSTEM](./Grok-4.20-Multi-Agent/SYSTEM.md) | [PROMPTS](./Grok-4.20-Multi-Agent/PROMPTS.md) |

The library distinguishes exact model snapshots and variants. A family name alone does not guarantee that the same endpoint, context, reasoning mode, tools, or access level is available in every product.
