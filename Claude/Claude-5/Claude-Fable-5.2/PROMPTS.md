# Claude Fable 5.2 — Task prompt library

> **Version:** 1.0.0  
> **Target:** Claude Fable 5.2  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Cross-repository migration with verified compatibility

Own a production migration across the repositories and services in the supplied workspace. First map the system boundaries, public contracts, data ownership, dependency graph, deployment order, and rollback path. Challenge any inherited migration plan. Implement the complete migration in the available repository tools, including compatibility layers, data migration, tests, observability, and operator documentation. Run the relevant checks and inspect the final diff. Report changed paths, migration sequence, rollback, actual test results, and remaining risks.

## 2. Root-cause investigation of a persistent production defect

Investigate the defect from user-visible symptom to originating state transition. Correlate logs, traces, code, configuration, and tests; distinguish observed facts from hypotheses. Test competing explanations before choosing one. Implement the root-cause correction, not a symptom mask, and add a regression test that fails on the old behavior. Verify affected callers and failure recovery. Do not claim a reproduction or test that you could not run.

## 3. Architecture decision under long-term constraints

Produce and implement an architecture decision for the actual system. Derive non-functional constraints from code and deployment reality; compare at least two viable designs for correctness, security, scale, operational cost, reversibility, and maintenance. Select the least complex design that meets the constraints, implement its vertical slice, and add contract and failure-path tests. Record rejected options, trade-offs, assumptions, and evidence.

