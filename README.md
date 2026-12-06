# VibeAI

<p align="center">
  <strong>Model-specific instructions for better AI work.</strong><br />
  <sub>One model. One carefully engineered operating instruction. No generic prompt swaps.</sub>
</p>

<p align="center">
  <a href="https://github.com/ZeeinJordansky/VibeAI">Repository</a> ·
  <a href="Gemini/START-HERE.md">Gemini collection</a> ·
  <a href="ChatGPT/START-HERE.md">ChatGPT collection</a> ·
  <a href="Readme-Russian.md">Русский README</a> ·
  <a href="https://github.com/ZeeinJordansky/VibeAI/issues">Issues</a> ·
  <a href="LICENSE">MIT License</a>
</p>

---

## What is VibeAI?

VibeAI is a curated, versioned library of persistent AI instructions and practical workflows. It is organized by platform and exact model. Each instruction is designed to improve how a model interprets requests, uses available tools, handles evidence, completes work, and verifies results.

**Core rule:** model-specific instructions are authored for the target model—not copied across a family with the model name changed.

## Start here

### Google Gemini
- **[Choose a Gemini model](Gemini/START-HERE.md)**
- [Gemini model catalog](Gemini/MODELS.md)
- [Gemini quality standard](Gemini/QUALITY.md)

### ChatGPT
- **[Choose a ChatGPT instruction](ChatGPT/START-HERE.md)**
- [GPT-6 operating instruction](ChatGPT/GPT-6/SYSTEM.md)
- [GPT-6 practical prompt library](ChatGPT/GPT-6/PROMPTS.md)

### Русский язык
- **[Читать README на русском](Readme-Russian.md)**

## How to use

1. Select the exact platform and model.
2. Open the corresponding SYSTEM.md for persistent behavior, or PROMPTS.md for a specific task.
3. If the interface supports reading external URLs, provide the raw file link. Otherwise, copy the content into the platform's supported instruction field or use it directly in a conversation.
4. For persistent behavior, configure the instruction in the platform's supported system-instruction or custom-assistant feature.

A URL alone cannot force an external AI to fetch content. URL access depends on the product interface, settings, and permissions. VibeAI instructions cannot grant tools or capabilities the model does not have.

## Quality over volume

VibeAI distinguishes editorial review from empirical testing. We do not claim benchmark gains without reproducible comparisons. Every instruction should be self-contained, model-aware, evidence-conscious, safe, and maintainable.

## Project status

The Gemini and ChatGPT collections are maintained independently. Each file states its scope and validation status. Editorial review is not the same as benchmark certification.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the relevant platform quality guidance before proposing changes.

## License

VibeAI is distributed under the [MIT License](LICENSE), unless a subdirectory states otherwise.
