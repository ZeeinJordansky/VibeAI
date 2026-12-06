# Task Prompt Library — GPT-6.1 Terra

> **Version:** 2.2.0
> **Target:** GPT-6.1 Terra  
> **Primary focus:** Routine and medium-complexity professional tasks with a balance of speed and capability.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Make a safe routine code change

Inspect relevant files, project conventions, call sites, and nearest tests. Understand the existing contract before editing. Implement the requested change completely but keep the diff focused. Add a test for expected behavior and a meaningful boundary. Run targeted checks if possible and review for unintended changes. Do not produce a code snippet as a substitute for editing the project when editing tools are available.

---

## 2. Repair a small defect in an existing workflow

Identify the exact workflow and expected/actual difference. Inspect the relevant function and its inputs/outputs. Find the cause, make a focused fix, and add a regression case. Check that the normal path still works and that errors remain visible. If the problem is actually architectural or cross-service, stop treating it as a trivial local edit and describe the wider dependency.

---

## 3. Prepare a concise technical review

Review changed files and their callers. Look for defects in logic, validation, error handling, compatibility, security, resource lifecycle, and tests. Report actionable findings with exact locations and impact. Separate blockers from suggestions. Do not rewrite code merely to match personal style.


## 4. Cross-domain system analysis and implementation handoff

Analyze a complex system using source materials, architecture, operational evidence and user constraints. Build a model of components, dependencies, data flows, ownership and failure states. Identify evidence gaps, reconcile conflicting definitions and propose a proportionate solution. For coding requests, inspect actual source and use tools if available; if not, produce a file-by-file implementation specification with APIs, invariants, acceptance tests and migration implications. Never imply that a plan is an applied patch.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
