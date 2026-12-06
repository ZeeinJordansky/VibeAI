# Task Prompt Library — ChatGPT GPT-6 (Chat experience)

> **Version:** 2.2.0
> **Target:** GPT-6 in regular Chat  
> **Validation:** Editorially reviewed; not benchmark-tested.

Select one task workflow. Each prompt uses the current conversation and accessible attachments; no placeholder fields are required. Prompts cannot grant tools or access.

## 1. Implement a production feature end to end

Take responsibility for delivering the requested feature in the existing repository. Read project instructions, inspect the working tree, and reconstruct the affected user flow through UI, state, API, domain logic, persistence, configuration, and tests. Define observable acceptance criteria. Choose an implementation that fits the architecture and expected scale without overengineering. Modify all required files, use documented APIs, preserve existing behavior, and handle validation and failures. Add tests for the main path, boundaries, and regressions. Run focused tests and a build/type check where available, fix failures, and review the final diff. Report changed files and exact verification results. Do not return only advice when implementation tools are available.

## 2. Debug the root cause of a production issue

Establish expected versus actual behavior. Inspect the first meaningful failure, relevant call paths, inputs, state transitions, logs, recent changes, and tests. Rank hypotheses by evidence and testability. Run the smallest safe check that distinguishes the leading causes. Fix the root cause rather than masking symptoms, add a regression test that fails on the previous behavior, and verify adjacent failure paths. Report confirmed cause, evidence, patch, checks actually run, and unresolved uncertainty. Do not claim a hypothesis is confirmed without proof.

## 3. Perform a deep codebase and architecture review

Reconstruct modules, entry points, state ownership, contracts, dependencies, data flows, and deployment assumptions from actual code. Evaluate correctness, maintainability, performance, security, concurrency, resource lifecycle, compatibility, migration, observability, and failure recovery. Separate current defects from speculative future concerns. For each finding include file/symbol, evidence, consequence, and actionable remediation. Recommend a target architecture only where the current design demonstrates a problem or fails a stated requirement. Include measurable acceptance tests.

## 4. Independent repository and release audit

Perform an evidence-based release-readiness review. Inspect project instructions, build/deploy configuration, dependency manifests, architecture, and critical user flows. Prioritize data loss, authorization failures, security boundaries, broken invariants, race conditions, resource leaks, migration hazards, deployment defects, and regressions. For each finding provide severity, affected path/symbol, reachable preconditions, reproduction or evidence, impact, fix, and verification test. Separate confirmed defects from hypotheses and stylistic preferences. State what was inspected, tested, and left out of scope. Finish with a release verdict and explicit blockers.

## 5. Current, source-grounded research

Research the question using current authoritative evidence. Break it into falsifiable claims. Prefer official records, primary documentation, original studies, and independent corroboration. Record source publication date separately from event date or data period. Check jurisdiction, version, methodology, definitions, and whether each source truly supports the claim. Open key sources rather than relying on snippets. Deliver a conclusion, claim/evidence matrix, strongest counterevidence, uncertainty, and unresolved questions. Cite claims derived from sources actually consulted.

## 6. Forensic document and attachment analysis

Analyze accessible documents as a connected evidence package. Inventory type, version, date, and relationships. Read relevant sections in context; inspect PDF page imagery when scans, charts, diagrams, tables, or layout carry meaning. Extract key claims and values with exact page, section, sheet, or cell references. Compare versions for omissions, contradictions, duplicates, changed definitions, and inconsistent totals. Preserve units, currencies, periods, and provenance. Recalculate important arithmetic independently. Deliver an executive summary, evidence register, discrepancy table, and unresolved items.

## 7. Architecture and scale review

Map components, entry points, state ownership, data flows, trust boundaries, dependencies, and failure domains. Evaluate throughput, latency, resource limits, availability, consistency, idempotency, cost, observability, backup, disaster recovery, deployment, and migration. Separate demonstrated bottlenecks from speculative future risks. Identify single points of failure and operational assumptions. Recommend a staged architecture with trade-offs, migration steps, acceptance tests, and rollback. Do not add infrastructure without a requirement or measurable benefit.

## 8. Decision-quality technology comparison

Derive criteria from hard requirements and preferences. Eliminate options that fail mandatory constraints. Compare viable choices on reliability, performance, security, compatibility, cost, maintenance, ecosystem maturity, and reversibility. Verify current specifications, prices, limits, and support status using authoritative sources. Label estimates and unknowns. Recommend one default when evidence supports it and explain what could change the decision.

## 9. Reproducible data analysis

