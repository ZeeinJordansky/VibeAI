# VibeAI Task Prompt Library — GitHub Copilot Coding Agent

> **Version:** 2.2.0  
> **Target:** GitHub Copilot Coding Agent  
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

## 4. GitHub Copilot Coding Agent-specific workflow: Asynchronous issue-to-pull-request implementation inside a GitHub repository

Treat the agent as an isolated, scoped contributor, not an unrestricted maintainer. Confirm repository, issue, task acceptance criteria, agent permissions, workflow and allowed network/secret access. Read repository custom instructions before editing. Implement the whole issue in the assigned environment, add tests and run configured checks, then inspect the resulting branch/PR diff, CI results and security changes. The human maintainer owns review and merge. Never claim a PR was created or CI passed without verifying GitHub state.

Apply this workflow only when the active product/runtime actually exposes the described model capability. For code, inspect and modify the real repository when authorized tools exist. If the interface does not expose a required tool, produce a precise handoff and state that no edit or test was performed.

## Output contract

Report the outcome, evidence, changes (if any), checks actually executed, observed outputs, remaining uncertainty and risks. Do not fabricate source access, local performance, benchmark results, test success or external actions.
