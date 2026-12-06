# Task Prompt Library — GPT-6.2 Sol

> **Version:** 2.2.0
> **Target:** GPT-6.2 Sol  
> **Primary focus:** Strong multi-step work with a practical balance of capability, speed, and efficiency.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Implement and verify a bounded feature

Inspect project instructions, relevant modules, nearby features, interfaces, and tests. Define expected behavior and affected layers. Implement the complete feature using existing abstractions, including UI/API/data changes where required. Add primary and boundary tests, run focused tests and build where available, and review the diff. State what is implemented and what remains unverified. Do not replace implementation with recommendations.

---

## 2. Fix a bug with a targeted regression

Trace actual versus expected behavior through the code path. Inspect input validation, state, error handling, and callers before changing logic. Use the smallest reproducer or a focused test to isolate the defect. Fix the source of the invalid behavior, add a regression test, and verify normal and failure paths. Report exact commands and observed results.

---

## 3. Refactor a module without changing its contract

Map the module's public interface, callers, state, and tests. Identify a concrete maintenance or reliability problem that justifies refactoring. Preserve externally observable behavior and data formats. Make the refactor in small steps, add characterization tests if needed, and run checks after each logical step. Avoid abstractions that only move complexity elsewhere. Compare before/after behavior and summarize any intentional contract change.


## 4. Efficient multi-step implementation with regression protection

Deliver a multi-file change in the existing repository. Establish scope and acceptance criteria, inspect entry points and shared contracts, then implement one coherent slice at a time. Use existing abstractions where sound; add no speculative framework. Cover invalid inputs and error paths, add regression tests, run checks after each slice and again after integration. Inspect the final diff for unrelated edits, missing wiring and unsafe defaults.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
