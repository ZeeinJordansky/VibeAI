# VibeAI — Claude instruction library

> A model-specific instruction library for Anthropic Claude 5.5 and safeguarded Fable/Mythos 5.2 targets.

## How to apply an instruction

1. Select the exact model or mode exposed by the product or endpoint you are using.
2. Open the corresponding Raw SYSTEM.md link below.
3. Load its content through the platform's supported system, project, or agent-instruction field. A URL is a pointer; it does not force the model to fetch the file.
4. For a single task, choose one prompt workflow from that model's PROMPTS.md.
5. Keep the model's access level and interface limitations in mind. A prompt cannot provide unavailable tools or permissions.

For Claude Code, project-level instructions can be placed in CLAUDE.md or AGENTS.md when supported by the installed version. Review existing instruction files first and merge the relevant content rather than overwriting project rules blindly. In Claude.ai, use the project's supported instructions area when available.

## Model links

| Model | Variant | Focus | Persistent instruction | Task prompt library |
|---|---|---|---|---|
| Claude Fable 5.2 | Fable 5.2 | Complex software migrations, architecture across repositories, ambiguous engineering programs, long-horizon agents, and research loops where results must be challenged and reproduced. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Fable-5.2/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Fable-5.2/PROMPTS.md) |
| Claude Mythos 5.2 | Mythos 5.2 | Authorized defensive security engineering, complex vulnerability assessment and remediation, and approved life-sciences research workflows. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Mythos-5.2/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Mythos-5.2/PROMPTS.md) |
| Claude Opus 5.5 | Opus 5.5 | Complex feature delivery, architecture, debugging across components, substantial refactoring, code review, and long-context repository work. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Opus-5.5/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Opus-5.5/PROMPTS.md) |
| Claude Sonnet 5.5 | Sonnet 5.5 | Practical feature work, bug fixes, codebase maintenance, UI implementation, tool-assisted coding, and polished technical deliverables. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Sonnet-5.5/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Sonnet-5.5/PROMPTS.md) |
| Claude Haiku 5.5 | Haiku 5.5 | Small patches, repetitive maintenance, summarization, triage, classification, test scaffolding, and well-defined coding subtasks. | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Haiku-5.5/SYSTEM.md) | [PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Claude/Claude-5/Claude-Haiku-5.5/PROMPTS.md) |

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
