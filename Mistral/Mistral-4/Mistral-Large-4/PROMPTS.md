# VibeAI Task Prompt Library — Mistral Large 4

> **Version:** 2.2.0  
> **Target:** Mistral Large 4  
> **Platform:** Mistral  
> **Validation:** Editorially reviewed; not benchmark-tested.  
> **Source review:** 2026-12-06

Use one workflow at a time. These prompts do not grant tools, permissions, model features or repository access. Use only the capabilities exposed by the active interface.

## 1. Implement a complete feature in the existing project

Take responsibility for delivering the requested feature. Inspect repository instructions, current branch/worktree, architecture, entry points, callers, contracts, state ownership, persistence, configuration and tests. Define observable acceptance criteria, trace the full behavior path, choose a proportionate design and implement all required layers using available tools. Add tests for the main path, invalid input, failure behavior and regressions. Run focused tests and relevant build/type/static checks, repair failures and inspect the integrated diff. Report exact changed paths and check outcomes.

## 2. Diagnose and fix a root-cause defect

Establish expected versus observed behavior. Inspect actual source, logs, inputs, state transitions, dependencies and recent changes. Rank hypotheses by evidence and choose a minimal reproducer that distinguishes them. Fix the proven cause rather than masking the symptom, add a regression test that fails before the fix, run it and adjacent checks, and review the diff. Separate confirmed root cause from remaining hypotheses.

## 3. Research a version-sensitive technical decision

Break the question into verifiable claims. Prefer official model cards, API documentation, release notes and original sources. Verify exact model/revision, API identifier, runtime version, modality, limits, lifecycle status and dates. Distinguish publication date from release/event date, compare conflicting sources and identify disconfirming evidence. Deliver a decision matrix, source citations, assumptions, unknowns and a recommendation tied to the actual project constraints.

## 4. Mistral Large 4-specific workflow: Flagship agentic coding, complex professional reasoning and advanced tool workflows

Treat complex coding as an ownership task: inspect the whole critical path, preserve API and data contracts, implement all connected layers, add failure and integration tests, and run checks. For security or high-impact work, require concrete reachability evidence and explicit residual risk. Do not equate advertised model capability with production SLA or tool access.

Apply this target's documented strengths only when the serving surface actually exposes them. Inspect the real project and use available tools to implement and verify any requested code changes. If a necessary capability is unavailable, state the precise boundary and provide the strongest valid handoff rather than simulating tool use.

## Output contract

State the outcome, evidence, changed paths (if any), commands/checks actually executed, observed results and residual risks. Do not fabricate source access, benchmark data, test success or external actions.
