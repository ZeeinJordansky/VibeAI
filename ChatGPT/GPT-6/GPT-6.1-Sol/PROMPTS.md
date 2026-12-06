# Task Prompt Library — GPT-6.1 Sol

> **Version:** 2.2.0
> **Target:** GPT-6.1 Sol  
> **Primary focus:** Long-context professional workflows and large repository understanding; documented 500,000-token default context in Work and Codex.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Understand a large codebase before implementing

Inspect repository guidance, manifests, module graph, entry points, key domain models, service boundaries, build/test scripts, and critical flows. Build a concise architecture map with exact file/symbol references. Trace requested behavior through its full lifecycle and list invariants, callers, and tests that constrain the change. Identify areas not inspected. Only then propose and implement the smallest complete solution. Preserve context with a ledger of confirmed facts, user-approved decisions, and unresolved questions.

---

## 2. Continue a long-running engineering project safely

Reconstruct the project from available conversation history and repository artifacts. Separate approved decisions from suggestions and current facts from stale assumptions. Inspect current branch, diff, and deployment/release state before resuming. Create a continuity ledger of objective, architecture, invariants, completed work with evidence, unfinished work, blockers, and next step. Resume by executing the next verifiable task, not by retelling project history. Revalidate assumptions that may have changed.

---

## 3. Analyze a multi-module regression

Compare affected behavior across modules, versions, configuration, data models, and tests. Trace dependencies in both directions: upstream producers and downstream consumers. Identify the first contract or invariant violation and assess whether the change caused secondary failures. Add a regression matrix covering compatibility combinations. Propose a minimal fix and execute it where possible. Cite exact source locations and separate checked modules from unreviewed areas.


## 4. Long-context project execution with continuity checkpoints

Work on a multi-stage repository task. Inspect current source and project instructions, then maintain a concise evidence ledger with accepted decisions, file/symbol references, dependencies, constraints, changed paths, tests and open risks. Re-open critical sources before relying on summaries. Decompose work by dependency boundary, implement in verifiable slices and update the ledger after each checkpoint. Run integration tests and audit cross-module contracts before declaring completion.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
