# VibeAI

<p align="center">
  <strong>Model-specific instructions for better AI work.</strong><br />
  <sub>One model. One carefully engineered operating instruction. No generic prompt swaps.</sub>
</p>

<p align="center">
  <a href="https://github.com/ZeeinJordansky/VibeAI">Repository</a> ·
  <a href="https://github.com/ZeeinJordansky/VibeAI/tree/main/Gemini">Gemini collection</a> ·
  <a href="https://github.com/ZeeinJordansky/VibeAI/issues">Issues</a> ·
  <a href="LICENSE">MIT License</a>
</p>

---

## What is VibeAI?

VibeAI is a curated, versioned library of persistent AI instructions and practical workflows. It is organized by platform and exact model. Each instruction is designed to improve how a model interprets requests, uses available tools, handles evidence, completes work, and verifies results.

**Core rule:** model-specific instructions are authored for the target model—not copied across a family with the model name changed.

## Start here

### Google Gemini
- **[Choose a model and open its direct instruction link](Gemini/START-HERE.md)**
- [Gemini model catalog](Gemini/MODELS.md)
- [Quality standard](Gemini/QUALITY.md)
- [Contribution guide](Gemini/CONTRIBUTING.md)
- [Changelog](Gemini/CHANGELOG.md)

## How to use

1. Select the exact model and open its raw SYSTEM.md link.
2. Provide that link to the model if its interface can read external URLs.
3. For persistent behavior, configure the instruction in the platform's supported system-instruction or custom-assistant feature.

A URL alone cannot force an external AI to fetch content. URL access depends on the product interface and permissions. VibeAI instructions cannot grant tools or capabilities the model does not have.

## Quality over volume

VibeAI distinguishes editorial review from empirical testing. We do not claim benchmark gains without reproducible comparisons. Every instruction should be self-contained, model-specific, evidence-aware, safe, and maintainable.

## Project status

The Gemini collection is actively maintained. Instruction status is stated in each file. See the [Gemini changelog](Gemini/CHANGELOG.md) for updates.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the model-specific [quality standard](Gemini/QUALITY.md) before proposing changes.

## License

VibeAI is distributed under the [MIT License](LICENSE), unless a subdirectory states otherwise.