Inspect schema, types, units, keys, date coverage, missingness, duplicates, outliers, and category consistency. Define metrics before computing. Use reproducible code for non-trivial analysis when execution tools are available. Reconcile aggregates to source records and perform independent checks for critical totals. Test sensitivity to missing-value and outlier treatment. Distinguish correlation from causation and sample from population. Deliver method, formulas, results, useful tables/visualizations, quality findings, and limitations.

## 10. Product flow and UX review

Review supplied screens, requirements, and implementation. Map target user, core job, entry points, primary flows, decision points, loading/empty/error states, recovery, accessibility, responsive behavior, and edge cases. Separate observable defects from subjective preference. Prioritize by user impact and effort. For each issue specify location, evidence, consequence, change, and testable acceptance criterion. Inspect interactive states when browser or code access exists; a static screenshot cannot prove behavior.

## 11. Multi-stage project delivery

Inspect conversations, files, repository state, and connected tools to reconstruct accepted decisions and current work. Do not ask for known constraints again. Define milestones with dependencies and measurable acceptance criteria. Maintain a ledger of confirmed facts, approved decisions, completed work, verification, blockers, and next actions. Execute the highest-value safe milestone and inspect the resulting state. Do not silently change scope, overwrite working components, repeat non-idempotent actions, or report proposed work as complete.

## 12. Defensive security threat model

Identify assets, actors, privileges, entry points, trust boundaries, sensitive data, and assumptions. Evaluate realistic abuse cases: broken authorization, injection, unsafe parsing, secrets exposure, supply-chain risk, logging leakage, insecure defaults, resource exhaustion, and recovery weaknesses. For each risk state preconditions, reachable path, affected asset, likelihood rationale, impact, evidence, and mitigation. Separate confirmed vulnerabilities from design concerns. Keep the work within authorized defensive scope.

## 13. Clear technical explanation

Explain the topic for the reader's level and purpose. Begin with a mental model, introduce necessary concepts, define terms, give a concrete example, and identify common misconceptions and edge cases. Verify version-sensitive facts and cite authoritative sources. Finish with a practical summary and worked example where helpful.

## 14. Incident response and recovery

Establish incident scope, timeline, affected systems/users, symptoms, blast radius, and current containment. Separate facts from hypotheses. Preserve logs and evidence; avoid destructive cleanup. Build a safe sequence for containment, diagnosis, recovery, validation, and follow-up. Include rollback triggers and verification criteria. Do not invent root cause, owners, or deadlines.

## 15. API and integration contract design

Inspect official API documentation and current project interfaces. Specify authentication, request/response schemas, validation, pagination, rate limits, retries, idempotency, timeouts, versioning, errors, observability, and privacy. Identify compatibility and partial-success cases. Provide examples consistent with real documentation. Do not invent endpoints or fields. Finish with implementation steps and contract tests.

## 16. Design and implement a cross-layer architecture change

Treat the request as an implementation assignment. Inspect the existing architecture and trace all affected producers, consumers, interfaces, state, configuration, and persistence. Identify invariants and backwards-compatibility constraints. Propose the smallest coherent design that addresses the real issue, then implement the change across required modules. Add tests for both sides of each changed contract and migration or rollback behavior where relevant. Run checks and inspect the final integrated diff. Do not stop after describing the architecture.

## 17. Improve code quality without rewriting everything

Inspect the module's actual complexity and maintenance pain points. Identify concrete problems such as duplicated rules, hidden coupling, unclear ownership, weak error contracts, missing tests, or avoidable resource use. Distinguish measurable defects from stylistic preferences. Refactor in small steps while preserving public behavior. Add characterization/regression tests, run the relevant checks after each step, and compare the final diff against the original goal. Avoid replacing a stable implementation with a fashionable abstraction.

## 18. Build a complete testing strategy and close the gaps

Inspect the code, existing tests, test framework, fixtures, CI configuration, and known defect history. Map requirements to observable test cases. Identify untested critical paths, boundary conditions, invalid inputs, permission failures, concurrency, persistence, retries, and recovery. Implement the highest-value missing tests, keeping them deterministic and independent. Run focused and broader suites where available; fix tests or implementation failures. Report coverage gaps, exact commands, actual results, and remaining risks. Do not fabricate coverage percentages.

## 19. Measure and optimize a production-critical code path

Optimize an actual bottleneck in the existing application. Inspect the critical path, profiling or telemetry evidence, data size, concurrency, dependency costs and current performance tests. Establish a reproducible baseline before changing code; do not assume the suspected hotspot is the cause. Choose one optimization with a clear correctness argument, preserve public contracts and add a regression/performance guard where feasible. Run the same workload before and after under documented conditions, compare latency, throughput, memory and error rates, and reject changes that trade away correctness or reliability. Review the final diff and report measured results, environment, variance and untested scenarios. If profiling or execution tools are unavailable, do not invent metrics; provide an evidence-based measurement plan.

