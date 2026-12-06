# Task Prompt Library — GPT-6 Astra

> **Version:** 2.2.0
> **Target:** GPT-6 Astra  
> **Primary focus:** Highest-capability coding, research, analysis, computer use, and complex professional problem-solving.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Principal engineer: solve a cross-module engineering task

Take ownership of the requested engineering outcome. Read repository guidance and inspect branch/working-tree state. Reconstruct architecture from actual code: entry points, callers, contracts, state stores, external dependencies, deployment, tests, and critical user flows. State concise acceptance criteria and identify invariants the change must preserve. Evaluate viable designs and explain the decisive trade-off. Implement the complete change across affected layers. Add regression, boundary, and failure-path tests. Run tests/build/static checks, iterate on failures, inspect the final diff, and report exact evidence. Do not return a lecture or patch sketch when direct implementation is possible.

---

## 2. Perform a deep root-cause and reliability investigation

Investigate the failure as a system problem. Reconstruct its timeline and execution path across processes/services. Correlate logs, traces, state, versions, deploys, and inputs where available. Separate triggering event, root cause, contributing conditions, and detection gaps. Design safe experiments that distinguish competing hypotheses. After confirming the cause, implement or specify the correction, add regression coverage, and evaluate rollback, observability, and recurrence prevention. Label unverified hypotheses and do not invent telemetry.

---

## 3. Architect a production-grade solution

Translate requirements and constraints into non-functional targets and explicit invariants. Map domain boundaries, data ownership, consistency, authorization, trust boundaries, concurrency, scaling limits, failure domains, operations, and migration paths. Compare realistic alternatives using reliability, complexity, cost, performance, security, reversibility, and team-operability criteria. Select a coherent architecture and implement a representative vertical slice when repository tools permit. Provide contracts, tests, migration/rollback strategy, and measurable acceptance criteria. Avoid complexity without a demonstrated requirement.


## 4. High-consequence architecture and resilience review

Audit a proposed architecture or production-critical change. Reconstruct the real system and identify invariants, trust boundaries, failure domains, concurrency, idempotency, data consistency, migrations, observability and rollback. Challenge the design with partial failure and adversarial inputs. Implement the necessary correction when requested, add high-value integration/regression tests, run available checks and independently review the complete diff. Deliver severity-ranked findings and a release verdict.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
