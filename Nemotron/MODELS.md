# Nemotron model catalog

**Collection version:** 1.0.0  
**Snapshot checked:** 6 December 2026

| Exact model | Role | Access / status | Persistent instruction | Task workflows |
|---|---|---|---|---|
| Nemotron 3 Ultra 550B-A55B | Large open-weight reasoning and agentic model for demanding long-context work. | Downloadable open model and supported NVIDIA NIM endpoint; infrastructure and serving requirements are substantial. | [SYSTEM](./Nemotron-3/Nemotron-3-Ultra-550B-A55B/SYSTEM.md) | [PROMPTS](./Nemotron-3/Nemotron-3-Ultra-550B-A55B/PROMPTS.md) |
| Nemotron 3 Nano Omni 30B-A3B Reasoning | Open multimodal reasoning model for text, images, video, and speech. | Downloadable or hosted provider availability depends on the named endpoint and release packaging. | [SYSTEM](./Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/SYSTEM.md) | [PROMPTS](./Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/PROMPTS.md) |
| Nemotron 3.5 Super VL 120B-A12B | Early-access multimodal reasoning model for agentic, coding, and tool-calling workloads. | Early-access model listing on NVIDIA NIM at the time checked; access depends on endpoint eligibility. | [SYSTEM](./Nemotron-3.5/Nemotron-3.5-Super-VL-120B-A12B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5/Nemotron-3.5-Super-VL-120B-A12B/PROMPTS.md) |
| Nemotron 3.5 Lightning 30B-A3B | Efficient open MoE model for fast specialized agentic tasks. | Downloadable and NVIDIA NIM free-endpoint listing; availability and serving limits are provider-dependent. | [SYSTEM](./Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/PROMPTS.md) |
| Nemotron 3.5 Bolt 74B-A9B | Open local-oriented agent model optimized for everyday tasks on NVIDIA RTX and DGX Spark systems. | Released for local NVIDIA RTX/DGX Spark deployment; practical availability depends on hardware, memory, and runtime. | [SYSTEM](./Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/PROMPTS.md) |
| Nemotron 3.5 Bolt E4B | Compact open model optimized for efficient conversational agents on low-memory devices. | NVIDIA NIM listing and downloadable release; lightweight deployment still depends on runtime and quantization. | [SYSTEM](./Nemotron-3.5/Nemotron-3.5-Bolt-E4B/SYSTEM.md) | [PROMPTS](./Nemotron-3.5/Nemotron-3.5-Bolt-E4B/PROMPTS.md) |

## Scope

This catalog records the model targets for which VibeAI provides dedicated instructions. It is not a guarantee of availability in every first-party application, API, provider, or region. Use the exact target shown by the selected interface. Do not silently substitute a newer or older snapshot.

See [START-HERE.md](START-HERE.md) for direct raw links and installation guidance.


## Announced roadmap — not yet released

As checked on 6 December 2026, NVIDIA has announced but not yet released the following targets:

| Target | Expected window | Current status | VibeAI instruction |
|---|---|---|---|
| Nemotron 3.5 Decision | Mid-December 2026 | Announced only | Not created before release |
| Nemotron 4 Super | Early 2027 | Announced only | Not created before release |

Source: [NVIDIA official announcement](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries/). Re-check after the announced window. Do not treat roadmap dates as proof of availability. See [ANNOUNCED.md](ANNOUNCED.md) and [central model registry](../docs/MODEL-REGISTRY.json).
