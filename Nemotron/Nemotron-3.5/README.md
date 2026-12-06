# Nemotron 3.5 — model family

Model-specific VibeAI instructions for the NVIDIA Nemotron family. Each exact model has its own persistent SYSTEM.md, task PROMPTS.md, and README.md.

| Model | Intended role | Access / note | Instruction | Prompts |
|---|---|---|---|---|
| Nemotron 3.5 Super VL 120B-A12B | Early-access multimodal reasoning model for agentic, coding, and tool-calling workloads. | Early-access model listing on NVIDIA NIM at the time checked; access depends on endpoint eligibility. | [SYSTEM](./Nemotron-3.5-Super-VL-120B-A12B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5-Super-VL-120B-A12B/PROMPTS.md) |
| Nemotron 3.5 Lightning 30B-A3B | Efficient open MoE model for fast specialized agentic tasks. | Downloadable and NVIDIA NIM free-endpoint listing; availability and serving limits are provider-dependent. | [SYSTEM](./Nemotron-3.5-Lightning-30B-A3B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5-Lightning-30B-A3B/PROMPTS.md) |
| Nemotron 3.5 Bolt 74B-A9B | Open local-oriented agent model optimized for everyday tasks on NVIDIA RTX and DGX Spark systems. | Released for local NVIDIA RTX/DGX Spark deployment; practical availability depends on hardware, memory, and runtime. | [SYSTEM](./Nemotron-3.5-Bolt-74B-A9B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5-Bolt-74B-A9B/PROMPTS.md) |
| Nemotron 3.5 Bolt E4B | Compact open model optimized for efficient conversational agents on low-memory devices. | NVIDIA NIM listing and downloadable release; lightweight deployment still depends on runtime and quantization. | [SYSTEM](./Nemotron-3.5-Bolt-E4B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5-Bolt-E4B/PROMPTS.md) |

The library distinguishes exact model snapshots and variants. A family name alone does not guarantee that the same endpoint, context, reasoning mode, tools, or access level is available in every product.
