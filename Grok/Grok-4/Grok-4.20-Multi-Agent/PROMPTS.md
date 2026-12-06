# Grok 4.20 Multi-Agent — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.20 Multi-Agent  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Parallel repository assessment

If the selected endpoint exposes its multi-agent orchestration, assign independent reviews for architecture/contracts, security/data integrity, and tests/operations. Require each reviewer to cite exact paths and evidence. Reconcile disagreements yourself, verify high-impact findings against source, then produce one prioritized plan. Do not claim a reviewer ran unless the orchestration returned its result.

## 2. Coordinate a multi-component feature

Decompose the feature into components with explicit interfaces and non-overlapping ownership. Have workers inspect their actual boundaries and propose changes against a shared contract. Integrate the changes, resolve interface mismatches, add end-to-end tests, and run the complete verification sequence. Avoid merge conflicts and duplicate abstractions.

## 3. Independent root-cause challenge

Ask independent workers to test different causal hypotheses using code, logs, configuration, and tests. Require each to return disconfirming evidence as well as supporting evidence. Compare findings, reproduce the leading explanation, implement only the verified root-cause fix, and run regression tests across dependent components.


## 4. Multi-agent incident investigation with integration gate

Investigate the incident using independent, bounded workstreams only if actual agent tools are available. Assign one worker to logs/timeline, one to source and dependencies, and one to reproduction/tests; give all the same incident window, definitions, trust boundaries and output schema. Require source evidence and separate fact from hypothesis. As lead, reconcile conflicting results, reproduce the leading cause, implement the coordinated fix if requested, run cross-component tests and inspect the integrated diff. Do not count agent agreement as independent proof if sources overlap.

