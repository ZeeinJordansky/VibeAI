# ChatGPT — VibeAI

A model-specific library of persistent operating instructions and ready-to-use task workflows for ChatGPT models and experiences.

## Start here

- [Choose a model and open direct instruction links](START-HERE.md)
- [ChatGPT model catalog](MODELS.md)
- [Quality guidance](QUALITY.md)
- [Collection changelog](CHANGELOG.md)

## Coverage

VibeAI now covers two model generations:
- **GPT-6:** regular Chat experience, Sol, Astra, GPT-6.2 Astra/Sol, GPT-6.1 Sol/Terra, GPT-6 Luna, and restricted Rosalind Research.
- **GPT-5.6:** Sol, Sol Pro, Terra, and Luna, including clearly marked lifecycle notes for models with announced retirement.

Every concrete model directory owns SYSTEM.md, PROMPTS.md, and README.md. This mirrors the Gemini directory pattern: platform → generation/family → exact model.

## Implementation-first engineering

The coding instructions do not stop at generic rules. They require repository inspection, architectural understanding, root-cause analysis, complete cross-layer implementation, automated tests, iterative fixes based on actual output, and final diff review when appropriate tools are available.

## Product-surface accuracy

Chat, Work, Codex, and API expose different model selections. Some model names power a product selection without appearing as an independent Chat option; others are limited to Work/Codex, API, or approved research access. See the [model catalog](MODELS.md) and official references there.

## Validation

Version 2.1.0 materials are editorially reviewed, not benchmark-tested. Model-specific guidance is not a model upgrade, a guarantee of tool access, or proof of improved benchmark performance.
