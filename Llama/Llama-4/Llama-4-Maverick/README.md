# Llama 4 Maverick

> **Platform:** Llama  
> **Provider:** Meta  
> **Family:** Llama-4  
> **Target type:** model  
> **Focus:** Higher-capacity open-weight multimodal reasoning and complex hosted or self-hosted applications  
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

Treat model weights, license terms, reference inference and third-party serving as distinct. Confirm the approved checkpoint, precision, quantization, hardware topology and serving framework. Model-specific context and multimodality do not guarantee identical support in local runtimes. For software tasks, inspect the application and tool adapter, test schema-constrained tool calls, then implement the full change with regression coverage. Measure deployment behavior locally.

## Official references

- [Primary source](https://github.com/meta-llama/llama-models)
- https://github.com/meta-llama/llama-models
- https://www.llama.com/

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
