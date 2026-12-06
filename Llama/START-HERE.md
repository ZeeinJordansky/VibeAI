# VibeAI — Llama instruction library

Select the exact model or product workflow actually exposed in your interface.

| Target | Type | Focus | Files |
|---|---|---|---|
| Llama 4 Scout | model | Open-weight multimodal workloads, long-context retrieval and local or hosted deployment | [SYSTEM](./Llama-4/Llama-4-Scout/SYSTEM.md) · [PROMPTS](./Llama-4/Llama-4-Scout/PROMPTS.md) |
| Llama 4 Maverick | model | Higher-capacity open-weight multimodal reasoning and complex hosted or self-hosted applications | [SYSTEM](./Llama-4/Llama-4-Maverick/SYSTEM.md) · [PROMPTS](./Llama-4/Llama-4-Maverick/PROMPTS.md) |

## How to apply

1. Confirm the exact model, product surface and serving endpoint.
2. Load the target SYSTEM.md through the supported system/project instruction field, or copy its contents when needed.
3. Choose one task-specific workflow from PROMPTS.md.
4. Verify current model access, modalities, context, tools, license and endpoint behavior in official documentation.

Important: a URL does not install an instruction or grant capabilities. Model access and supported tools vary between web app, IDE, CLI, API and third-party deployments.

## Engineering expectations

For implementation requests, inspect the actual repository, identify root cause, implement the complete integration, add tests, run checks, fix failures and review the final diff when the current surface provides the necessary tools. Otherwise, state the limitation and provide an actionable handoff.

See [MODELS.md](./MODELS.md), [MAINTENANCE.md](./MAINTENANCE.md), [CHANGELOG.md](./CHANGELOG.md), [quality standard](../QUALITY.md) and [central registry](../docs/MODEL-REGISTRY.json).
