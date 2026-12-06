# ChatGPT — VibeAI instruction library

A model-aware collection of persistent instructions and practical prompts for ChatGPT.

## Current collection

| Model family | Operating instruction | Task prompts |
|---|---|---|
| GPT-6 | [SYSTEM.md](GPT-6/SYSTEM.md) | [PROMPTS.md](GPT-6/PROMPTS.md) |

## Which file should I use?

- **SYSTEM.md** defines persistent operating behavior: task execution, tool honesty, evidence handling, coding discipline, and verification.
- **PROMPTS.md** contains reusable task-specific prompts for focused work. Use one prompt when a task needs a specialized workflow; do not stack unrelated prompts.

## Applying the instruction

For persistent behavior, place the SYSTEM.md content in the ChatGPT interface's supported custom-instruction or project-instruction field, where available. If your interface supports reading external URLs, you may provide the raw file URL; otherwise paste the content.

A link does not automatically install an instruction, change model weights, or guarantee that ChatGPT will fetch the file. Tool availability depends on the selected ChatGPT model, plan, settings, and conversation surface. Never assume a tool is available just because an instruction mentions it.

## Scope and validation

This collection targets ChatGPT using GPT-6. The instruction is written for ChatGPT's tool-using conversational environment and distinguishes model behavior from product capabilities. It is editorially reviewed, not benchmark-certified. No measured performance gain is claimed without reproducible testing.
