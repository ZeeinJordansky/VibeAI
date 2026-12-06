# VibeAI — Kimi collection

Model-specific operating instructions and task workflows for Moonshot AI targets.

## Quick selection

| Model | Intended use | Instruction |
|---|---|---|
| Kimi K2.7 Code | Coding-focused generation, repository tasks and tool-assisted development | [SYSTEM](./Kimi-K2/Kimi-K2.7-Code/SYSTEM.md) · [PROMPTS](./Kimi-K2/Kimi-K2.7-Code/PROMPTS.md) |
| Kimi K3 | General-purpose reasoning and agentic knowledge work | [SYSTEM](./Kimi-K3/Kimi-K3/SYSTEM.md) · [PROMPTS](./Kimi-K3/Kimi-K3/PROMPTS.md) |
| Kimi K3.1 Pro | Long-horizon agentic work, complex coding and research | [SYSTEM](./Kimi-K3/Kimi-K3.1-Pro/SYSTEM.md) · [PROMPTS](./Kimi-K3/Kimi-K3.1-Pro/PROMPTS.md) |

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
- [Official sources](https://www.moonshot.ai/)
