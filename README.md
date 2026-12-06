# VibeAI

<p align="center">
  <strong>Model-specific instructions and task workflows for AI systems.</strong><br />
  <sub>One target model. A deliberate operating method. Practical prompts designed for real tasks.</sub>
</p>

<p align="center">
  <a href="Gemini/START-HERE.md">Google Gemini</a> ·
  <a href="ChatGPT/START-HERE.md">ChatGPT</a> ·
  <a href="Claude/START-HERE.md">Anthropic Claude</a> ·
  <a href="Grok/START-HERE.md">xAI Grok</a> ·
  <a href="Nemotron/START-HERE.md">NVIDIA Nemotron</a> ·
  <a href="Kimi/START-HERE.md">Kimi</a> ·
  <a href="Qwen/START-HERE.md">Qwen</a> ·
  <a href="DeepSeek/START-HERE.md">DeepSeek</a> ·
  <a href="Mistral/START-HERE.md">Mistral</a> ·
  <a href="GLM/START-HERE.md">GLM</a> ·
  <a href="GitHubCopilot/START-HERE.md">GitHub Copilot</a> ·
  <a href="Llama/START-HERE.md">Meta Llama</a> ·
  <a href="Gemma/START-HERE.md">Google Gemma</a> ·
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

### Anthropic Claude
- [Claude model catalog and direct links](Claude/START-HERE.md)
- [Claude 5 family](Claude/Claude-5/README.md)

### xAI Grok
- [Grok model catalog and direct links](Grok/START-HERE.md)
- [Grok 4 family](Grok/Grok-4/README.md)

### NVIDIA Nemotron
- [Nemotron model catalog and direct links](Nemotron/START-HERE.md)
- [Nemotron 3 family](Nemotron/Nemotron-3/README.md)
- [Nemotron 3.5 family](Nemotron/Nemotron-3.5/README.md)

### Русский язык
- [Read the Russian README](Readme-Russian.md)

## How to use

1. Select the platform and exact model or product experience.
2. Use SYSTEM.md for persistent operating guidance, or choose one relevant PROMPTS.md scenario for a single task.
3. If the interface supports reading external URLs, provide the raw file link. Otherwise copy the content into a supported instruction field or the current conversation.
4. For persistence across chats, use the platform's supported project or custom-instruction feature.

A URL does not install an instruction, change model weights, or guarantee that a model will fetch the file. Tool access and persistence depend on the selected product surface, settings, account permissions, and available integrations. VibeAI cannot grant missing capabilities.

## Engineering philosophy

For coding requests, VibeAI instructions emphasize repository understanding, sound architecture choices, complete implementation across affected layers, tests, iterative debugging, and final diff review. The goal is not merely to tell an AI which rules to follow, but to help it produce better, verified code when the necessary tools are available. Each model's system instruction adapts this workflow to its role, reasoning mode, and modalities.

## Quality and validation

VibeAI separates editorial review from empirical testing. The current materials are editorially reviewed; they are not benchmark-certified. No measured performance improvement is claimed without reproducible baseline comparisons.

See the [VibeAI quality standard](QUALITY.md) for acceptance criteria and testing protocol.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the project quality standard before changing an instruction. Preserve the platform → generation/family → exact model directory structure.

## License

VibeAI is distributed under the [MIT License](LICENSE), unless a subdirectory states otherwise.


## Additional collections

- [Kimi](Kimi/START-HERE.md)
- [Qwen](Qwen/START-HERE.md)
- [DeepSeek](DeepSeek/START-HERE.md)
- [Mistral](Mistral/START-HERE.md)
- [GLM](GLM/START-HERE.md)
- [GitHub Copilot](GitHubCopilot/START-HERE.md)
- [Meta Llama](Llama/START-HERE.md)
- [Google Gemma](Gemma/START-HERE.md)

## Documentation maintenance

The model catalog is maintained through a central [model registry](docs/MODEL-REGISTRY.json), a [maintenance policy](docs/MAINTENANCE.md), a [model instruction standard](docs/INSTRUCTION-STANDARD.md), and a weekly GitHub Actions validator. Run `python scripts/validate_catalog.py` locally before catalog changes.
