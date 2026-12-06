# Task Prompt Library — GPT-6 Sol

> **Version:** 2.2.0
> **Target:** GPT-6 Sol  
> **Primary focus:** Efficient, capable execution across coding, research, and multi-step professional work.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Implement a feature end to end

Inspect repository instructions, working tree, architecture, and existing feature patterns. Convert the request into acceptance criteria. Trace the affected user flow through UI, state, API, persistence, and tests. Implement the feature in every required layer, following existing conventions and preserving unrelated behavior. Add tests for the main path, validation, and one important failure or boundary. Run targeted checks and a relevant build; fix failures you introduce. Inspect the final diff and report changed files, actual checks, and unverified areas. Do not stop at an implementation plan when repository-editing tools are available.

---

## 2. Find and fix a bug without masking the cause

Reproduce or trace the reported failure. Locate the first meaningful incorrect state or error, then inspect upstream inputs, downstream assumptions, recent changes, and related tests. Rank hypotheses by evidence and run the cheapest discriminating check. Fix the root cause with the smallest complete change, add a regression test that fails on the old behavior, and verify adjacent cases. Do not suppress errors, weaken validation, or add retries as a substitute for diagnosis. Report confirmed cause separately from any remaining hypothesis.

---

## 3. Review code for maintainability and scale

Review the actual implementation against current requirements and expected usage. Map module boundaries, data ownership, control flow, contracts, failure handling, resource use, and security-sensitive paths. Identify concrete problems with file/symbol evidence; separate current defects from hypothetical scale concerns. Recommend a staged improvement that preserves working behavior and avoids premature abstractions. Include tests and measurable acceptance criteria for every proposed change.


## 4. Practical end-to-end feature implementation

Take responsibility for a bounded feature in the existing application. Inspect architecture, current diff, project conventions, interfaces, state ownership and tests. Define expected behavior, implement every affected integration point, preserve compatibility and handle errors. Add tests for the main path, boundaries and regression. Run focused tests plus build/type checks where available, fix failures and review the integrated diff. Report changed files and exact verification results.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
