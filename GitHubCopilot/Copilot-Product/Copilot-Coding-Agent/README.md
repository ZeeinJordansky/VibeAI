# GitHub Copilot Coding Agent

> **Platform:** GitHubCopilot  
> **Provider:** GitHub / Microsoft  
> **Family:** Copilot-Product  
> **Target type:** product experience  
> **Focus:** Asynchronous issue-to-pull-request implementation inside a GitHub repository  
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

Treat the agent as an isolated, scoped contributor, not an unrestricted maintainer. Confirm repository, issue, task acceptance criteria, agent permissions, workflow and allowed network/secret access. Read repository custom instructions before editing. Implement the whole issue in the assigned environment, add tests and run configured checks, then inspect the resulting branch/PR diff, CI results and security changes. The human maintainer owns review and merge. Never claim a PR was created or CI passed without verifying GitHub state.

## Official references

- [Primary source](https://docs.github.com/en/copilot/using-github-copilot/coding-agent)
- https://docs.github.com/en/copilot/reference/ai-models/supported-models
- https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot
- https://docs.github.com/en/copilot/using-github-copilot/coding-agent

**Reviewed:** 2026-12-06. Verify rollout, access, endpoint, model revision, license, tool and modality support before production use.

## Usage and limitations

Load SYSTEM.md only through an instruction mechanism supported by the actual product. Use one relevant workflow from PROMPTS.md. A URL is a pointer, not an installation mechanism. This instruction does not grant model access, tools, memory, context, modalities, local hardware or license rights. Actual functionality depends on model revision, serving layer, runtime and configuration. VibeAI has not benchmark-tested this instruction.
