# Claude 5 — model family

Model-specific VibeAI instructions for the Anthropic Claude family. Each exact model has its own persistent SYSTEM.md, task PROMPTS.md, and README.md.

| Model | Intended role | Access / note | Instruction | Prompts |
|---|---|---|---|---|
| Claude Fable 5.2 | Highest-capability safeguarded model for difficult, open-ended technical and knowledge work. | Generally available with safeguards; Claude Platform, Claude.ai and supported cloud platforms. Model access and quotas vary by plan and provider. | [SYSTEM](./Claude-Fable-5.2/SYSTEM.md) | [PROMPTS](./Claude-Fable-5.2/PROMPTS.md) |
| Claude Mythos 5.2 | Restricted-access frontier model for vetted cybersecurity and life-sciences research. | Restricted. Available only to vetted organizations through Anthropic's Cyber Verification and Life Sciences Verification programs. Do not assume the current user or interface has access. | [SYSTEM](./Claude-Mythos-5.2/SYSTEM.md) | [PROMPTS](./Claude-Mythos-5.2/PROMPTS.md) |
| Claude Opus 5.5 | High-capability hybrid reasoning model for serious coding, knowledge work, and long-running agents. | Claude.ai paid plans, Claude Platform, Claude Code, and supported cloud platforms; availability varies by account and provider. | [SYSTEM](./Claude-Opus-5.5/SYSTEM.md) | [PROMPTS](./Claude-Opus-5.5/PROMPTS.md) |
| Claude Sonnet 5.5 | Fast, capable model for scoped everyday engineering and professional workflows. | Claude.ai, Claude Platform, Claude Code, and supported cloud platforms; account and provider availability vary. | [SYSTEM](./Claude-Sonnet-5.5/SYSTEM.md) | [PROMPTS](./Claude-Sonnet-5.5/PROMPTS.md) |
| Claude Haiku 5.5 | Fast and efficient model for high-volume tasks, focused code changes, and bounded subagent work. | Claude.ai, Claude Platform, Claude Code, and supported cloud platforms; account and provider availability vary. | [SYSTEM](./Claude-Haiku-5.5/SYSTEM.md) | [PROMPTS](./Claude-Haiku-5.5/PROMPTS.md) |

The library distinguishes exact model snapshots and variants. A family name alone does not guarantee that the same endpoint, context, reasoning mode, tools, or access level is available in every product.
