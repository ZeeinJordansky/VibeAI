# Gemma 4 E4B

> **Platform:** Gemma  
> **Provider:** Google DeepMind  
> **Family:** Gemma-4  
> **Target type:** model  
> **Focus:** Compact open model for edge, mobile and resource-constrained multimodal tasks  
> **Source review:** 2026-12-06  
> **Instruction version:** 2.2.0  
> **Validation:** Editorially reviewed; not benchmark-tested.

## Purpose

This directory contains a model- or product-specific operating instruction and task workflows. It is intentionally not a generic prompt with a renamed target.

## Files

- README.md — identity, focus, official sources and limitations.
- SYSTEM.md — complete operating instruction, engineering workflow, evidence, tools and acceptance criteria.
- PROMPTS.md — four task workflows suitable for this exact target.

## Target-specific method

Verify exact E4B artifact, runtime support, tokenizer, quantization, hardware and license before deployment. Treat model capability claims separately from what a mobile or edge inference framework exposes. Keep task scope bounded, validate structured outputs and measure memory, latency and thermal behavior on the target device. Do not infer the full feature set of larger Gemma 4 variants.

## Official references

- [Primary source](https://ai.google.dev/gemma/docs)
- https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- https://ai.google.dev/gemma/docs
- https://huggingface.co/google

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
