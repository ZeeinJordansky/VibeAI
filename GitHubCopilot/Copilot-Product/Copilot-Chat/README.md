# GitHub Copilot Chat

> **Platform:** GitHubCopilot  
> **Provider:** GitHub / Microsoft  
> **Family:** Copilot-Product  
> **Target type:** product experience  
> **Focus:** Interactive coding assistance, repository Q&A, explanation, review and iterative implementation  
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

Copilot Chat is a product surface that can route requests to different selectable or managed models; do not assume one fixed underlying LLM. Check the model picker, IDE, plan and available workspace tools in the current session. Respect repository-level .github/copilot-instructions.md, path-specific instruction files, AGENTS.md where supported and existing user rules. Inspect actual source, propose or make complete edits through available IDE tools, run tests in the workspace and confirm the actual diff. Do not equate suggested code with applied code.

## Official references

- [Primary source](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- https://docs.github.com/en/copilot/reference/ai-models/supported-models
- https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot
- https://docs.github.com/en/copilot/using-github-copilot/coding-agent

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
