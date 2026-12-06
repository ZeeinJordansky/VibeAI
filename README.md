# VibeAI

<p align="center">
  <strong>Model-specific instructions and task workflows for AI systems.</strong><br />
  <sub>One target model. A deliberate operating method. Practical prompts designed for real tasks.</sub>
</p>

<p align="center">
  <a href="Gemini/START-HERE.md">Google Gemini</a> ·
  <a href="ChatGPT/START-HERE.md">ChatGPT</a> ·
  <a href="Readme-Russian.md">Русский README</a> ·
  <a href="QUALITY.md">Quality standard</a> ·
  <a href="https://github.com/ZeeinJordansky/VibeAI/issues">Issues</a> ·
  <a href="LICENSE">MIT License</a>
</p>

## What is VibeAI?

VibeAI is a curated, versioned library of persistent AI operating instructions and task-specific prompts. It is organized by platform, model family, and exact target model. Each model directory contains its own SYSTEM.md, PROMPTS.md, and README.md.

**Core principle:** model-specific instructions define a meaningful workflow for the target—not merely generic text with a different model name.

## Collections

### Google Gemini
- [Gemini model catalog and direct links](Gemini/START-HERE.md)
- [Gemini 3](Gemini/Gemini-3/README.md)
- [Gemini 4](Gemini/Gemini-4/README.md)

### ChatGPT
- [ChatGPT model catalog and direct links](ChatGPT/START-HERE.md)
- [GPT-6 family](ChatGPT/GPT-6/README.md)
- [GPT-5.6 family](ChatGPT/GPT-5.6/README.md)

### Русский язык
- [Read the Russian README](Readme-Russian.md)

## How to use

1. Select the platform and exact model or product experience.
2. Use SYSTEM.md for persistent operating guidance, or choose one relevant PROMPTS.md scenario for a single task.
3. If the interface supports reading external URLs, provide the raw file link. Otherwise copy the content into a supported instruction field or the current conversation.
4. For persistence across chats, use the platform's supported project or custom-instruction feature.

A URL does not install an instruction, change model weights, or guarantee that a model will fetch the file. Tool access and persistence depend on the selected product surface, settings, account permissions, and available integrations. VibeAI cannot grant missing capabilities.

## Engineering philosophy

For coding requests, VibeAI instructions emphasize repository understanding, sound architecture choices, complete implementation across affected layers, tests, iterative debugging, and final diff review. The goal is not merely to tell an AI which rules to follow, but to help it produce better, verified code when the necessary tools are available.

## Quality and validation

VibeAI separates editorial review from empirical testing. The current v2.1.0 ChatGPT materials are editorially reviewed; they are not benchmark-certified. No measured performance improvement is claimed without reproducible baseline comparisons.

See the [VibeAI quality standard](QUALITY.md) for acceptance criteria and testing protocol.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the project quality standard before changing an instruction. Preserve the platform → family → model directory structure.

## License

VibeAI is distributed under the [MIT License](LICENSE), unless a subdirectory states otherwise.
