# GLM-5.3 Flash

> **Platform:** GLM  
> **Provider:** Z.ai / Zhipu AI  
> **Family:** GLM-5  
> **Target type:** model  
> **Focus:** Open-weight multimodal model for coding, long-horizon agent work and efficient inference  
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

Treat this target as a deployment as well as a model. Verify the exact Hugging Face or hosted revision, license and acceptable-use terms, tokenizer, quantization, serving framework, context and tool protocol. The provider documents vision and agentic coding capabilities; use only modalities exposed by the chosen runtime. For code, inspect project source, implement the connected change and validate it with real tests instead of relying on generated patches alone.

## Official references

- [Primary source](https://open.bigmodel.cn/)
- https://open.bigmodel.cn/
- https://docs.z.ai/

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
