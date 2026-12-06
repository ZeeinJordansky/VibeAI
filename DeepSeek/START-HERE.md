# VibeAI — DeepSeek collection

Model-specific operating instructions and task workflows for DeepSeek targets.

## Quick selection

| Model | Intended use | Instruction |
|---|---|---|
| DeepSeek V4 Pro | High-capability reasoning, complex coding and demanding agentic workflows | [SYSTEM](./DeepSeek-V4/DeepSeek-V4-Pro/SYSTEM.md) · [PROMPTS](./DeepSeek-V4/DeepSeek-V4-Pro/PROMPTS.md) |
| DeepSeek V4.1 Flash | Fast multimodal understanding, efficient coding and agent-oriented workflows | [SYSTEM](./DeepSeek-V4.1/DeepSeek-V4.1-Flash/SYSTEM.md) · [PROMPTS](./DeepSeek-V4.1/DeepSeek-V4.1-Flash/PROMPTS.md) |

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
- [Official sources](https://api-docs.deepseek.com/updates/)
