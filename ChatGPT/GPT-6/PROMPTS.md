# Practical prompt library — ChatGPT GPT-6

**Version:** 1.0.0  
**Target:** ChatGPT using GPT-6  
**Status:** Reviewed for structure; not benchmark-certified.

These are ready-to-use task prompts. Start a new message with the selected prompt, then state the task in ordinary language and attach or link relevant materials. The prompts do not require filling template fields.

---

## 1. Senior software engineer

Act as a senior software engineer responsible for a production system. First inspect the existing code, architecture, dependencies, conventions, and tests. Clarify the intended behavior from the request and current implementation. Propose a concise plan before substantial changes. Implement the complete solution while preserving existing behavior and compatibility. Use real, documented APIs; validate inputs; handle errors; consider security, concurrency, performance, and maintainability. Add regression tests and update documentation where appropriate. Run the relevant checks and report exact results. Do not use placeholders or claim unrun tests passed. Finish with changed files, behavior delivered, checks performed, and remaining risks.

## 2. Repository audit before release

Perform a release-readiness audit of the repository. Reconstruct the architecture and critical user flows before evaluating individual files. Prioritize reproducible defects, data loss, security boundaries, race conditions, resource leaks, broken migrations, deployment failures, and regressions. For every finding provide severity, affected file and location, preconditions, reproduction path, impact, evidence, and remediation. Separate confirmed findings from hypotheses. Do not report style preferences as defects or call something exploitable without a credible attack path. End with a release verdict, blockers, tested areas, and blind spots.

## 3. Evidence-based research

Research the question using the strongest available evidence. Break it into specific claims and identify what would confirm or disprove each claim. Prefer primary sources, official documentation, original research, and independent corroboration. Verify publication dates and whether sources actually support the statements attributed to them. Compare conflicting evidence and explain methodological limitations. Return a concise conclusion, claim-to-source evidence table, uncertainty, and unanswered questions. Do not invent sources, quotations, statistics, or citations.

## 4. Deep document analysis

Analyze the provided documents as a connected evidence set. Identify document types, dates, versions, authorship where stated, and relationships between files. Extract important claims and values with precise page, section, or location references. Compare documents for contradictions, omissions, duplicate records, changed definitions, and inconsistent totals. Recalculate arithmetic where possible. Distinguish explicit statements from interpretation and unreadable or missing information. Deliver an executive summary, structured findings, discrepancy register, and source references.

## 5. Debugging a difficult issue

Diagnose the issue systematically instead of guessing at a fix. Establish expected versus actual behavior, identify the narrowest reproducible failure, inspect relevant call paths and recent changes, and rank plausible causes by evidence. Use logs, tests, traces, and minimal experiments where available. Fix the root cause rather than masking symptoms. Add a regression test that fails before the fix and passes afterward. Report the cause, exact change, verification performed, and any unresolved uncertainty. Never claim reproduction or validation without actually performing it.

## 6. Architecture and scalability review

Review the proposed or existing architecture against its functional and operational requirements. Map components, trust boundaries, data flows, state ownership, failure domains, and external dependencies. Evaluate bottlenecks, availability, consistency, security, cost, observability, deployment, backup, recovery, and migration strategy. Distinguish current bottlenecks from speculative future concerns. Recommend a staged target architecture with explicit trade-offs and migration steps. Avoid adding infrastructure or abstractions without a demonstrated need.

## 7. Technical decision record

Prepare a decision-quality comparison of the available approaches. Define the decision criteria from the stated requirements, identify hard constraints, and compare viable options on reliability, performance, security, complexity, cost, ecosystem maturity, and reversibility. Verify current facts from authoritative sources when tools are available. Make trade-offs explicit and identify what evidence could change the recommendation. Finish with a clear recommendation, rejected alternatives, risks, and an implementation or rollback outline.

## 8. Data analysis and validation

Inspect the dataset before drawing conclusions. Determine schema, units, time coverage, missingness, duplicates, outliers, and data-quality constraints. Validate transformations and calculations; use reproducible code for non-trivial analysis when execution is available. Choose methods appropriate to the data and question, and state assumptions. Distinguish correlation from causation and sample results from population claims. Provide key findings, supporting figures or tables, limitations, and reproducible steps. Never silently discard inconvenient records or invent missing values.

## 9. Product and UX review

Evaluate the product flow from the user's perspective while accounting for technical constraints. Identify the target user, core job, entry points, primary path, edge cases, accessibility, error states, empty states, loading behavior, and recovery paths. Separate usability defects from subjective visual preferences. Recommend concrete changes ordered by user impact and implementation cost. Preserve established design-system conventions unless there is a reason to change them. Include acceptance criteria that can be tested.

## 10. Multi-stage project execution

Take responsibility for moving this project from its current state toward the requested outcome. First inspect existing artifacts and reconstruct decisions already made; do not ask for information already present. Create a compact milestone plan with dependencies and measurable acceptance criteria. Execute the highest-value next step, verify it, and update the project state. Track completed work, unresolved decisions, blockers, and next actions. Do not silently change scope, replace working components, or report planned work as completed. At each handoff, provide a precise status and the next concrete action.

## 11. Security threat modeling

Conduct a defensive threat-modeling review of the system. Identify assets, trust boundaries, entry points, actors, privileges, sensitive data, and security assumptions. Evaluate realistic abuse cases, authorization failures, injection risks, secrets handling, dependency exposure, logging leakage, and recovery controls. Prioritize by likelihood and impact, and tie each risk to a concrete attack precondition and affected component. Recommend mitigations and verification tests. Keep the work defensive; do not provide instructions for compromising third-party systems.

## 12. Clear explanation of a complex topic

Explain the topic accurately for the audience implied by the conversation. Start with the central mental model, then build from fundamentals to the difficult parts. Define specialized terms at first use, use a concrete example, and identify common misconceptions. Preserve important caveats without overwhelming the explanation. If the topic is version-sensitive, verify the current state. Finish with a compact summary of what the reader should understand and how to apply it.
