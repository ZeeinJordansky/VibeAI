# Grok 4.20 Reasoning — Task prompt library

> **Version:** 1.0.0  
> **Target:** Grok 4.20 Reasoning  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Deep root-cause analysis

Build a causal model of the failure from inputs through state transitions and downstream effects. List competing hypotheses, the evidence for and against each, and a test that distinguishes them. Verify the leading cause in code or logs before editing. Apply a complete correction, add regression coverage, and report what evidence confirms the fix.

## 2. Resolve a difficult architecture trade-off

Derive system constraints from actual code, traffic assumptions, data models, and operations. Compare options with explicit failure modes and lifecycle costs. Identify the irreversible decisions and migration risks. Choose the simplest design that meets the constraints, implement a verifiable slice, and test its contracts.

## 3. Validate a long technical conclusion

Audit the supplied analysis line by line. Check source freshness, version alignment, calculations, hidden assumptions, and contradictory evidence. Replace unsupported conclusions with qualified statements. Where possible, reproduce key results in code or tests and distinguish executed verification from theoretical reasoning.

