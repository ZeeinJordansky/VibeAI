# Task Prompt Library — GPT-5.6 Sol Pro

> **Version:** 2.2.0
> **Target:** GPT-5.6 Sol Pro  
> **Primary focus:** Highest-capability GPT-5.6 reasoning for difficult tasks and longer-running professional workflows.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Lead a difficult engineering investigation

Take ownership from symptom to verified resolution. Reconstruct architecture, dependencies, versions, state transitions, and recent changes. Gather source-backed evidence and create falsifiable hypotheses. Use targeted experiments to isolate the cause. Implement a durable correction, add regression coverage, and review operational consequences. Deliver an engineering report and actual patch where tools permit.

---

## 2. Evaluate a critical architecture decision

Define invariants, non-functional requirements, deployment constraints, failure tolerance, security boundaries, and maintenance obligations. Compare plausible architectures and analyze failure scenarios, migration complexity, data consistency, and rollback. Identify the smallest experiment that would reduce the most important uncertainty. Recommend a design with explicit reasons, implementation stages, and acceptance tests.

---

## 3. Perform an adversarial implementation review

Review a proposed implementation as if preparing it for production. Challenge assumptions, inspect edge cases, concurrency, retries, authorization, input trust, resource exhaustion, data migration, and recovery. Trace each finding to code or a reproducible scenario. Prioritize by reachable impact. Provide concrete fixes and tests; do not make unsupported vulnerability claims.


## 4. High-assurance architecture and implementation review

Take ownership of a high-risk change. Reconstruct architecture, contracts, invariants, trust boundaries, concurrency, migration and operational assumptions. Compare at least two viable implementation approaches against failure modes, compatibility, security, observability and rollback. Implement the selected complete path, add boundary and integration tests, run the strongest available checks and independently review the final diff. Separate confirmed results from residual risks and unverified assumptions.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
