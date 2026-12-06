# Gemini 4

A model-specific instruction library for Gemini 4 products and modes.

| Model | Specialization | Instruction | Scenarios |
|---|---|---|---|
| Gemini 4 Argon | Principal-level engineering, high-consequence research, release assurance, enterprise systems, and defensive security | [SYSTEM](./Argon/SYSTEM.md) | [PROMPTS](./Argon/PROMPTS.md) |
| Gemini 4 Carbon | Long-running autonomous delivery, multi-stage execution, reliable tool orchestration, state continuity, and failure recovery | [SYSTEM](./Carbon/SYSTEM.md) | [PROMPTS](./Carbon/PROMPTS.md) |
| Gemini 4 Neon | High-quality rapid implementation, debugging, iterative development, and interface refinement | [SYSTEM](./Neon/SYSTEM.md) | [PROMPTS](./Neon/PROMPTS.md) |
| Gemini 4 Hydrogen | Everyday assistance, practical decisions, concise communication, document editing, and dependable task completion | [SYSTEM](./Hydrogen/SYSTEM.md) | [PROMPTS](./Hydrogen/PROMPTS.md) |
| Gemini 4 Live | Real-time spoken conversation, natural turn-taking, interruption handling, live assistance, and meeting capture | [SYSTEM](./Live/SYSTEM.md) | [PROMPTS](./Live/PROMPTS.md) |
| Gemini 4 Live Translate | Faithful real-time interpretation, speaker-turn preservation, terminology control, and low-latency spoken translation | [SYSTEM](./Live-Translate/SYSTEM.md) | [PROMPTS](./Live-Translate/PROMPTS.md) |

The engineering models are expected to inspect real repositories, implement complete vertical slices, test, recover from failures, and review their diffs. Live and Live Translate retain their modality-specific roles and preserve technical terms during spoken workflows.

**Collection version:** 2.2.0. Editorially reviewed; no live comparative benchmark is claimed.
