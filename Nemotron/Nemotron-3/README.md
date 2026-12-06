# Nemotron 3 — model family

Model-specific VibeAI instructions for the NVIDIA Nemotron family. Each exact model has its own persistent SYSTEM.md, task PROMPTS.md, and README.md.

| Model | Intended role | Access / note | Instruction | Prompts |
|---|---|---|---|---|
| Nemotron 3 Ultra 550B-A55B | Large open-weight reasoning and agentic model for demanding long-context work. | Downloadable open model and supported NVIDIA NIM endpoint; infrastructure and serving requirements are substantial. | [SYSTEM](./Nemotron-3-Ultra-550B-A55B/SYSTEM.md) | [PROMPTS](./Nemotron-3-Ultra-550B-A55B/PROMPTS.md) |
| Nemotron 3 Nano Omni 30B-A3B Reasoning | Open multimodal reasoning model for text, images, video, and speech. | Downloadable or hosted provider availability depends on the named endpoint and release packaging. | [SYSTEM](./Nemotron-3-Nano-Omni-30B-A3B-Reasoning/SYSTEM.md) | [PROMPTS](./Nemotron-3-Nano-Omni-30B-A3B-Reasoning/PROMPTS.md) |

The library distinguishes exact model snapshots and variants. A family name alone does not guarantee that the same endpoint, context, reasoning mode, tools, or access level is available in every product.
