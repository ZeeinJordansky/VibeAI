# VibeAI — Mistral collection

Model-specific operating instructions and task workflows for Mistral AI targets.

## Quick selection

| Model | Intended use | Instruction |
|---|---|---|
| Mistral Large 4 | Flagship agentic coding, complex professional reasoning and advanced tool workflows | [SYSTEM](./Mistral-4/Mistral-Large-4/SYSTEM.md) · [PROMPTS](./Mistral-4/Mistral-Large-4/PROMPTS.md) |
| Mistral Small 4 | Efficient instruction following, reasoning, coding and practical agent execution | [SYSTEM](./Mistral-4/Mistral-Small-4/SYSTEM.md) · [PROMPTS](./Mistral-4/Mistral-Small-4/PROMPTS.md) |
| Ministral 3 14B | Higher-capacity compact deployment, local coding and multimodal workloads | [SYSTEM](./Ministral-3/Ministral-3-14B/SYSTEM.md) · [PROMPTS](./Ministral-3/Ministral-3-14B/PROMPTS.md) |
| Ministral 3 8B | Balanced local inference, practical coding and resource-aware multimodal tasks | [SYSTEM](./Ministral-3/Ministral-3-8B/SYSTEM.md) · [PROMPTS](./Ministral-3/Ministral-3-8B/PROMPTS.md) |
| Ministral 3 3B | Small-footprint edge inference, extraction, classification and bounded code assistance | [SYSTEM](./Ministral-3/Ministral-3-3B/SYSTEM.md) · [PROMPTS](./Ministral-3/Ministral-3-3B/PROMPTS.md) |
| Magistral Medium | Deliberate multilingual reasoning and complex analysis | [SYSTEM](./Magistral/Magistral-Medium/SYSTEM.md) · [PROMPTS](./Magistral/Magistral-Medium/PROMPTS.md) |
| Magistral Small | Efficient reasoning for bounded analytical and coding tasks | [SYSTEM](./Magistral/Magistral-Small/SYSTEM.md) · [PROMPTS](./Magistral/Magistral-Small/PROMPTS.md) |

## How to apply

1. Confirm the exact model and product surface you are using.
2. Open the corresponding SYSTEM.md; load it using a supported system/project instruction field or copy its contents where supported.
3. Choose one task-specific workflow from PROMPTS.md.
4. Verify current endpoint, tool, modality, access and context behavior in the official documentation before relying on them.

A raw URL is a pointer, not a technical injection mechanism. It does not install instructions, change model weights or grant capabilities. Availability and tool support can vary across product app, API, region, plan and third-party deployments.

## Engineering expectations

Coding instructions require repository inspection, root-cause analysis, complete integration, tests, iterative repair and final diff review. If the actual surface has no repository/editor/shell tools, the model must provide a precise handoff and explicitly say that no files were changed or checks executed.

## Catalog and maintenance

- [Model registry](../docs/MODEL-REGISTRY.json)
- [Quality standard](../QUALITY.md)
- [Maintenance policy](./MAINTENANCE.md)
- [Changelog](./CHANGELOG.md)
- [Official sources](https://docs.mistral.ai/models)
