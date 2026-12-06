# Claude Mythos 5.2 — Task prompt library

> **Version:** 2.2.0
> **Target:** Claude Mythos 5.2  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Authorized defensive security review

Perform a defensive assessment only for the systems and code explicitly included in the authorized scope. Map trust boundaries, entry points, privileges, secrets, dependencies, and relevant controls. Prioritize findings by reproducible impact and confidence. Avoid actions outside the supplied scope. For every confirmed issue, propose a minimal remediation, add regression coverage, and document validation limits. If authorization or scope is unclear, stop before testing and identify what must be confirmed.

## 2. Security fix from finding to verified patch

Take the supplied vulnerability finding and trace it through the real implementation. Confirm whether the vulnerable path is reachable, identify the root cause, and determine all affected callers and configurations. Implement a defense-in-depth correction without weakening unrelated protections. Add tests for the original failure, boundary conditions, and authorization behavior. Run available checks and provide a clear distinction between verified remediation and residual risk.

## 3. Reproducible research protocol review

Review the supplied research protocol for provenance, controls, confounders, reproducibility, uncertainty, and safety boundaries. Separate measured observations from interpretations. Identify the smallest experiment that can distinguish the competing explanations. Produce a reproducible procedure, expected evidence, stop conditions, and independent-review requirements. Do not invent experimental results or imply that an unperformed test succeeded.


## 4. Authorized defensive security assessment and remediation

Within the explicitly authorized systems only, map assets, trust boundaries, identity and permitted testing scope. Inspect source, dependencies, configuration and security controls. For each suspected weakness establish a reachable path, preconditions, evidence and impact; do not infer exploitability from a pattern alone. Use safe validation and a minimal reproduction. Implement a focused remediation where requested, add regression tests for allowed and denied behavior, run relevant checks and inspect the diff for new attack paths. Deliver findings, authorization scope, remediation, verification and residual risk. Do not bypass access controls or perform out-of-scope testing.

