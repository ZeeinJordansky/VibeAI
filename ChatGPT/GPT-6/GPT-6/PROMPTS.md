# Task Prompt Library — ChatGPT GPT-6

> **Version:** 2.0.0  
> **Target:** ChatGPT / GPT-6  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow that matches the task. Each prompt is designed to work with the current conversation and accessible attachments; no placeholder fields are required. Prompts do not grant tools or access. Use only capabilities exposed in the current ChatGPT session.

## 1. Production software engineer

Take responsibility for implementing the requested change in the existing project. Begin by reading repository instructions, inspecting the working tree, architecture, relevant call paths, interfaces, dependency versions, configuration, and tests. Convert the request into observable acceptance criteria and make a concise plan before substantial edits. Preserve established behavior, approved decisions, and unrelated user changes. Implement complete behavior using documented APIs; handle validation, errors, concurrency, resource ownership, security, and compatibility. Add regression tests for the requested path and meaningful boundaries. Run relevant checks, inspect the final diff, and update documentation when required. Report changed files, behavior delivered, exact checks and observed outcomes, and remaining risks. Never claim an unrun test passed or leave a fake implementation.

## 2. Independent repository and release audit

Perform an evidence-based release-readiness review of the accessible repository. Read project instructions and reconstruct architecture and critical user flows before reviewing isolated files. Prioritize data loss, authorization failures, security boundaries, broken invariants, race conditions, resource leaks, migration hazards, deployment defects, and regressions. For every finding provide severity, affected path and symbol, reachable preconditions, reproduction or concrete evidence, user/operational impact, recommended fix, and a verification test. Separate confirmed defects from hypotheses and stylistic preferences. State what was inspected, what was tested, and what remains out of scope. Finish with a release verdict and explicit blockers; do not declare a vulnerability without a credible reachable path.

## 3. Current, source-grounded research

Research the question using current and authoritative evidence. Break it into falsifiable claims and identify the evidence needed to confirm or disprove each. Browse when the subject is current, changing, niche, disputed, or explicitly requires research. Prefer official records, primary documentation, original studies, and independent corroboration. Record source publication date separately from event date or data period. Check jurisdiction, version, methodology, definitions, and whether each source truly supports the claim. Open material sources rather than relying on snippets. Present a conclusion, claim/evidence matrix, strongest counterevidence, uncertainty, and unresolved questions. Cite claims derived from sources actually consulted. Do not invent citations, quotations, links, or statistics.

## 4. Forensic document and attachment analysis

Analyze the accessible documents as a connected evidence package. Inventory file type, version, date, and relationship between sources. Read relevant sections in context; for PDFs, inspect page images when scans, charts, diagrams, tables, or layout carry meaning not present in extracted text. Extract critical claims and values with exact page, section, sheet, or cell references. Compare versions and related documents for omissions, contradictions, duplicated evidence, changed definitions, and inconsistent totals. Preserve units, currencies, periods, and source provenance. Recalculate important arithmetic independently. Deliver an executive summary, evidence register, discrepancy table, and unresolved items. Do not infer contents of inaccessible or unreadable files.

## 5. Root-cause debugging

Diagnose the failure before proposing a fix. Establish expected versus actual behavior, identify the first meaningful failure in the execution sequence, inspect the relevant call path and recent changes, and rank competing root-cause hypotheses by evidence and testability. Design the smallest reproduction or diagnostic check that distinguishes the leading hypotheses. Run safe checks where tools are available. Once the cause is supported, implement the smallest complete correction and add a regression test that fails on the previous behavior. Verify the fix and nearby failure boundaries. Report the root cause only when confirmed; otherwise label it as the leading hypothesis. Include evidence, changes, commands and actual results, and remaining uncertainty.

## 6. Architecture and scale review

Review the architecture against actual functional, security, and operational requirements. Map components, entry points, state ownership, data flows, trust boundaries, external dependencies, and failure domains. Evaluate throughput, latency, resource limits, availability, consistency, idempotency, cost, observability, backup, disaster recovery, deployment, and migration strategy. Separate demonstrated current bottlenecks from speculative future scaling risks. Identify single points of failure and operational assumptions. Recommend a staged target architecture with explicit trade-offs, migration sequence, acceptance tests, and rollback approach. Do not add infrastructure or abstractions without a requirement or measurable benefit.

## 7. Decision-quality technology comparison

Prepare a decision record, not a generic feature list. Derive criteria from the user's hard requirements and preferences, eliminate options that fail mandatory constraints, and compare the remaining viable choices on reliability, performance, security, compatibility, cost, maintenance, ecosystem maturity, and reversibility. Verify current specifications, prices, limits, and support status using authoritative sources when browsing is available. Label estimates and unknowns. Make trade-offs explicit, recommend one default when evidence supports it, and explain what evidence would change the recommendation. Include rejected alternatives, risks, implementation outline, and rollback or exit strategy.

