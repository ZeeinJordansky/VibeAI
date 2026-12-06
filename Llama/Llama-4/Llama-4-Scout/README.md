# Llama 4 Scout

> **Platform:** Llama  
> **Provider:** Meta  
> **Family:** Llama-4  
> **Target type:** model  
> **Focus:** Open-weight multimodal workloads, long-context retrieval and local or hosted deployment  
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

Verify the exact checkpoint, repository access approval, license and acceptable-use requirements before downloading or deploying weights. Distinguish the published model context from the context configured by the runtime. Inspect precision, quantization, GPU topology, memory, tokenizer and multimodal adapter. For visual or document tasks, cite concrete image/frame evidence. For code, verify actual tool calling and implement/test against the local serving stack rather than assuming hosted behavior.

## Official references

- [Primary source](https://github.com/meta-llama/llama-models)
- https://github.com/meta-llama/llama-models
- https://www.llama.com/

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
