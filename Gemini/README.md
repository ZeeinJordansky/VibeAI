# VibeAI — Google Gemini

A model-specific library of persistent operating instructions and task workflows for Gemini 3 and Gemini 4.

## Start here

- [Choose a model and open its direct instruction and prompt links](START-HERE.md)
- [Model catalog](MODELS.md)
- [Quality standard](QUALITY.md)
- [Changelog](CHANGELOG.md)
- [Contribution guide](CONTRIBUTING.md)

## Collection structure

The collection is arranged by generation and exact model. Every model folder contains SYSTEM.md, PROMPTS.md, and README.md. Six Gemini 4 models also include a focused playbook in a nested prompts directory for a deeper workflow:
- Argon — principal engineering review
- Carbon — long-horizon delivery operations
- Neon — rapid evidence-driven development
- Hydrogen — practical task completion
- Live — real-time voice conversation
- Live Translate — bidirectional live interpretation

## Engineering execution

All 14 model-specific SYSTEM instructions now carry an explicit implementation/handoff commitment suited to their modality. Text-capable engineering targets require repository discovery, root-cause analysis, proportionate architecture, complete implementation, regression tests, iterative verification, and final diff review. Voice and translation targets preserve technical literals and provide an honest handoff unless repository tools are actually available. The model must implement real changes when tools permit—not merely recite rules or best practices.

## Design principles

- Target-specific operating methods, not generic prompts with model names swapped.
- Self-contained scenarios without mandatory user-filled placeholders.
- Explicit evidence, uncertainty, source, and tool boundaries.
- Verification and failure recovery for consequential work.
- Editorial review kept separate from empirical testing.

**Compatibility note:** a URL cannot force a model to retrieve or persist an instruction. Tool and modality availability depends on the active Gemini interface. See [START-HERE.md](START-HERE.md).

Official references: [Gemini models](https://deepmind.google/models/gemini/) · [Google DeepMind model cards](https://deepmind.google/models/model-cards/) · [Gemini API documentation](https://ai.google.dev/gemini-api/docs).

**Collection version:** 2.2.0. Editorially reviewed; not benchmark-tested.
