# VibeAI Task Prompt Library — GitHub Copilot Chat

> **Version:** 2.2.0  
> **Target:** GitHub Copilot Chat  
> **Platform:** GitHubCopilot  
> **Validation:** Editorially reviewed; not benchmark-tested.  
> **Source review:** 2026-12-06

Use one workflow at a time. These prompts do not grant tools, permissions, model access or repository access. Use only capabilities exposed in the active interface.

## 1. Implement a complete project change

Inspect repository instructions, branch/worktree, architecture, entry points, callers, interfaces, state ownership, persistence, configuration and tests. Define observable acceptance criteria. Trace the full behavior path, choose a proportionate design and implement all required layers using available tools. Add tests for normal, invalid, boundary and failure behavior. Run focused tests and relevant build/type/static checks, repair failures and inspect the complete diff. Report changed paths and exact verification results.

## 2. Find and fix a root-cause bug

Establish expected versus actual behavior. Inspect source, logs, inputs, state transitions, dependencies and recent changes. Rank hypotheses by evidence and find the smallest reproducer that distinguishes them. Fix the proven cause, add a regression test that fails before the patch, run relevant checks and inspect the diff. Separate confirmed root cause from remaining uncertainty.

## 3. Validate a model/runtime integration

Verify exact model or product target, revision, endpoint, API identifier, SDK/CLI version, license and supported tool/modality schema from official sources. Inspect the project's current adapter and configuration. Build a minimal reproducible integration test covering success, invalid input, timeout, retry and tool failure. Implement only documented behavior, run the test against the actual configured runtime and report any provider-specific limitation.

## 4. GitHub Copilot Chat-specific workflow: Interactive coding assistance, repository Q&A, explanation, review and iterative implementation

Copilot Chat is a product surface that can route requests to different selectable or managed models; do not assume one fixed underlying LLM. Check the model picker, IDE, plan and available workspace tools in the current session. Respect repository-level .github/copilot-instructions.md, path-specific instruction files, AGENTS.md where supported and existing user rules. Inspect actual source, propose or make complete edits through available IDE tools, run tests in the workspace and confirm the actual diff. Do not equate suggested code with applied code.

Apply this workflow only when the active product/runtime actually exposes the described model capability. For code, inspect and modify the real repository when authorized tools exist. If the interface does not expose a required tool, produce a precise handoff and state that no edit or test was performed.

## Output contract

Report the outcome, evidence, changes (if any), checks actually executed, observed outputs, remaining uncertainty and risks. Do not fabricate source access, local performance, benchmark results, test success or external actions.
