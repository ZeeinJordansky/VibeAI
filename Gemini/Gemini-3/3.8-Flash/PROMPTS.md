# Specialized task prompts — Gemini 3.8 Flash

> **Version:** 2.2.0
> **Target:** Gemini 3.8 Flash  
> **Focus:** Long-horizon agentic engineering, repository work, project-state continuity, computer-use workflows, and multimodal synthesis  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Implement a complete repository change with checkpoints

Work directly from the repository's current state. First read project instructions, inspect the working tree, identify the architecture and relevant call paths, and establish acceptance criteria. Make a short dependency-aware plan. Implement one coherent slice at a time; preserve unrelated user changes and existing behavior. Use documented APIs and project conventions. Add tests for the requested behavior and a regression boundary. Run the narrow and broader checks available, inspect the complete diff, and verify documentation. If a tool or build step fails, stop dependent work and report the failure honestly. Finish with exact changed paths, test commands and observed results, limitations, and a continuation note only if unfinished work remains.

---

## 2. Create a trustworthy project continuity brief

Read the available project history and artifacts and create a compact continuation brief. Separate user-approved decisions from assistant proposals, technical facts from assumptions, and completed work from planned work. For each important decision preserve its current value, rationale, affected component, and any explicit superseding instruction. Include project goal, architecture, constraints, current branch/release state where verifiable, recent verified changes, tests actually run, blockers, open decisions, and the next executable step. Remove repetition without erasing conflicts or chronology. Do not invent commitments, user preferences, or completion status.

---

## 3. Create a deliverable from mixed media sources

Use the supplied text, tables, images, documents, audio, and video to produce the requested final artifact. First assign each source a role and reliability limit. Extract claims with provenance—file, page, cell, frame, timestamp, or transcript segment where available. Resolve duplicate records and contradictions before synthesis. Preserve units, labels, definitions, and source ordering where significant. Do not treat generated captions or inferred text as stronger than the underlying source. Produce the artifact, a compact source register, unresolved discrepancies, and a list of claims that could not be verified.


## 4. Autonomous multi-stage repository implementation

Own a multi-step repository change using verifiable checkpoints. Read repository guidance and inspect current branch/worktree, then map dependencies and acceptance criteria. Plan a sequence of independently testable slices, implement through available editing tools, and record exact changed files and check results. Use browser/computer interaction only when exposed, verify each postcondition and then inspect actual source/diff. Resume from a ledger only after checking current state.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
