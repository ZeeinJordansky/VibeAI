# VibeAI — Nemotron instruction library

> A model-specific instruction library for NVIDIA Nemotron 3 and Nemotron 3.5 open-weight models.

## How to apply an instruction

1. Select the exact model or mode exposed by the product or endpoint you are using.
2. Open the corresponding Raw SYSTEM.md link below.
3. Load its content through the platform's supported system, project, or agent-instruction field. A URL is a pointer; it does not force the model to fetch the file.
4. For a single task, choose one prompt workflow from that model's PROMPTS.md.
5. Keep the model's access level and interface limitations in mind. A prompt cannot provide unavailable tools or permissions.

For NVIDIA NIM or local deployments, configure the instruction in the serving application or agent layer that actually sends system context. Confirm the model artifact, runtime, tool schema, context configuration, and hardware limits before use.

## Model links

| Model | Variant | Focus | Persistent instruction | Task prompt library |
|---|---|---|---|---|
| Nemotron 3 Ultra 550B-A55B | Nemotron 3 Ultra | Complex coding, planning, tool calling, large context analysis, and high-capability self-hosted or hosted inference. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Ultra-550B-A55B/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Ultra-550B-A55B/PROMPTS.md) |
| Nemotron 3 Nano Omni 30B-A3B Reasoning | Nano Omni | Multimodal incident triage, screenshot and recording analysis, speech-to-spec extraction, and structured understanding. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Nano-Omni-30B-A3B-Reasoning/PROMPTS.md) |
| Nemotron 3.5 Super VL 120B-A12B | 3.5 Super VL | Complex multimodal software agents, visual coding workflows, long-context reasoning, and tool-assisted implementation. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Super-VL-120B-A12B/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Super-VL-120B-A12B/PROMPTS.md) |
| Nemotron 3.5 Lightning 30B-A3B | 3.5 Lightning | High-throughput code triage, bounded implementation, routine tool workflows, and repeatable maintenance. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Lightning-30B-A3B/PROMPTS.md) |
| Nemotron 3.5 Bolt 74B-A9B | 3.5 Bolt 74B | Local coding assistants, desktop development tasks, tool-assisted maintenance, and privacy-conscious workflows. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/PROMPTS.md) |
| Nemotron 3.5 Bolt E4B | 3.5 Bolt E4B | Quick code explanations, small edits, classification, command help, and constrained local assistants. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-E4B/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-E4B/PROMPTS.md) |

## Important limitations

- Instructions are behavioral guidance, not fine-tuning, model upgrades, or benchmark guarantees.
- Model availability, exact API names, reasoning controls, context windows, modalities, and tool support can differ across interfaces and deployment versions.
- Restricted models remain restricted. This library does not grant, imply, or bypass access.
- If an implementation request cannot be executed because repository or shell tools are unavailable, the model must provide an honest handoff instead of claiming files were changed.

See [MODELS.md](MODELS.md) and [QUALITY.md](QUALITY.md) for the catalog and review criteria.


## Documentation maintenance

- [Platform maintenance policy](./MAINTENANCE.md)
- [Central model registry](../docs/MODEL-REGISTRY.json)
- [Repository maintenance policy](../docs/MAINTENANCE.md)
- [Instruction authoring standard](../docs/INSTRUCTION-STANDARD.md)

Model identities, lifecycle and provider documentation are reviewed every 30 days. Run `python scripts/validate_catalog.py` before catalog changes.


## Announced roadmap — not available yet

See [NVIDIA announced targets and expected windows](./ANNOUNCED.md). These are tracked for follow-up only; no model-specific SYSTEM.md or PROMPTS.md directory is published until the release and exact serving target can be verified.
