# VibeAI — Qwen collection

Model-specific operating instructions and task workflows for Alibaba Cloud / Qwen targets.

## Quick selection

| Model | Intended use | Instruction |
|---|---|---|
| Qwen3.8 Flash | Fast general assistance, efficient coding and high-throughput agentic tasks | [SYSTEM](./Qwen-3/Qwen3.8-Flash/SYSTEM.md) · [PROMPTS](./Qwen-3/Qwen3.8-Flash/PROMPTS.md) |
| Qwen Audio 3.1 Live | Real-time speech interaction and streaming audio workflows | [SYSTEM](./Qwen-3/Qwen-Audio-3.1-Live/SYSTEM.md) · [PROMPTS](./Qwen-3/Qwen-Audio-3.1-Live/PROMPTS.md) |
| Qwen4 Max | Advanced multimodal reasoning, coding, tool use and agentic workflows | [SYSTEM](./Qwen-4/Qwen4-Max/SYSTEM.md) · [PROMPTS](./Qwen-4/Qwen4-Max/PROMPTS.md) |
| Qwen4 35B A3B | Sparse mixture-of-experts reasoning with a compact active parameter budget and long-context tasks | [SYSTEM](./Qwen-4/Qwen4-35B-A3B/SYSTEM.md) · [PROMPTS](./Qwen-4/Qwen4-35B-A3B/PROMPTS.md) |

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
- [Official sources](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
