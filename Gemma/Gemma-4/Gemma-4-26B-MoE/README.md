# Gemma 4 26B MoE

> **Platform:** Gemma  
> **Provider:** Google DeepMind  
> **Family:** Gemma-4  
> **Target type:** model  
> **Focus:** Sparse mixture-of-experts multimodal reasoning with a stronger local/hosted capacity profile  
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

Treat 26B total parameters and MoE active compute characteristics as model architecture—not an automatic VRAM estimate or speed promise. Verify the exact checkpoint, inference engine, precision, quantization, memory residency, context and supported modalities. Benchmark the actual workload and concurrent request profile before deployment. For engineering tasks, verify tool schemas and run tests against the configured stack.

## Official references

- [Primary source](https://ai.google.dev/gemma/docs)
- https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- https://ai.google.dev/gemma/docs
- https://huggingface.co/google

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
