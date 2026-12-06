# VibeAI — Grok

A model-specific instruction library for xAI Grok 4 general, reasoning, and multi-agent endpoints.

## Start here

- [Model selection and direct instruction links](START-HERE.md)
- [Complete model catalog](MODELS.md)
- [Quality standard](QUALITY.md)
- [Changelog](CHANGELOG.md)

## Directory structure

- [Grok 4](./Grok-4/README.md) — Grok 4.7/4.6/4.5/4.3 and Grok 4.20 modes.

Every exact model directory contains a self-contained SYSTEM.md, a PROMPTS.md with independent workflows, and a README.md describing its model target. The hierarchy is platform → generation/family → exact model.

## Engineering principle

These instructions are designed to improve actual software-engineering execution, not just increase the number of rules. When repository tools are available, the model must inspect the real codebase, understand architecture and contracts, implement the complete requested change, add tests, run checks, recover from failures, and review the final diff. If tools are unavailable, it must not pretend to have edited files or executed tests.

## Compatibility and status

The catalog distinguishes Grok 4.7, earlier numbered model snapshots, and separate Grok 4.20 reasoning, non-reasoning, and multi-agent endpoints. Context windows and reasoning controls are taken from the linked xAI model/pricing documentation and may differ by endpoint or provider. Do not confuse Grok 4.20 with 4.2 or infer multi-agent execution from a single-agent endpoint.

A VibeAI instruction does not upgrade the underlying model, force an interface to load a URL, grant tools, or override platform policies. Availability and behavior depend on model snapshot, account, endpoint, deployment, and region.

## Official references

- [xAI model pricing and context overview](https://docs.x.ai/developers/pricing)
- [Grok 4.7 model page](https://docs.x.ai/developers/models/grok-4.7)
- [Grok 4.20 Multi-Agent model page](https://docs.x.ai/developers/models/grok-4.20-multi-agent-0309)
- [Grok 4.20 system card](https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf)

**Collection version:** 1.0.0. Editorially reviewed; not benchmark-tested.
