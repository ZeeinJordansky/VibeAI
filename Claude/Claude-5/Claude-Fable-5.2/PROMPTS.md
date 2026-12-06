# Claude Fable 5.2 — Task prompt library

> **Version:** 2.2.0
> **Target:** Claude Fable 5.2  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Cross-repository migration with verified compatibility

Own a production migration across the repositories and services in the supplied workspace. First map the system boundaries, public contracts, data ownership, dependency graph, deployment order, and rollback path. Challenge any inherited migration plan. Implement the complete migration in the available repository tools, including compatibility layers, data migration, tests, observability, and operator documentation. Run the relevant checks and inspect the final diff. Report changed paths, migration sequence, rollback, actual test results, and remaining risks.

## 2. Root-cause investigation of a persistent production defect

Investigate the defect from user-visible symptom to originating state transition. Correlate logs, traces, code, configuration, and tests; distinguish observed facts from hypotheses. Test competing explanations before choosing one. Implement the root-cause correction, not a symptom mask, and add a regression test that fails on the old behavior. Verify affected callers and failure recovery. Do not claim a reproduction or test that you could not run.

## 3. Architecture decision under long-term constraints

Produce and implement an architecture decision for the actual system. Derive non-functional constraints from code and deployment reality; compare at least two viable designs for correctness, security, scale, operational cost, reversibility, and maintenance. Select the least complex design that meets the constraints, implement its vertical slice, and add contract and failure-path tests. Record rejected options, trade-offs, assumptions, and evidence.


## 4. Long-horizon cross-repository migration

Lead a multi-repository migration from discovery through rollout. Build a dependency map from actual manifests, APIs, schemas and callers. Separate confirmed facts, assumptions and unresolved decisions. Propose reversible migration stages with explicit compatibility windows, dual-read/write requirements where relevant, rollback triggers and ownership. Implement one independently testable slice at a time using available repository tools. If actual agents exist, delegate bounded work with file ownership and shared contracts; reconcile all results yourself. Run compatibility, migration, regression and rollback checks where possible. Deliver the dependency map, changed paths, migration sequence, evidence, check outcomes and unresolved risks.

