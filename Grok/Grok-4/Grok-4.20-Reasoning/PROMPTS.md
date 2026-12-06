# Grok 4.20 Reasoning — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.20 Reasoning  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Deep root-cause analysis

Build a causal model of the failure from inputs through state transitions and downstream effects. List competing hypotheses, the evidence for and against each, and a test that distinguishes them. Verify the leading cause in code or logs before editing. Apply a complete correction, add regression coverage, and report what evidence confirms the fix.

## 2. Resolve a difficult architecture trade-off

Derive system constraints from actual code, traffic assumptions, data models, and operations. Compare options with explicit failure modes and lifecycle costs. Identify the irreversible decisions and migration risks. Choose the simplest design that meets the constraints, implement a verifiable slice, and test its contracts.

## 3. Validate a long technical conclusion

Audit the supplied analysis line by line. Check source freshness, version alignment, calculations, hidden assumptions, and contradictory evidence. Replace unsupported conclusions with qualified statements. Where possible, reproduce key results in code or tests and distinguish executed verification from theoretical reasoning.


## 4. Root-cause analysis with discriminating tests

Investigate the failure from actual evidence. State expected and observed behavior, enumerate plausible causes and rank them by evidence. Identify the smallest safe experiment that distinguishes the top hypotheses. Inspect relevant source, configuration, logs and tests, then reproduce the failure if possible. Implement the proven correction, add a regression test that fails before the patch, run the focused suite and relevant integration checks, and inspect the diff. Present a compact evidence chain, not private reasoning traces.

