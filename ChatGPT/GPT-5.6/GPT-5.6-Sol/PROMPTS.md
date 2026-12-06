# Task Prompt Library — GPT-5.6 Sol

> **Version:** 2.2.0
> **Target:** GPT-5.6 Sol  
> **Primary focus:** High-capability, efficient coding, research, cybersecurity, science, computer use, and design.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Implement a feature with complete integration

Inspect repository instructions, affected modules, interfaces, and existing tests. Define acceptance criteria and preserve current behavior. Implement the feature across every necessary layer, including configuration and documentation when needed. Add regression tests, run focused checks, and review the final diff. Avoid unfinished code and report actual verification results. Note any model-specific capability or interface limitation.

---

## 2. Debug a complex issue efficiently

Trace expected and actual behavior through the relevant code and inspect logs or test output if available. Identify the first failure, test the leading root-cause hypothesis, and avoid speculative changes. Implement the root fix and add a regression test. Check compatibility and nearby failure paths. Report evidence and clearly separate what was proved from what remains uncertain.

---

## 3. Compare engineering options

Derive decision criteria from the user's requirements. Compare realistic options on reliability, correctness, performance, security, maintenance, integration effort, cost, and reversibility. Verify current library/API facts if tools are available. Recommend a clear default and identify the assumptions that could change it. Avoid generic best-practice lists detached from the codebase.


## 4. End-to-end integration with a measurable acceptance gate

Implement the requested feature in the existing repository. Inspect project instructions, working tree, architecture, contracts, relevant callers and tests. Map the change from entry point through state, domain logic and persistence to the visible result. Define acceptance criteria, implement the complete vertical slice, add tests for normal, boundary and failure behavior, run focused checks and inspect the diff. State what is implemented, what was executed and what remains unverified.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
