# VibeAI — Google Gemini

A model-specific library of persistent instructions for Gemini 3 and Gemini 4. Every model has its own operating standard; instructions are self-contained and do not require a separate task prompt.

## Start here
- [Choose a model and open its direct instruction URL](START-HERE.md)
- [Model catalog](MODELS.md)
- [Quality standard](QUALITY.md)
- [Changelog](CHANGELOG.md)
- [Contribution guide](CONTRIBUTING.md)

## Design principles
- Model-specific, not generic name-swapped prompts.
- Self-contained instructions without user-filled placeholders.
- Clear boundaries around tool availability and external actions.
- Evidence-based claims and explicit uncertainty.
- Editorial review kept separate from empirical testing.

**Compatibility note:** link fetching depends on the Gemini interface. A URL cannot force a model to retrieve or persist an instruction. See [START-HERE.md](START-HERE.md).

Official references: [Gemini models](https://deepmind.google/models/gemini/) · [Google DeepMind model cards](https://deepmind.google/models/model-cards/) · [Gemini API documentation](https://ai.google.dev/gemini-api/docs).
