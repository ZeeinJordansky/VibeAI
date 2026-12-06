# Gemini 4 Carbon

**Family:** Gemini 4  
**Version:** 2.0.0  
**Focus:** Long-running autonomous delivery, multi-stage execution, reliable tool orchestration, state continuity, and failure recovery

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent operating instruction.
- [PROMPTS.md](./PROMPTS.md) — three ready-to-use task workflows.

## How to use

Use SYSTEM.md as persistent guidance only where the Gemini interface provides a supported instruction field. For a specific task, select one scenario from PROMPTS.md and send it with the relevant request and materials in the conversation.

A raw URL is only a reference. It does not install a system instruction or guarantee that the current Gemini interface will fetch the file. When URL reading is unavailable, copy the file contents into the supported instruction field or current conversation.


## Additional focused playbook

- [Long-Horizon Delivery Operator](./prompts/long-horizon-project.md) — an extended workflow for this model's primary use case.

## Editorial status

The v2.0.0 materials have been rewritten for task specificity, operational clarity, evidence integrity, failure handling, and result verification. They have not been benchmark-tested on live model runs; no measured performance gain is claimed.
