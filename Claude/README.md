# VibeAI — Claude

A model-specific instruction library for Anthropic Claude 5.5 and safeguarded Fable/Mythos 5.2 targets.

## Start here

- [Model selection and direct instruction links](START-HERE.md)
- [Complete model catalog](MODELS.md)
- [Quality standard](QUALITY.md)
- [Changelog](CHANGELOG.md)

## Directory structure

- [Claude 5](./Claude-5/README.md) — Fable, Mythos, Opus, Sonnet, and Haiku variants.

Every exact model directory contains a self-contained SYSTEM.md, a PROMPTS.md with independent workflows, and a README.md describing its model target. The hierarchy is platform → generation/family → exact model.

## Engineering principle

These instructions are designed to improve actual software-engineering execution, not just increase the number of rules. When repository tools are available, the model must inspect the real codebase, understand architecture and contracts, implement the complete requested change, add tests, run checks, recover from failures, and review the final diff. If tools are unavailable, it must not pretend to have edited files or executed tests.

## Compatibility and status

Claude Fable 5.2 is available with safeguards. Claude Mythos 5.2 is restricted to vetted organizations. Opus 5.5, Sonnet 5.5, and Haiku 5.5 have distinct performance and workload profiles; do not treat them as interchangeable. Earlier Claude 4 targets are not included in this initial collection.

A VibeAI instruction does not upgrade the underlying model, force an interface to load a URL, grant tools, or override platform policies. Availability and behavior depend on model snapshot, account, endpoint, deployment, and region.

## Official references

- [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)
- [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)
- [Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5)
- [Claude Code project memory](https://docs.anthropic.com/en/docs/claude-code/memory)

**Collection version:** 1.0.0. Editorially reviewed; not benchmark-tested.
