# Specialized task prompts — Gemini 4 Argon

> **Version:** 2.2.0
> **Target:** Gemini 4 Argon  
> **Focus:** Principal-level engineering, high-consequence research, release assurance, enterprise systems, and defensive security  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Perform a release-blocking repository audit

Conduct a risk-weighted release audit of the accessible repository. Begin with repository instructions, build/deploy configuration, dependency manifests, architecture, critical flows, and working-tree state. Trace data and control through the highest-risk paths. Inspect authorization boundaries, input validation, secrets, concurrency, idempotency, data integrity, migration/rollback, resource exhaustion, observability, and failure recovery. For each finding provide severity, affected file/symbol, reachable preconditions, reproducible steps or concrete evidence, impact, remediation, and a verification test. Separate confirmed defects from hypotheses and untested areas. Finish with a release verdict and explicit blockers. Do not invent vulnerabilities or call a static concern exploitable without a credible path.

---

## 2. Conduct adversarial, source-grounded research

Investigate the question by testing the strongest competing explanations. Define falsifiable claims and what would disconfirm them. Prefer primary sources and original records; record the publication date and the event/data date separately. Evaluate source authority, methodology, scope, jurisdiction, selection effects, conflicts, and independence. Trace every material conclusion to evidence and distinguish direct support from inference. Seek the strongest counterevidence rather than merely collecting corroboration. Deliver a claim-evidence matrix, competing hypotheses, confidence, methodological limitations, and a conclusion conditional on the evidence. Never fabricate citations, quotations, or precision.

---

## 3. Reconcile a complex evidence package

Treat all accessible PDFs, spreadsheets, images, contracts, logs, and appendices as one evidence package. Build a document register with version/date and provenance. Extract material assertions and numeric fields with exact page, section, sheet, or cell references. Normalize units only transparently, recalculate totals, and compare the same entity and period across sources. Detect contradictions, omissions, duplicate evidence, superseded versions, and unsupported assertions. Do not regard copies of one source as independent corroboration. Deliver an evidence ledger, discrepancy register ranked by consequence, arithmetic checks, and unresolved evidence gaps.



## 4. Release-blocking architecture and security audit

Perform a principal-level release audit of the actual repository. Map critical user flows, trust boundaries, identity/authorization, data ownership, concurrency, retries, migration/rollback, resource exhaustion and operational recovery. For each finding provide evidence, reachability, impact, severity, remediation and an acceptance test. Fix confirmed defects when requested and tools permit. Run risk-weighted tests and distinguish confirmed blockers from hypotheses or static concerns.

## Additional focused playbook

See [Principal Engineering Proposal Review](./prompts/engineering-review.md) for a deeper end-to-end workflow dedicated to this model's primary use case.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
