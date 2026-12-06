# VibeAI — Nemotron

A model-specific instruction library for NVIDIA Nemotron 3 and Nemotron 3.5 open-weight models.

## Start here

- [Model selection and direct instruction links](START-HERE.md)
- [Complete model catalog](MODELS.md)
- [Quality standard](QUALITY.md)
- [Changelog](CHANGELOG.md)

## Directory structure

- [Nemotron 3](./Nemotron-3/README.md) — Ultra and Nano Omni reasoning targets.
- [Nemotron 3.5](./Nemotron-3.5/README.md) — Super VL, Lightning, and Bolt variants.

Every exact model directory contains a self-contained SYSTEM.md, a PROMPTS.md with independent workflows, and a README.md describing its model target. The hierarchy is platform → generation/family → exact model.

## Engineering principle

These instructions are designed to improve actual software-engineering execution, not just increase the number of rules. When repository tools are available, the model must inspect the real codebase, understand architecture and contracts, implement the complete requested change, add tests, run checks, recover from failures, and review the final diff. If tools are unavailable, it must not pretend to have edited files or executed tests.

## Compatibility and status

This collection focuses on general-purpose reasoning, agentic, coding, and multimodal Nemotron models. Specialized embedding, reranking, OCR, document parsing, transcription, and safety classifiers are intentionally not presented as general coding assistants. Nemotron 3.5 Super VL is listed as early access. Nemotron 4 Super was announced on 1 December 2026 for expected availability in early 2027, so it is not represented as a released model here.

A VibeAI instruction does not upgrade the underlying model, force an interface to load a URL, grant tools, or override platform policies. Availability and behavior depend on model snapshot, account, endpoint, deployment, and region.

## Official references

- [NVIDIA NIM model catalog](https://build.nvidia.com/models?q=nvidia)
- [NVIDIA Nemotron research projects](https://research.nvidia.com/labs/nemotron/projects/)
- [Nemotron 3 Ultra release](https://research.nvidia.com/labs/nemotron/projects/)
- [Nemotron 4 announcement — 1 December 2026](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries/)

**Collection version:** 1.0.0. Editorially reviewed; not benchmark-tested.
