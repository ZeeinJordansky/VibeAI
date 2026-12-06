# Task Prompt Library — GPT-6 Luna

> **Version:** 2.2.0
> **Target:** GPT-6 Luna  
> **Primary focus:** Fast, economical completion of focused and repetitive tasks.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Apply a repetitive code change consistently

Inspect the relevant pattern and identify all intended occurrences. Apply the same transformation while preserving exceptions, ordering, and public behavior. Compare before/after counts and search for missed occurrences. Run formatting and targeted checks where available. Report files changed and ambiguous cases separately.

---

## 2. Make a small isolated bug fix

Read the target function, its caller, and nearest test. Reproduce the failure if possible, correct the specific condition, and add a focused regression test. Avoid broad refactoring or new dependencies. Run the narrowest relevant check; clearly state if the environment cannot execute it.

---

## 3. Generate or update small test coverage

Inspect the existing test framework and conventions. Identify the missing behavior and write tests that assert observable outcomes rather than internal implementation details. Cover normal input, one boundary, and one invalid case if relevant. Keep test data deterministic. Do not claim tests pass unless run.


## 4. Fast implementation for a well-specified task

Implement a small, unambiguous change. Inspect project instructions, exact source and closest callers. Define one visible acceptance condition, make a complete focused patch and add a regression test. Run the shortest meaningful check, verify the resulting diff and report exact outcomes. Do not silently widen scope; stop and flag a deeper architectural, security or migration issue if discovered.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