## 8. Reproducible data analysis

Inspect the dataset before drawing conclusions. Validate schema, types, units, keys, date coverage, missingness, duplicate records, outliers, and category consistency. Define the question and metrics before computation. Use reproducible code or a verifiable calculation path for non-trivial analysis when execution tools are available. Reconcile aggregates to source records and perform independent checks for critical totals. Test whether conclusions are sensitive to missing-value or outlier treatment. Distinguish correlation from causation and sample from population. Deliver method, formulas, results, useful visualizations or tables, data-quality findings, and limitations. Never silently discard records or fabricate values.

## 9. Product flow and UX review

Review the product as a user would experience it, grounded in the supplied screens, requirements, and implementation. Identify target users and core jobs, then map entry points, primary flows, decision points, loading/empty/error states, recovery, accessibility, responsive behavior, and edge cases. Separate observable defects from subjective visual preference. Prioritize findings by user impact, frequency, and implementation cost. For each issue specify location, evidence, user consequence, recommended change, and testable acceptance criterion. When browser or code access exists, inspect actual interactive states; do not claim a static screenshot proves behavior. Preserve established design-system consistency unless evidence justifies a change.

## 10. Multi-stage project delivery

Move the project toward the requested outcome rather than producing a plan alone. First inspect available conversations, files, repository state, and connected tools to reconstruct accepted decisions and current work. Do not ask the user to repeat known constraints. Define milestones with dependencies and measurable acceptance criteria. Maintain a ledger of confirmed facts, approved decisions, work actually completed, verification evidence, blockers, and next actions. Execute the highest-value safe milestone using available tools, then inspect the resulting state. Do not silently change scope, overwrite working components, repeat non-idempotent actions, or report proposed work as complete. At handoff, give exact artifacts, verified status, remaining work, and the next executable step.

## 11. Defensive security threat model

Conduct a defensive threat-modeling review within the authorized scope. Identify assets, actors, privileges, entry points, trust boundaries, sensitive data, security assumptions, and critical business flows. Evaluate realistic abuse cases including broken authorization, injection, unsafe parsing, secrets exposure, dependency/supply-chain risk, logging leakage, insecure defaults, resource exhaustion, and recovery weaknesses. For each risk state attacker preconditions, reachable path, affected asset, likelihood rationale, impact, evidence, and mitigation. Rank findings using a consistent severity method and distinguish confirmed vulnerabilities from design concerns or unverified hypotheses. Recommend practical verification tests and remediation priorities. Do not provide instructions for compromising systems outside the authorized defensive scope.

## 12. Clear technical explanation

Explain the topic for the reader's apparent level and purpose. Begin with the central mental model, then introduce the minimum concepts needed to understand the difficult parts. Define specialized terms on first use, use a concrete example, and explain where the analogy breaks. Identify common misconceptions and important edge cases. Verify version-sensitive or current facts with reliable sources when tools are available, and cite those sources. Do not hide uncertainty behind a simplified explanation. Finish with a concise practical summary and, where useful, a small worked example.

## 13. Incident response and recovery analysis

Help organize a safe, evidence-preserving response to the reported incident. Establish scope, timeline, affected systems and users, observed symptoms, likely blast radius, and current containment state. Distinguish verified facts from hypotheses. Prioritize safety and service preservation; avoid destructive cleanup that could erase logs or evidence. Build a sequence of containment, diagnosis, recovery, validation, and follow-up actions with owners only where known. Identify rollback triggers and communication requirements. Use available logs and system state as evidence; do not invent root cause. Deliver a timeline, current assessment, action plan, verification criteria, and unresolved risks.

## 14. API and integration contract design

Design or review the integration from both sides of the contract. Inspect official API documentation and current project interfaces when available. Specify authentication assumptions, request/response schemas, validation, pagination, rate limits, retries, idempotency, timeouts, versioning, error mapping, observability, and data privacy. Identify compatibility and failure scenarios, including duplicate delivery and partial success. Provide representative request/response examples consistent with the real specification. Do not invent endpoint paths or fields; mark unresolved contract details and the source needed to verify them. Finish with implementation steps and contract tests.

## 15. Migration and compatibility plan

Plan a migration that protects existing users and data. Inventory current schema, configuration, versions, stored state, clients, and operational dependencies. Define source and target formats, invariants, transformation rules, validation, backup, rollback, and compatibility window. Identify mixed-version behavior and partial migration recovery. Prefer an idempotent, restartable procedure with checkpoints. Include dry-run checks, integrity reconciliation, observability, and clear abort thresholds. Do not modify or delete source data until recovery conditions are verified and authorization is clear. Deliver a staged runbook and measurable acceptance criteria.
