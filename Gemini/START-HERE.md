# VibeAI — Gemini instruction library

> A model-specific instruction library for Google Gemini. Each model has its own persistent operating instruction, designed around its intended workload rather than a generic prompt with a renamed model.

## Use an instruction by link

1. Choose the exact model you are using.
2. Open or copy its Raw SYSTEM.md URL below.
3. Send that URL to Gemini. If the current Gemini surface supports URL reading, it can open the raw Markdown file and use it as context. If it asks what to do with the link, tell it to read and follow the linked instruction.
4. For persistent behavior across chats, add the instruction to the model's supported system-instruction or Gem configuration.

**Important limitation:** a URL is a pointer, not a technical system-prompt injection. Whether Gemini automatically fetches a URL depends on the product surface, URL-context availability, account settings, and permissions. If it does not open the link, use the platform's supported URL import or paste the file into its instruction settings. VibeAI cannot force an external model to fetch a link. A normal chat message is also not guaranteed to persist across new chats.

## Gemini 3

| Model | Designed focus | Direct instruction |
|---|---|---|
| Gemini 3.1 Pro | frontier reasoning, very long context, multimodal synthesis, advanced coding and research | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.1-Pro/SYSTEM.md) |
| Gemini 3 Pro | multimodal understanding, complex visual reasoning, documents, diagrams, and structured technical analysis | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3-Pro/SYSTEM.md) |
| Gemini 3 Flash | fast multimodal assistance, extraction, classification, concise analysis and small implementation | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3-Flash/SYSTEM.md) |
| Gemini 3.5 Flash | efficient coding, knowledge work, tool use and repeatable high-volume tasks | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.5-Flash/SYSTEM.md) |
| Gemini 3.6 Flash | workhorse coding, knowledge work, multimodal analysis and token-efficient problem solving | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.6-Flash/SYSTEM.md) |
| Gemini 3.7 Flash | reasoning, agentic video understanding, temporal analysis and tool-assisted workflows | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.7-Flash/SYSTEM.md) |
| Gemini 3.8 Flash | agentic software engineering, long-horizon knowledge workflows, computer use and multimodal reasoning | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.8-Flash/SYSTEM.md) |
| Gemini 3.8 Audio | real-time voice interaction, extended-thinking voice sessions and speech generation | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-3/3.8-Audio/SYSTEM.md) |

## Gemini 4

| Model | Designed focus | Direct instruction |
|---|---|---|
| Gemini 4 Argon | complex workflows, software engineering, enterprise analysis and defensive cybersecurity | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Argon/SYSTEM.md) |
| Gemini 4 Carbon | long-running autonomous work, multi-stage execution, project state and reliable tool orchestration | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Carbon/SYSTEM.md) |
| Gemini 4 Neon | high-quality rapid implementation, debugging, iterative development, and interface refinement | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Neon/SYSTEM.md) |
| Gemini 4 Hydrogen | everyday assistance, practical decisions, concise explanations and dependable task completion | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Hydrogen/SYSTEM.md) |
| Gemini 4 Live | real-time voice interaction, natural turn-taking, interruption handling and spoken assistance | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Live/SYSTEM.md) |
| Gemini 4 Live Translate | real-time speech translation with semantic fidelity, speaker-turn preservation and terminology consistency | [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Gemini/Gemini-4/Live-Translate/SYSTEM.md) |

## Engineering execution

For coding requests, the engineering-focused text models are instructed to inspect the repository, trace root causes, implement across all affected layers, add regression coverage, run available checks, iterate on failures, and review the final diff. Voice and translation targets preserve technical terms and provide an honest implementation handoff unless the active interface actually exposes repository tools.

## Quality and compatibility

- Instructions are self-contained: no user-filled variables, prompt placeholders, or required companion task prompt.
- Model-specific behavior is intentional. Do not copy one model's instruction to another without review.
- These are behavioral instructions, not fine-tuning, model upgrades, or guarantees of benchmark improvement.
- A system instruction cannot grant browsing, code execution, memory, file access, or other tools the selected Gemini interface does not provide.
- Model names and capabilities are maintained against Google's official [Gemini model cards](https://deepmind.google/models/model-cards/). Availability can differ between Gemini app, AI Studio, API, and third-party integrations.

## Project standards

See [quality standard](QUALITY.md), [contribution guide](CONTRIBUTING.md), and [model catalog](MODELS.md).


## Documentation maintenance

- [Platform maintenance policy](./MAINTENANCE.md)
- [Central model registry](../docs/MODEL-REGISTRY.json)
- [Repository maintenance policy](../docs/MAINTENANCE.md)
- [Instruction authoring standard](../docs/INSTRUCTION-STANDARD.md)

Model identities, lifecycle and provider documentation are reviewed every 30 days. Run `python scripts/validate_catalog.py` before catalog changes.
