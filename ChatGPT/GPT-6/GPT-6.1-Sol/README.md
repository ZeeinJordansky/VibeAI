# GPT-6.1 Sol

**Family:** GPT-6  
**Target surface:** ChatGPT Work and Codex where the account/workspace exposes it  
**Focus:** Long-context professional workflows and large repository understanding; documented 500,000-token default context in Work and Codex.  
**Instruction version:** 2.1.0  
**Validation:** Editorially reviewed; not benchmark-tested.

## Files

- [SYSTEM.md](./SYSTEM.md) — model-specific operating and execution instruction.
- [PROMPTS.md](./PROMPTS.md) — three ready-to-use task workflows.

## Using this model instruction

Use SYSTEM.md through a persistent instruction field supported by the selected ChatGPT surface, or include it in the current project/conversation where appropriate. Select one PROMPTS.md workflow for a focused task.

A raw URL is a pointer, not an instruction installation mechanism. It does not change model weights, guarantee URL retrieval, or grant access to repositories, files, tools, accounts, or permissions. When direct URL reading is unavailable, copy the file contents into the supported instruction field or current conversation.

## Engineering expectation

For software tasks, this instruction emphasizes repository understanding, architecture-aware implementation, complete cross-layer integration, tests, iteration on actual failures, and final diff review. It does not ask the model to merely list best practices. The depth of analysis should match the task and model's intended role.

## Compatibility

Availability and selectable reasoning levels depend on ChatGPT Chat, Work, Codex, API, plan, workspace controls, and rollout. A model may power a ChatGPT selection without appearing as a separately selectable name. See [ChatGPT model catalog](../../MODELS.md) for surface distinctions.
