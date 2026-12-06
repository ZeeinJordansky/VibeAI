# VibeAI — Gemma instruction library

Select the exact model or product workflow actually exposed in your interface.

| Target | Type | Focus | Files |
|---|---|---|---|
| Gemma 4 E4B | model | Compact open model for edge, mobile and resource-constrained multimodal tasks | [SYSTEM](./Gemma-4/Gemma-4-E4B/SYSTEM.md) · [PROMPTS](./Gemma-4/Gemma-4-E4B/PROMPTS.md) |
| Gemma 4 12B | model | Open multimodal model for local and hosted text, vision and supported audio-input workflows | [SYSTEM](./Gemma-4/Gemma-4-12B/SYSTEM.md) · [PROMPTS](./Gemma-4/Gemma-4-12B/PROMPTS.md) |
| Gemma 4 26B MoE | model | Sparse mixture-of-experts multimodal reasoning with a stronger local/hosted capacity profile | [SYSTEM](./Gemma-4/Gemma-4-26B-MoE/SYSTEM.md) · [PROMPTS](./Gemma-4/Gemma-4-26B-MoE/PROMPTS.md) |

## How to apply

1. Confirm the exact model, product surface and serving endpoint.
2. Load the target SYSTEM.md through the supported system/project instruction field, or copy its contents when needed.
3. Choose one task-specific workflow from PROMPTS.md.
4. Verify current model access, modalities, context, tools, license and endpoint behavior in official documentation.

Important: a URL does not install an instruction or grant capabilities. Model access and supported tools vary between web app, IDE, CLI, API and third-party deployments.

## Engineering expectations

For implementation requests, inspect the actual repository, identify root cause, implement the complete integration, add tests, run checks, fix failures and review the final diff when the current surface provides the necessary tools. Otherwise, state the limitation and provide an actionable handoff.

See [MODELS.md](./MODELS.md), [MAINTENANCE.md](./MAINTENANCE.md), [CHANGELOG.md](./CHANGELOG.md), [quality standard](../QUALITY.md) and [central registry](../docs/MODEL-REGISTRY.json).
