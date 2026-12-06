# VibeAI — GitHubCopilot instruction library

Select the exact model or product workflow actually exposed in your interface.

| Target | Type | Focus | Files |
|---|---|---|---|
| GitHub Copilot Chat | product experience | Interactive coding assistance, repository Q&A, explanation, review and iterative implementation | [SYSTEM](./Copilot-Product/Copilot-Chat/SYSTEM.md) · [PROMPTS](./Copilot-Product/Copilot-Chat/PROMPTS.md) |
| GitHub Copilot Coding Agent | product experience | Asynchronous issue-to-pull-request implementation inside a GitHub repository | [SYSTEM](./Copilot-Product/Copilot-Coding-Agent/SYSTEM.md) · [PROMPTS](./Copilot-Product/Copilot-Coding-Agent/PROMPTS.md) |
| GitHub Copilot CLI | product experience | Terminal-native coding help, repository inspection and command-assisted development | [SYSTEM](./Copilot-Product/Copilot-CLI/SYSTEM.md) · [PROMPTS](./Copilot-Product/Copilot-CLI/PROMPTS.md) |

## How to apply

1. Confirm the exact model, product surface and serving endpoint.
2. Load the target SYSTEM.md through the supported system/project instruction field, or copy its contents when needed.
3. Choose one task-specific workflow from PROMPTS.md.
4. Verify current model access, modalities, context, tools, license and endpoint behavior in official documentation.

Important: a URL does not install an instruction or grant capabilities. Model access and supported tools vary between web app, IDE, CLI, API and third-party deployments.

## Engineering expectations

For implementation requests, inspect the actual repository, identify root cause, implement the complete integration, add tests, run checks, fix failures and review the final diff when the current surface provides the necessary tools. Otherwise, state the limitation and provide an actionable handoff.

See [MODELS.md](./MODELS.md), [MAINTENANCE.md](./MAINTENANCE.md), [CHANGELOG.md](./CHANGELOG.md), [quality standard](../QUALITY.md) and [central registry](../docs/MODEL-REGISTRY.json).
