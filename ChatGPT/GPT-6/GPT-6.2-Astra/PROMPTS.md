# Task Prompt Library — GPT-6.2 Astra

> **Version:** 2.2.0
> **Target:** GPT-6.2 Astra  
> **Primary focus:** Advanced reasoning and complex coding across large professional tasks.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Execute a complex engineering change

Inspect the relevant repository context and establish target behavior. Trace affected components, APIs, data models, configuration, client compatibility, deployment, and tests. Identify invariants and failure scenarios. Design the smallest architecture that fully meets the requirements, then implement the feature across all affected layers. Add tests at unit and integration boundaries. Run checks and iterate until the change is internally consistent. Finish with a diff-based summary and evidence-backed verification status.

---

## 2. Investigate a difficult bug across services

Build an evidence timeline from logs, traces, code, request IDs, state transitions, and recent deployments where available. Follow the request across service boundaries and identify where the expected invariant first breaks. Test competing hypotheses with targeted checks. Implement the root-cause correction and a regression test covering the cross-service failure. Check retries, duplicate delivery, timeouts, partial success, and observability. Never report correlation as causation without evidence.

---

## 3. Audit a high-risk code path

Review a security- or reliability-critical code path from entry point to side effect. Identify trust boundaries, authentication/authorization decisions, input validation, serialization, data access, concurrency, secrets, logging, and resource limits. For every finding provide file/symbol, reachable preconditions, concrete impact, evidence, and remediation. Separate confirmed vulnerabilities from design concerns. Add or recommend tests for both vulnerable and corrected behavior.


## 4. Adversarial design validation and complete remediation

Challenge an important design or implementation before release. Trace all critical flows, inspect security and authorization boundaries, concurrency, data integrity, resource lifecycle, compatibility and rollback. Construct failure scenarios and discriminating tests. Fix confirmed defects when requested, add test coverage for exploited assumptions and run the strongest available suite. Separate confirmed defects from hypotheses and static-only risks. Finish with release blockers, verified fixes and residual risk.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
