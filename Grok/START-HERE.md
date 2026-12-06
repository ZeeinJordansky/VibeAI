# VibeAI — Grok instruction library

> A model-specific instruction library for xAI Grok 4 general, reasoning, and multi-agent endpoints.

## How to apply an instruction

1. Select the exact model or mode exposed by the product or endpoint you are using.
2. Open the corresponding Raw SYSTEM.md link below.
3. Load its content through the platform's supported system, project, or agent-instruction field. A URL is a pointer; it does not force the model to fetch the file.
4. For a single task, choose one prompt workflow from that model's PROMPTS.md.
5. Keep the model's access level and interface limitations in mind. A prompt cannot provide unavailable tools or permissions.

For grok.com or API integrations, use the system/instructions field provided by the active product or SDK. Do not assume a website chat, API endpoint, and third-party host expose identical model snapshots or tools.

## Model links

| Model | Variant | Focus | Persistent instruction | Task prompt library |
|---|---|---|---|---|
| Grok 4.7 | 4.7 | Repository-level implementation, debugging, multi-step tool workflows, and complex professional tasks. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.7/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.7/PROMPTS.md) |
| Grok 4.6 | 4.6 | Reliable implementation, debugging, technical research, and multimodal context when supported. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.6/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.6/PROMPTS.md) |
| Grok 4.5 | 4.5 | General coding, knowledge work, and tool-assisted analysis where the exact endpoint remains available. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.5/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.5/PROMPTS.md) |
| Grok 4.3 | 4.3 | Large technical specifications, broad code context, document-to-code synthesis, and long migration reviews. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.3/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.3/PROMPTS.md) |
| Grok 4.20 Reasoning | 4.20 Reasoning | Multi-step reasoning, root-cause analysis, demanding technical problems, and deliberate implementation planning. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Reasoning/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Reasoning/PROMPTS.md) |
| Grok 4.20 Non-Reasoning | 4.20 Non-Reasoning | Fast transformations, bounded code edits, extraction, classification, and routine technical operations. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Non-Reasoning/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Non-Reasoning/PROMPTS.md) |
| Grok 4.20 Multi-Agent | 4.20 Multi-Agent | Deep research, independent codebase reviews, broad design exploration, and complex tasks that benefit from parallel perspectives. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Multi-Agent/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Grok/Grok-4/Grok-4.20-Multi-Agent/PROMPTS.md) |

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
