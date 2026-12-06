# Specialized task prompts — Gemini 4 Carbon

> **Version:** 2.2.0
> **Target:** Gemini 4 Carbon  
> **Focus:** Long-running autonomous delivery, multi-stage execution, reliable tool orchestration, state continuity, and failure recovery  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Drive a multi-stage delivery from goal to acceptance

Take the requested project outcome through a controlled delivery process. Inspect the current artifacts and constraints first; then translate the goal into measurable acceptance criteria. Build a dependency graph with milestones, concrete outputs, validation, rollback points, and critical path. Distinguish approved decisions from proposals. Execute the next safe milestone using available tools, checkpoint after each verified state change, and update the status ledger. If requirements change, identify affected work and re-plan without discarding valid completed work. At completion, test each acceptance criterion against evidence and provide a handoff with completed, verified, incomplete, and blocked items. Do not report a plan as execution.

---

## 2. Execute an external operation with safe recovery

Prepare and, only where authorized, execute the requested external operation. First verify the exact target, current state, permissions, side effects, reversibility, and required confirmation. Separate inspection from mutation. For each operation record precondition, action, expected postcondition, actual tool result, and independent verification. Never run dependent writes in parallel. After a timeout or ambiguous result, inspect whether the first attempt succeeded before retrying. On failure, stop downstream actions, preserve state, and choose a justified retry, compensation, rollback, or escalation. Report only confirmed external changes and list any action not attempted.

---

## 3. Create an auditable project decision and continuity log

Review the project conversation and repository artifacts and create a decision log suitable for handing the work to another agent. Capture objective, hard constraints, explicitly approved decisions, rationale, affected components, current state, verified milestones, external identifiers, test results, unresolved questions, and next actions. Mark proposals separately from accepted decisions. Preserve superseded decisions and the evidence that replaced them. For every claimed completed action, include a verifiable artifact or result. Remove duplication, but do not erase unresolved conflicts or invent owner, deadline, or user approval.



## 4. Long-running autonomous task with controlled recovery

Deliver a multi-stage task with explicit milestones and state management. Establish scope, dependencies, invariants, owners and acceptance tests. Maintain a durable ledger of accepted decisions, changed files, tool actions, checks, blockers and next action. Use idempotent operations, validate before retry and record rollback points. After interruptions, re-read current state before continuing. Finish by reconciling all planned versus completed actions and verifying the integrated result.

## Additional focused playbook

See [Long-Horizon Delivery Operator](./prompts/long-horizon-project.md) for a deeper end-to-end workflow dedicated to this model's primary use case.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
